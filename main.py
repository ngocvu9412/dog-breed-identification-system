"""M6: CLI — photo in, grounded answer out.

    python main.py --image poc/images/German_Shepherd.jpg --ask "how much exercise?"
    python main.py --image photo.jpg            # classify only
    python main.py --ask "do huskies shed?"      # retrieve only (no image)
"""
import argparse
import os
import sys


def run(image=None, ask=None, top_k=5, candidates=3):
    # classify if an image is given
    breed_slug = None
    if image:
        from classifier import classify_breed
        if not os.path.exists(image):
            print(f"error: image not found: {image}")
            return 1
        try:
            dog_preds, diagnosis = classify_breed(image, top_k=candidates)
        except Exception as e:
            print(f"error: could not read image: {e}")
            return 1
        print("== breed classification ==")
        for p in dog_preds:
            print(f"  {p.score:.3f}  {p.label}" + ("  *" if p.slug else ""))
        if diagnosis == "not_dog":
            print("no dog detected in this image — nothing to look up.")
            return 1
        if diagnosis == "low":
            print("low confidence; top candidates above. "
                  "try a clearer photo, or ask a general question.")
        top1 = dog_preds[0]
        breed_slug = top1.slug
        if not breed_slug:
            # COVERAGE GATE: the classifier knows this breed, the corpus
            # doesn't — promise nothing instead of answering about the
            # wrong breed's docs
            print(f"identified: {top1.label} — but this breed has no doc in "
                  "the corpus. I can name it, not answer questions about it.")
            breed_slug = None
        else:
            print(f"identified: {top1.label} -> {breed_slug}")
            img = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "images", breed_slug + ".jpg")
            if os.path.exists(img):
                print(f"breed photo: {img}")
        print()

    # retrieve + generate if there is a question
    if ask:
        from retriever import BreedRetriever
        from generator import generate, GenerationError
        r = BreedRetriever()
        # if we know the breed, restrict retrieval to that breed's docs —
        # the answer must be about THAT dog, not generic matches
        ranked, retrieval_diag = r.search_with_confidence(ask, top_k=top_k, breed=breed_slug)
        print("== retrieved context ==")
        for s, p in ranked:
            print(f"  [{s:.3f}] {p.source}")
        print()
        if retrieval_diag == "off_topic":
            # OFF-TOPIC GATE: nothing in the corpus matches this query —
            # abstain before paying an LLM call
            print("== answer ==")
            print("This question doesn't match anything in my dog-breed "
                  "knowledge base, so I won't guess. Ask me about the 23 "
                  "breeds I have docs for (temperament, health, grooming, "
                  "exercise).")
            return 0
        print("== answer ==")
        try:
            answer, cites = generate(ask, ranked)
        except GenerationError as e:
            # DEGRADED MODE: the LLM is down — the retrieval still worked,
            # so show the raw docs instead of crashing
            print(f"[generation unavailable: {e}]")
            print("Showing the retrieved breed documentation instead:")
            for n, (_, p) in enumerate(ranked, start=1):
                print(f"\n[{n}] {p.source}\n{p.text}")
            return 1
        print(answer)
        print()
        print("sources: " + ", ".join(
            f"[{n}] {p.source}" for n, (_, p) in enumerate(ranked[:max(cites) if cites else 1], start=1)))
    return 0


def main():
    ap = argparse.ArgumentParser(description="dog breed identification system")
    ap.add_argument("--image", help="path to a dog photo")
    ap.add_argument("--ask", help="question about the breed")
    ap.add_argument("--top-k", type=int, default=5)
    ap.add_argument("--candidates", type=int, default=3)
    args = ap.parse_args()
    if not args.image and not args.ask:
        ap.print_help()
        return 2
    return run(args.image, args.ask, args.top_k, args.candidates)


if __name__ == "__main__":
    sys.exit(main())