"""Breed classifier: MobileNetV3-large ImageNet, dog classes 151-268.

M1 logic productized: load model once, classify an image, return top-k
predictions restricted to (or flagged for) the dog range. Inference only —
the model is never trained.
"""
from dataclasses import dataclass

import torch
from PIL import Image
from torchvision import models

DOG_RANGE = (151, 268)  # ImageNet class indices that are dog breeds

_MODEL_CACHE: dict = {}


def get_model():
    """Load MobileNetV3-large once and reuse (weights cached by torchvision)."""
    if "model" not in _MODEL_CACHE:
        weights = models.MobileNet_V3_Large_Weights.IMAGENET1K_V2
        _MODEL_CACHE["model"] = models.mobilenet_v3_large(weights=weights).eval()
        _MODEL_CACHE["preprocess"] = weights.transforms()
        _MODEL_CACHE["labels"] = weights.meta["categories"]
    return _MODEL_CACHE["model"], _MODEL_CACHE["preprocess"], _MODEL_CACHE["labels"]


@dataclass
class Prediction:
    label: str          # ImageNet category name
    score: float        # softmax probability
    index: int          # ImageNet class index
    is_dog: bool        # inside DOG_RANGE

    @property
    def slug(self):
        """Map an ImageNet dog label to a corpus doc slug (or None)."""
        return LABEL_TO_SLUG.get(self.label)


def _load_image(path_or_pil):
    if isinstance(path_or_pil, Image.Image):
        return path_or_pil.convert("RGB")
    return Image.open(path_or_pil).convert("RGB")


def classify(path_or_pil, top_k=3):
    """Classify one image; return list[Prediction] sorted by score."""
    model, preprocess, labels = get_model()
    img = _load_image(path_or_pil)
    x = preprocess(img).unsqueeze(0)
    with torch.no_grad():
        probs = torch.nn.functional.softmax(model(x), dim=1)[0]
    top = probs.topk(top_k)
    out = []
    for score, idx in zip(top.values.tolist(), top.indices.tolist()):
        out.append(Prediction(label=labels[idx], score=score, index=idx,
                              is_dog=DOG_RANGE[0] <= idx <= DOG_RANGE[1]))
    return out


def classify_breed(path_or_pil, top_k=3, min_confidence=0.10):
    """Classify and keep only dog predictions.

    Returns (predictions, diagnosis). Diagnosis is one of:
      'ok'       — top-1 is a dog above min_confidence
      'low'      — top-1 dog below min_confidence (top-k candidates offered)
      'not_dog'  — no dog class in top-k
    """
    preds = classify(path_or_pil, top_k=top_k)
    dog_preds = [p for p in preds if p.is_dog]
    if not dog_preds:
        return dog_preds, "not_dog"
    if dog_preds[0].score < min_confidence:
        return dog_preds, "low"
    return dog_preds, "ok"


# ImageNet dog label -> corpus slug. Covers every label in classes 151-268;
# labels shared across varieties map to the same doc (poodle varieties ->
# poodle; 'Eskimo dog' -> siberian_husky as the closest husky-type class).
LABEL_TO_SLUG = {
    "golden retriever": "golden_retriever",
    "Labrador retriever": "labrador_retriever",
    "German shepherd": "german_shepherd",
    "French bulldog": "french_bulldog",
    "standard poodle": "poodle",
    "poodle": "poodle",
    "toy poodle": "poodle",
    "miniature poodle": "poodle",
    "beagle": "beagle",
    "Rottweiler": "rottweiler",
    "dachshund": "dachshund",
    "Chihuahua": "chihuahua",
    "Great Dane": "great_dane",
    "border collie": "border_collie",
    "Border collie": "border_collie",
    "Siberian husky": "siberian_husky",
    "Eskimo dog": "siberian_husky",
    "malamute": "malamute",
    "Doberman": "dobermann",
    "boxer": "boxer",
    "Shih-Tzu": "shih_tzu",
    "Pomeranian": "pomeranian",
    "Boston terrier": "boston_terrier",
    "Boston bull": "boston_terrier",
    "cocker spaniel": "cocker_spaniel",
    "Yorkshire terrier": "yorkshire_terrier",
    "pug": "pug",
    "Australian shepherd": "australian_shepherd",
    "Shetland sheepdog": "shetland_sheepdog",
    "German short-haired pointer": "german_shorthaired_pointer",
    "Japanese spaniel": "japanese_chin",
    "Maltese dog": "maltese",
    "Pekinese": "pekingese",
    "Blenheim spaniel": "cavalier",
    "papillon": "papillon",
    "toy terrier": "english_toy_terrier",
    "Rhodesian ridgeback": "rhodesian_ridgeback",
    "Afghan hound": "afghan_hound",
    "basset": "basset_hound",
    "bloodhound": "bloodhound",
    "bluetick": "bluetick_coonhound",
    "black-and-tan coonhound": "black_tan_coonhound",
    "Walker hound": "treeing_walker",
    "English foxhound": "english_foxhound",
    "redbone": "redbone_coonhound",
    "borzoi": "borzoi",
    "Irish wolfhound": "irish_wolfhound",
    "Italian greyhound": "italian_greyhound",
    "whippet": "whippet",
    "Ibizan hound": "ibizan_hound",
    "Norwegian elkhound": "norwegian_elkhound",
    "otterhound": "otterhound",
    "Saluki": "saluki",
    "Scottish deerhound": "scottish_deerhound",
    "Weimaraner": "weimaraner",
    "Staffordshire bullterrier": "staffordshire_bull_terrier",
    "American Staffordshire terrier": "american_staffordshire",
    "Bedlington terrier": "bedlington_terrier",
    "Border terrier": "border_terrier",
    "Kerry blue terrier": "kerry_blue_terrier",
    "Irish terrier": "irish_terrier",
    "Norfolk terrier": "norfolk_terrier",
    "Norwich terrier": "norwich_terrier",
    "wire-haired fox terrier": "wire_fox_terrier",
    "Lakeland terrier": "lakeland_terrier",
    "Sealyham terrier": "sealyham_terrier",
    "Airedale": "airedale_terrier",
    "cairn": "cairn_terrier",
    "Australian terrier": "australian_terrier",
    "Dandie Dinmont": "dandie_dinmont",
    "miniature schnauzer": "miniature_schnauzer",
    "giant schnauzer": "giant_schnauzer",
    "standard schnauzer": "standard_schnauzer",
    "Scotch terrier": "scottish_terrier",
    "Tibetan terrier": "tibetan_terrier",
    "silky terrier": "silky_terrier",
    "soft-coated wheaten terrier": "soft_coated_wheaten",
    "West Highland white terrier": "west_highland_white",
    "Lhasa": "lhasa_apso",
    "flat-coated retriever": "flat_coated_retriever",
    "curly-coated retriever": "curly_coated_retriever",
    "Chesapeake Bay retriever": "chesapeake_bay_retriever",
    "vizsla": "vizsla",
    "English setter": "english_setter",
    "Irish setter": "irish_setter",
    "Gordon setter": "gordon_setter",
    "Brittany spaniel": "brittany",
    "clumber": "clumber_spaniel",
    "English springer": "english_springer",
    "Welsh springer spaniel": "welsh_springer",
    "Sussex spaniel": "sussex_spaniel",
    "Irish water spaniel": "irish_water_spaniel",
    "kuvasz": "kuvasz",
    "schipperke": "schipperke",
    "groenendael": "groenendael",
    "malinois": "malinois",
    "briard": "briard",
    "kelpie": "kelpie",
    "komondor": "komondor",
    "Old English sheepdog": "old_english_sheepdog",
    "collie": "collie",
    "Bouvier des Flandres": "bouvier",
    "miniature pinscher": "miniature_pinscher",
    "Greater Swiss Mountain dog": "greater_swiss",
    "Bernese mountain dog": "bernese_mountain",
    "Appenzeller": "appenzeller",
    "EntleBucher": "entlebucher",
    "bull mastiff": "bull_mastiff",
    "Tibetan mastiff": "tibetan_mastiff",
    "Saint Bernard": "saint_bernard",
    "Leonberg": "leonberger",
    "Newfoundland": "newfoundland",
    "Great Pyrenees": "great_pyrenees",
    "Samoyed": "samoyed",
    "chow": "chow",
    "keeshond": "keeshond",
    "Brabancon griffon": "brussels_griffon",
    "Pembroke": "pembroke_corgi",
    "Cardigan": "cardigan_corgi",
    "Mexican hairless": "xoloitzcuintli",
    "dalmatian": "dalmatian",
    "basenji": "basenji",
    "affenpinscher": "affenpinscher",
}