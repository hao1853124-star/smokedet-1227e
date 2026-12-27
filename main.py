"""Restaurant review from the kitchen smoke detector's perch."""

from pathlib import Path

detector_verdict = (
    "One star: the chicken was charcoal with ambitions, the garlic bread "
    "set off my solo, and dessert was everyone opening windows."
)
review_cap_chars = 180


def publish_detector_review() -> Path:
    verdict = detector_verdict.strip()
    assert verdict, "detector verdict must not be blank"
    assert len(verdict) <= review_cap_chars, len(verdict)
    assert verdict.count("\n") == 0, "review must be a single line"
    assert "http" not in verdict.lower(), "no links in the review"
    destination_dir = Path("/output") if Path("/output").is_dir() else Path(".")
    review_path = destination_dir / "entry.txt"
    review_path.write_text(verdict + "\n", encoding="utf-8")
    reread = review_path.read_text(encoding="utf-8").strip()
    if reread != verdict:
        raise RuntimeError("saved review differs from detector verdict")
    return review_path


if __name__ == "__main__":
    saved_at = publish_detector_review()
    print(saved_at, len(detector_verdict))
