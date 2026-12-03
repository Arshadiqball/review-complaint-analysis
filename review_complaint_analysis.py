"""Group review text into a few recurring themes."""
from __future__ import annotations

THEMES = {"wait": ("wait", "slow", "late"), "price": ("price", "expensive", "cost"), "staff": ("rude", "staff", "helpful")}

def analyze(reviews: list[dict]) -> dict:
    if not reviews:
        raise ValueError("need at least one review")
    groups = {theme: [] for theme in THEMES}
    other = []
    for review in reviews:
        text = review["text"].lower()
        matched = False
        for theme, words in THEMES.items():
            if any(word in text for word in words):
                groups[theme].append(review["id"])
                matched = True
        if not matched:
            other.append(review["id"])
    drafts = []
    for theme, ids in groups.items():
        if ids:
            drafts.append({"theme": theme, "count": len(ids), "draft": f"We saw {len(ids)} comments about {theme}. A staff member should review them before sending a reply."})
    return {"groups": groups, "other": other, "drafts": drafts}

def main() -> None:
    print(analyze([{"id": "r1", "text": "The transfer was slow"}])["drafts"][0]["theme"])

if __name__ == "__main__":
    main()
