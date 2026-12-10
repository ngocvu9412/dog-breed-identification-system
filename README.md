# Dog Breed Identification System

Identify a dog's breed from a photo, then answer questions about that
breed with RAG — every answer grounded in the breed's own documentation.

    photo ──> MobileNetV3-large classifier ──> breed label
                                              │
                                              v
              BGE-M3 fusion retrieval over breed docs
                                              │
                                              v
              glm-5.3 grounded answer + [n] citations

## Quick start

    python main.py --image images/german_shepherd.jpg --ask "how much exercise?"
    python main.py --image images/pug.jpg                  # classify only
    python main.py --ask "do huskies shed a lot?"              # retrieve only

Setup: `pip install -r requirements.txt` + `OLLAMA_API_KEY` in the
environment (glm-5.3 via https://ollama.com/v1).

## Layout

- `classifier.py` — MobileNetV3-large ImageNet, dog classes 151-268, one
  cached model load. All 118 dog labels map to corpus slugs (poodle
  varieties share one doc; 'Eskimo dog' -> siberian_husky).
- `breed_data_part1/2/3.py` — documentary-depth breed data (117 breeds,
  10 structured fields each: history, appearance, temperament, health,
  grooming, exercise, living-with, facts; ~65,000 words total).
- `corpus_gen_v2.py` + `docs/` — 117 breed docs (every ImageNet dog class)
  with 9 fixed sections: Overview / History / Appearance / Temperament /
  Health / Grooming / Exercise / Living with / Fun facts.
- `fetch_images.py` + `images/` — one CC-licensed Commons photo per
  breed; `images/MANIFEST.json` records license, artist, and source URL
  for every image. Refetch any missing breed with `python fetch_images.py`.
- `corpus.py` — parent-child chunking: parents = ## sections, children =
  400-char windows, each prefixed with a `breed — section:` context header
  (contextual-retrieval style).
- `retriever.py` — BGE-M3 dense+sparse+colbert, per-row min-max fusion
  0.4/0.2/0.4, search children, return parents; `breed=` filter restricts
  to the identified dog's docs; dense-cosine confidence floor (0.53,
  recalibrated for the growing corpus) gates off-topic queries.
- `generator.py` — glm-5.3 chat with numbered context blocks; answers must
  cite [n]; abstains when the context does not answer; retries with
  exponential backoff, raises GenerationError on persistent failure.
- `eval.py` — gold set in source-doc coordinates (breed#section + fact
  span), recall@5 + MRR (owners resolver) and answer-level faithfulness.
- `eval7.py` — negative eval set: off-topic abstention, missing-breed
  coverage gate, bad-image, generation-down.
- `main.py` — CLI (classify / retrieve / full pipeline).
- `tests/` — pytest unit tests for the pure functions.

## Verified results (2026-11-04)

- Classifier: 5 Wikipedia breed photos, 4/5 top-1 (husky top-2 behind the
  husky-type 'Eskimo dog' class), all predictions in the dog range.
- Retrieval: recall@5 = 1.000, MRR = 0.897 on the 20-gold set over the
  full 117-breed documentary corpus (1053 sections).
- Generation: faithfulness 1.000 (20/20 gold facts present in answers).
- Failure behavior (eval7 negative set): off-topic abstention 1.00 (5/5),
  missing-breed coverage gate, generation-down degrades to raw docs,
  bad-image clean error. Missing-breed question-only queries overlap the
  positive confidence band — documented limit; the LLM's own abstention
  over irrelevant context is the second line of defense (verified live).
- Tests: 10/10 pass (`python -m pytest -q tests/`).

## Known limits

- Classifier only knows ImageNet's ~118 dog classes; a breed outside them
  (e.g. 'Eskimo dog' vs husky confusion) surfaces as a candidate list.
- Corpus covers all 118 ImageNet dog classes (117 docs); unknown
  lookalike breeds surface as candidates, never silent wrong answers.
- glm-5.3 answers are capped at context: it will say so rather than guess.

## Eval

    python eval.py             # retrieval eval (offline, fast)
    python eval.py --answers   # + answer-level faithfulness (glm-5.3, slow)

Reports land in `eval_report.json` + `_answer_eval.log`.