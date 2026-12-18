"""Original Inside Airbnb detailed files, not the summary CSVs."""
import hashlib
from pathlib import Path
import shutil
from urllib.request import urlopen

SOURCES = {
    "Edinburgh": (
        "united-kingdom/scotland/edinburgh/2026-09-19",
        "1a3faf60bd3a79a91080cc1d3253eaf79f4f1da0db5ed59317c478e3ff8c3980",
        "c4ca4b0aac4f4a710d5381d704d74fa01e60734e9a523391010438b8b6317532",
    ),
    "Istanbul": (
        "turkey/marmara/istanbul/2026-09-25",
        "31f2e0429015e9111e06360f0124e2b4c6b1f24ac0d1b702290f4572e4bb8d21",
        "e66d7b1f3459067c2adb529d184ca66ede22420441373d072270989230b2efa3",
    ),
}


def prepare(city):
    folder = Path("data") / city
    folder.mkdir(parents=True, exist_ok=True)
    source, *digests = SOURCES[city]
    for filename, expected in zip(("listings.csv.gz", "reviews.csv.gz"), digests, strict=True):
        target = folder / filename
        candidate = target
        if not target.exists():
            url = f"https://data.insideairbnb.com/{source}/data/{filename}"
            print(f"Downloading {url}", flush=True)
            candidate = target.with_suffix(".gz.part")
            with urlopen(url, timeout=120) as response, candidate.open("wb") as stream:
                shutil.copyfileobj(response, stream)
        with candidate.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"Unexpected snapshot: {candidate}. Use {source}/data/{filename}.")
        if candidate != target:
            candidate.replace(target)
    return folder
