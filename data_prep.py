# AI-generated code by Claude Sonnet 5.5 - reviewed by Laura
# Dataset was gathered, processed and analysis for visualizations prepared in previous steps in R.  

"""
data_prep.py
============
Turns the CSV into small, ready-to-plot Python objects for app.py.
There is no Streamlit code in here, so you can test it on its own:

    python data_prep.py

The numbers are never edited or rounded here. The only things that are
"decided" in this file are the ones listed in the SETTINGS block below.
"""

from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd

# ──────────────────────────────────────────────────────────────────────────────
# SETTINGS  (change things here)
# ──────────────────────────────────────────────────────────────────────────────
# The first file in this list that exists next to data_prep.py is used.
CSV_FILES = ["dataset_ben-uncoded.csv"]

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]  # dates are always English
EPISODE_URL = "https://www.youtube.com/watch?v={video_id}"  # link behind every date
GOOGLE_URL = "https://www.google.com/search?q={query}"      # link behind every guest name
NO_GUEST = "NO_GUEST"  # value in column guest1 for episodes without a guest (Q&A etc.)

TOP_N = 5  # chart 4 (block 19): how many episodes per group (and per number)
METRICS = ("views", "likes", "comments")  # chart 4: the three numbers you can switch between

# Chart 1 (block 10): these four topics get a colour, in this order (= legend order).
HIGHLIGHT_TOPICS = ["media", "parties_democracy", "personal_development", "work_business"]

# CSV value -> label shown on the website (every label is English)
TOPIC_LABELS = {
    "media": "Media",
    "parties_democracy": "Parties & democracy",
    "personal_development": "Personal development",
    "work_business": "Work & business",
    "conspiracy": "Conspiracy",
    "corruption": "Corruption",
    "crime_security": "Crime & security",
    "economy_finance": "Economy & finance",
    "education": "Education",
    "government_policy": "Government & policy",
    "health_psychology": "Health & psychology",
    "leisure_culture": "Leisure & culture",
    "migration": "Migration",
    "society": "Society",
    "spirituality": "Spirituality",
}


# ──────────────────────────────────────────────────────────────────────────────
# LOADING
# ──────────────────────────────────────────────────────────────────────────────
def csv_path() -> Path:
    """The CSV file that is used (first existing entry of CSV_FILES)."""
    folder = Path(__file__).parent
    for name in CSV_FILES:
        if (folder / name).is_file():
            return folder / name
    raise FileNotFoundError(f"No CSV found in {folder}. Expected one of: {', '.join(CSV_FILES)}")


def fmt_date(ts: pd.Timestamp) -> str:
    """How dates are shown on the page, e.g. "14 Dec 2026" (independent of the computer's language)."""
    return f"{ts.day:02d} {MONTHS[ts.month - 1]} {ts.year}"


def load_videos() -> pd.DataFrame:
    """Reads the CSV. One row = one episode."""
    df = pd.read_csv(csv_path())
    # A party only counts if the cell really contains a party name. Empty cells, spaces or "NA"/"none"
    # mean "no politician" (pandas already reads empty and "NA" as missing; this also covers spaces).
    party = df["party_guest1"].astype("string").str.strip()
    df["party_guest1"] = party.mask(party.str.lower().isin(["", "na", "n/a", "none", "nan"]))
    df["published"] = pd.to_datetime(df["published"], utc=True)
    df["year"] = df["published"].dt.year
    return df


# ──────────────────────────────────────────────────────────────────────────────
# BLOCK 10 · Chart 1: share of episodes per main topic and year
# ──────────────────────────────────────────────────────────────────────────────
def topic_shift(df: pd.DataFrame) -> dict:
    """
    For every year: how many % of the episodes had a topic as their MAIN topic (topic_1).
    Episodes without a topic_1 are left out of the base (they cannot be counted).
    A topic that never appears in a year has the value 0.
    """
    d = df.dropna(subset=["topic_1"])
    counts = pd.crosstab(d["topic_1"], d["year"])  # rows = topics, columns = years
    totals = counts.sum()                          # episodes with a main topic, per year

    topics = []
    for key in counts.index:
        topics.append({
            "key": key,
            "label": TOPIC_LABELS.get(key, key),
            "highlight": key in HIGHLIGHT_TOPICS,
            "counts": counts.loc[key].astype(int).tolist(),
            "shares": (counts.loc[key] / totals * 100).tolist(),  # in %
        })
    topics.sort(key=lambda t: HIGHLIGHT_TOPICS.index(t["key"]) if t["highlight"] else 99)

    return {
        "years": [int(y) for y in counts.columns],
        "totals": [int(t) for t in totals],
        "n": int(totals.sum()),
        "last_date": fmt_date(df["published"].max()),  # latest episode in the CSV (used in the caption)
        "topics": topics,
    }


# ──────────────────────────────────────────────────────────────────────────────
# BLOCK 13 · Chart 2: every guest as one person icon
# ──────────────────────────────────────────────────────────────────────────────
def guests(df: pd.DataFrame) -> dict:
    """
    One entry per unique guest NAME (guest1 and guest2 together), oldest first.
    A guest who was in several episodes appears once with several dates.
    Episodes without a guest (NO_GUEST) are not counted.

    Gender: guest1 uses the column gender_guest1, guest2 uses gender_guest2.
    If the same name has two different genders in the CSV, the first one in time wins.
    """
    eps = df[df["guest1"] != NO_GUEST].sort_values("published")

    people: dict[str, dict] = {}
    for row in eps.itertuples():
        for col in ("guest1", "guest2"):
            name = getattr(row, col)
            if not isinstance(name, str):
                continue
            name = name.strip()
            person = people.setdefault(name, {
                "name": name,
                "gender": "unidentified",
                "google": GOOGLE_URL.format(query=quote_plus(name)),
                "episodes": [],
            })
            gender = getattr(row, f"gender_{col}", None)  # gender_guest1 / gender_guest2
            if isinstance(gender, str) and person["gender"] == "unidentified":
                person["gender"] = gender
            person["episodes"].append({
                "date": fmt_date(row.published),
                "url": EPISODE_URL.format(video_id=row.video_id),
            })

    people_list = list(people.values())
    return {
        "people": people_list,
        "n_guests": len(people_list),
        "n_episodes": int(len(eps)),
        "gender_counts": {g: sum(p["gender"] == g for p in people_list)
                          for g in ("male", "female", "unidentified")},
    }


# ──────────────────────────────────────────────────────────────────────────────
# BLOCKS 15 + 19 · Charts 3 and 4: episodes with / without a politician as first guest
# ──────────────────────────────────────────────────────────────────────────────
def _record(r) -> dict:
    """One episode as a small dictionary (used by chart 3 and chart 4)."""
    names = [g.strip() for g in (r.guest1, r.guest2) if isinstance(g, str) and g != NO_GUEST]
    return {
        "id": r.video_id,
        "name": " & ".join(names),  # empty text = episode without a guest
        "guests": [{"name": g, "google": GOOGLE_URL.format(query=quote_plus(g))} for g in names],
        "party": r.party_guest1.strip() if isinstance(r.party_guest1, str) else "",
        "iso": r.published.strftime("%Y-%m-%d"),
        "date": fmt_date(r.published),
        "url": EPISODE_URL.format(video_id=r.video_id),
        "views": int(r.views),
        "likes": int(r.likes),
        "comments": int(r.comments),
    }


def all_episodes(df: pd.DataFrame) -> dict:
    """Block 1 (header): every episode, oldest first, with what the hover box shows. One bar = one episode."""
    keep = ("name", "date", "url", "views")
    return {"episodes": [{k: rec[k] for k in keep}
                         for rec in map(_record, df.sort_values("published").itertuples())]}


def politicians(df: pd.DataFrame) -> dict:
    """
    Chart 3. An episode counts as a "politician episode" if party_guest1 has a value.
    One entry per EPISODE (a politician who came twice appears twice), oldest first.
    """
    p = df[df["party_guest1"].notna()].sort_values("published")
    first = p["published"].min()
    return {
        "episodes": [_record(r) for r in p.itertuples()],
        "n_total": int(len(df)),                                   # all episodes in the CSV
        "start_iso": df["published"].min().strftime("%Y-%m-%d"),   # first episode ever
        "end_iso": df["published"].max().strftime("%Y-%m-%d"),     # latest episode
        "n_before": int((df["published"] < first).sum()),          # episodes before the first politician
    }


def top_episodes(df: pd.DataFrame, n: int = TOP_N) -> dict:
    """
    Chart 4. For EACH number (views, likes, comments) its own top n: once among the episodes with a politician
    as first guest and once among all other episodes (episodes without a guest included).
    Every list is sorted by its own number, highest first, so the order can differ between the three numbers.
    Result: {"politicians": {"views": [...], "likes": [...], "comments": [...]}, "others": {...}, ...}
    """
    is_pol = df["party_guest1"].notna()
    top = lambda part: {m: [_record(r) for r in part.nlargest(n, m).itertuples()] for m in METRICS}
    return {
        "politicians": top(df[is_pol]),
        "others": top(df[~is_pol]),
        "n_politicians": int(is_pol.sum()),
        "n_others": int((~is_pol).sum()),
    }


# ──────────────────────────────────────────────────────────────────────────────
# Quick check:  python data_prep.py
# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    videos = load_videos()
    ts, gs, ps, tp = topic_shift(videos), guests(videos), politicians(videos), top_episodes(videos)
    print(f"CSV used:                     {csv_path().name}")
    print(f"Episodes in CSV:              {len(videos)}")
    print(f"Header   bars (episodes):     {len(all_episodes(videos)['episodes'])}")
    print(f"Chart 1  episodes with topic: {ts['n']}  (per year: {dict(zip(ts['years'], ts['totals']))})")
    print(f"Chart 2  unique guests:       {gs['n_guests']} in {gs['n_episodes']} episodes  {gs['gender_counts']}")
    print(f"Chart 3  politician episodes: {len(ps['episodes'])}  (first: {ps['episodes'][0]['date']}, "
          f"{ps['n_before']} episodes before)")
    for m in METRICS:
        for group in ("politicians", "others"):
            print(f"Chart 4  top {TOP_N} {group:<11} by {m:<8}: "
                  f"{[(e['name'] or 'no guest') + ' ' + format(e[m], ',') for e in tp[group][m]]}")

    # sanity checks on the CSV (printed only if something looks wrong)
    names = {p["name"].casefold(): p["name"] for p in gs["people"]}
    if len(names) != gs["n_guests"]:
        print("CHECK: names that differ only in upper/lower case exist")
    unclassified = [p["name"] for p in gs["people"] if p["gender"] == "unidentified"]
    if unclassified:
        print(f"NOTE: {len(unclassified)} guests without a gender: {unclassified}")