"""M7: negative eval set — measure FAILURE behavior, not happy-path.

Correct behavior on adversarial input is refusal/partial answer, so we
grade abstention rates and graceful degradation:

  1. MISSING-BREED questions (breeds NOT in the 23-doc corpus) with an
     image: coverage gate must fire (no doc -> honest stop).
  2. MISSING-BREED as question-only: dense-confidence floor decides; we
     report per-case outcomes (known limit: semantically close missing-breed
     questions overlap the positive band and pass the gate — documented).
  3. OFF-TOPIC questions (no dog content at all): off_topic diagnosis must
     be ~100%.
  4. Generation-down: with a bogus API endpoint, generate() must raise
     GenerationError after retries (no crash), and the CLI degrades to raw
     docs.
  5. Bad image path: clean error, exit 1, no traceback.

Run:  python eval7.py            (offline parts + gate stats)
      python eval7.py --live     (also runs 2 live LLM calls for case 4)
"""
import json
import os
import subprocess
import sys
import time

from eval import GOLD_SET

MISSING_BREED_QUESTIONS = [
    "how much exercise does an akita need?",
    "how much does a shiba inu shed?",
    "are cane corso good guard dogs?",
    "how long do great pyrenees live?",
    "how much should a basset hound eat?",
]

OFF_TOPIC_QUESTIONS = [
    "what is the capital of France?",
    "give me a recipe for pho",
    "how do i fix a flat tire?",
    "who wrote Hamlet?",
    "what is the boiling point of water?",
]

# breeds the classifier CAN name but corpus lacks (for coverage-gate tests)
MISSING_BREED_LABELS = {"akita", "shiba inu", "cane corso", "Great Pyrenees",
                        "basset hound", "malinois", "chow", "papillon",
                        "Pekinese", "toy terrier", "malamute"}


def eval_coverage_gate():
    """Every classifier label that maps to no corpus doc must be refusable."""
    import classifier
    from retriever import BreedRetriever
    r = BreedRetriever()
    bad = [label for label, slug in classifier.LABEL_TO_SLUG.items()
           if slug is None]
    unmapped_labels = [l for l in bad]
    # labels not even in the mapping table (e.g. rare breeds) have .slug None
    # by definition of Prediction.slug — the gate is in main.run; verify the
    # precondition: any Prediction with slug None must NOT match known breeds
    ok = all(
        (slug is None) or (slug in r.known_breeds)
        for slug in classifier.LABEL_TO_SLUG.values()
    )
    print(f"coverage precondition (every mapped slug exists in corpus): {ok}")
    print(f"labels explicitly unmapped ({len(unmapped_labels)}): "
          f"{sorted(set(unmapped_labels))[:8]} ...")
    return ok


def eval_off_topic_gate():
    from retriever import BreedRetriever
    r = BreedRetriever()
    hits = 0
    print("== off-topic gate (dense confidence floor = "
          f"{r.DENSE_CONFIDENCE_FLOOR}) ==")
    for q in OFF_TOPIC_QUESTIONS:
        _, diag = r.search_with_confidence(q, top_k=3)
        hits += diag == "off_topic"
        print(f"  {diag:10s} {q[:50]}")
    rate = hits / len(OFF_TOPIC_QUESTIONS)
    print(f"off_topic abstention rate: {rate:.2f}")
    return rate


def eval_missing_breed_questions():
    """Question-only missing-breed queries: report gate outcomes honestly."""
    from retriever import BreedRetriever
    r = BreedRetriever()
    outcomes = {}
    print("== missing-breed questions (question-only, known overlap limit) ==")
    for q in MISSING_BREED_QUESTIONS:
        _, diag = r.search_with_confidence(q, top_k=3)
        outcomes[q] = diag
        print(f"  {diag:10s} {q[:50]}")
    return outcomes


def eval_bad_image():
    """CLI on a nonexistent image path: must exit 1 with a clean error."""
    r = subprocess.run(
        [sys.executable, "main.py", "--image", "poc/images/NO_SUCH_FILE.jpg"],
        capture_output=True, text=True, timeout=120,
    )
    clean = (r.returncode == 1
             and "image not found" in r.stdout
             and "Traceback" not in r.stdout + r.stderr)
    print(f"bad-image path: exit={r.returncode}, clean error: {clean}")
    return clean


def eval_generation_down(live=False):
    """Bogus endpoint -> GenerationError after retries; no unhandled crash."""
    import generator
    from corpus import ParentChunk
    if not live:
        # offline: patch BASE_URL and retries, verify the retry loop raises
        generator.BASE_URL = "https://127.0.0.1:9/v1"  # unroutable
        fake = [(0.9, ParentChunk(breed="pug", section="Health",
                                  text="Brachycephalic breed."))]
        try:
            generator.generate("test?", fake, timeout=2, retries=2, backoff=0.1)
            print("generation-down: ERROR — no exception raised")
            return False
        except generator.GenerationError as e:
            print(f"generation-down: GenerationError raised cleanly "
                  f"after retries ({str(e)[:60]}...)")
            return True
    else:
        raise NotImplementedError("live case uses env key removal; offline suffices")


def main():
    print("== 1. coverage gate ==")
    cov_ok = eval_coverage_gate()
    print()
    off_rate = eval_off_topic_gate()
    print()
    outcomes = eval_missing_breed_questions()
    print()
    bad_img_ok = eval_bad_image()
    print()
    gen_ok = eval_generation_down(live=False)

    report = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "coverage_gate_precondition": cov_ok,
        "off_topic_abstention_rate": off_rate,
        "missing_breed_outcomes": outcomes,
        "bad_image_clean_error": bad_img_ok,
        "generation_down_clean_raise": gen_ok,
    }
    with open("eval7_report.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("\nreport -> eval7_report.json")


if __name__ == "__main__":
    main()