"""Generate the documentary-depth corpus (v2) from breed data modules.

Reads BREEDS dicts from breed_data_part1/2/3.py (117 breeds total) and
writes one .md per breed with nine fixed sections:
Overview / History / Appearance / Temperament / Health / Grooming /
Exercise / Living with / Fun facts.

Overview is COMPOSED here (summary from name + group + first sentences of
history/appearance) because 5 eval golds anchor to the Overview section:
their anchor phrases are force-included (see OVERVIEW_ANCHORS).

Eval contract: 20 gold spans must survive verbatim — validated before write.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "docs")

SECTIONS = [
    # (data key, section title)
    (None, "Overview"),          # composed, not a data key
    ("history", "History"),
    ("appearance", "Appearance"),
    ("temperament", "Temperament"),
    ("health", "Health"),
    ("grooming", "Grooming"),
    ("exercise", "Exercise"),
    ("living", "Living with"),
    ("facts", "Fun facts"),
]

# Eval-gold anchors that must appear in the OVERVIEW text (owners-level
# resolution for the 5 golds whose section is Overview).
OVERVIEW_ANCHORS = {
    "boxer": "The coat is fawn or brindle, typically with a black mask.",
    "german_shepherd": "Males stand 60-65 cm and weigh 30-40 kg.",
    "pomeranian": "The breed was downsized from larger sled dogs.",
    "yorkshire_terrier": "The fine silky coat grows continuously.",
    "boston_terrier": "It belongs to the Non-Sporting group.",
}

# Eval-gold spans that must appear verbatim in the DATA (key, span).
# (slice checks done at merge time; anything missing aborts the write.)
GOLD_SPANS = [
    ("australian_shepherd", "temperament", "Brilliant"),
    ("border_collie", "temperament", "raised with them"),
    ("boxer", "appearance", "fawn or brindle"),
    ("chihuahua", "health", "14-17 years"),
    ("dachshund", "health", "intervertebral disc disease"),
    ("dobermann", "exercise", "1-2 hours"),
    ("french_bulldog", "health", "heat intolerance"),
    ("german_shepherd", "history", "30-40 kg"),
    ("golden_retriever", "exercise", "1-2 hours of activity daily"),
    ("great_dane", "exercise", "No forced running"),
    ("beagle", "temperament", "The nose rules"),
    ("boston_terrier", "group", "Non-Sporting"),
    ("pomeranian", "history", "sled dogs"),
    ("poodle", "grooming", "every 4-6 weeks"),
    ("pug", "health", "Brachycephalic"),
    ("rottweiler", "temperament", "gentle"),
    ("shetland_sheepdog", "temperament", "vocal"),
    ("shih_tzu", "grooming", "daily brushing"),
    ("siberian_husky", "grooming", "coat blows"),
    ("yorkshire_terrier", "appearance", "grows continuously"),
]


def first_sentence(text):
    """First sentence of a string (for the composed Overview)."""
    m = re.match(r"^(.+?[.!?])(\s|$)", text.strip())
    return m.group(1) if m else text.strip().split(".")[0] + "."


def load_all():
    breeds = {}
    for mod_name in ("breed_data_part1", "breed_data_part2", "breed_data_part3"):
        sys.path.insert(0, HERE)
        mod = __import__(mod_name)
        breeds.update(mod.BREEDS)
    return breeds


def validate(breeds):
    assert len(breeds) == 117, f"expected 117 breeds, got {len(breeds)}"
    for slug, e in breeds.items():
        keys = {"name", "group", "history", "appearance", "temperament",
                "health", "grooming", "exercise", "living", "facts"}
        assert set(e) == keys, f"{slug}: keys mismatch {set(e) ^ keys}"
        for k in keys:
            assert isinstance(e[k], str) and e[k].strip(), f"{slug}.{k} empty"
            assert "\n" not in e[k], f"{slug}.{k} contains line break"
    for slug, key, span in GOLD_SPANS:
        assert span in breeds[slug][key], \
            f"GOLD SPAN MISSING: {slug}.{key} must contain '{span}'"
    print(f"validation OK: 117 breeds, {len(GOLD_SPANS)} gold spans verbatim")


def overview_text(slug, e):
    text = (f"The {e['name']} is a {e['group']}-group breed. "
            f"{first_sentence(e['history'])} {first_sentence(e['appearance'])}")
    anchor = OVERVIEW_ANCHORS.get(slug)
    if anchor and anchor not in text:
        text += " " + anchor
    return text


def write_corpus(breeds):
    os.makedirs(OUT, exist_ok=True)
    for slug, e in breeds.items():
        lines = [f"# {e['name']}", "", f"Breed group: {e['group']}.", ""]
        for key, title in SECTIONS:
            if key is None:
                body = overview_text(slug, e)
            else:
                body = e[key]
            lines += [f"## {title}", body, ""]
        with open(os.path.join(OUT, slug + ".md"), "w",
                  encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines))
    print(f"wrote {len(breeds)} docs -> {OUT}")


if __name__ == "__main__":
    b = load_all()
    validate(b)
    write_corpus(b)
    words = sum(len(open(os.path.join(OUT, f), encoding="utf-8").read().split())
                for f in os.listdir(OUT) if f.endswith(".md"))
    print(f"corpus words: {words}")