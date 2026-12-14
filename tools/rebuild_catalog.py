"""Synchronize the offline catalog and checksums from manifest.json."""

import argparse
import base64
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
DATA_START = '<script id="catalog-data" type="application/json">'
PACKAGE_DIRS = ("appendix", "assets", "previews", "provenance")
PACKAGE_FILES = (
    "README.txt", "README_audio.txt", "assets.jsonl", "audio_catalog.json",
    "index.html", "manifest.json", "reference_overview.jpg",
    "shot_reference_example.json", "sources.json", "video_references.json",
    "tools/rebuild_catalog.py", "tools/export_pages.py",
)
IMAGE_TYPES = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg",
               ".jpeg": "image/jpeg", ".gif": "image/gif", ".avif": "image/avif"}
AUDIO_TYPES = {".wav": "audio/wav", ".mp3": "audio/mpeg", ".m4a": "audio/mp4",
               ".ogg": "audio/ogg", ".webm": "audio/webm", ".aac": "audio/aac"}
INLINE_AUDIO_LIMIT = 1024 * 1024


def embed_file(relative_path, media_types):
    path = Path(relative_path)
    if path.is_absolute() or ".." in path.parts or path.parts[0] not in PACKAGE_DIRS:
        raise ValueError(f"Invalid media path: {relative_path}")
    mime = media_types[path.suffix.lower()]
    encoded = base64.b64encode((ROOT / path).read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def is_sound(asset):
    return asset["type"] == "audio" or asset["series_id"] == "sound-effects"


def refresh_summary(manifest):
    assets = manifest["assets"]
    downloaded = [asset for asset in assets if asset["downloaded"]]
    types = Counter(asset["type"] for asset in downloaded)
    primary = urlsplit(manifest["provenance"]["primary_repository"]).path.strip("/")
    manifest["summary"].update(
        indexed=len(assets),
        downloaded=len(downloaded),
        bytes=sum(asset["bytes"] for asset in downloaded),
        series_counts=dict(Counter(asset["series_name"] for asset in assets)),
        downloaded_series_counts=dict(Counter(asset["series_name"] for asset in downloaded)),
        type_counts=dict(types),
        upstream_indexed=sum(asset["provenance_provider"] == primary for asset in assets),
        not_downloaded=len(assets) - len(downloaded),
        sources=len(manifest["sources"]),
        measured_valid=sum(asset.get("measured_media", {}).get("valid") is True for asset in downloaded),
        alpha_sample_true=sum(asset.get("alpha") is True for asset in downloaded),
        audio_downloaded=types["audio"],
        audio_reference_records=sum(is_sound(asset) and not asset["downloaded"] for asset in assets),
        visual_downloaded=types["image"] + types["gif"] + types["video"],
        primary_downloaded=sum(asset["provenance_provider"] == primary for asset in downloaded),
    )


def build_outputs(manifest):
    assets = manifest["assets"]
    embedded = []
    for asset in assets:
        preview = asset.get("preview_path")
        copy = dict(asset, thumbnail=embed_file(preview, IMAGE_TYPES) if preview else None)
        if asset.get("animated_preview_path"):
            copy["animated_thumbnail"] = embed_file(asset["animated_preview_path"], IMAGE_TYPES)
        if (asset["downloaded"] and asset["type"] == "audio"
                and (asset["bytes"] <= INLINE_AUDIO_LIMIT or asset.get("motion_cues"))):
            copy["audio_data"] = embed_file(asset["local_path"], AUDIO_TYPES)
        embedded.append(copy)

    catalog = dict(manifest, assets=embedded)
    if "motion_sequences" in manifest:
        catalog["motion_sequences"] = []
        for sequence in manifest["motion_sequences"]:
            timeline = []
            for step in sequence["timeline"]:
                preview = step.get("preview_path")
                timeline.append(dict(step, thumbnail=embed_file(preview, IMAGE_TYPES)) if preview else step)
            catalog["motion_sequences"].append(dict(sequence, timeline=timeline))
    data = json.dumps(catalog, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("<", "\\u003c")
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    before, start, rest = html.partition(DATA_START)
    _, end, after = rest.partition("</script>")
    if not start or not end:
        raise ValueError("Cannot locate embedded catalog data in index.html")

    audio_catalog = {
        "checked_at": manifest.get("audio_updated_at", manifest["checked_at"]),
        "downloaded_audio_count": manifest["summary"]["audio_downloaded"],
        "reference_only_count": manifest["summary"]["audio_reference_records"],
        "items": [asset for asset in assets if is_sound(asset)],
    }
    return {
        "manifest.json": json.dumps(manifest, ensure_ascii=False, indent=2).encode("utf-8"),
        "sources.json": json.dumps(manifest["sources"], ensure_ascii=False, indent=2).encode("utf-8"),
        "audio_catalog.json": json.dumps(audio_catalog, ensure_ascii=False, indent=2).encode("utf-8"),
        "assets.jsonl": "".join(json.dumps(asset, ensure_ascii=False) + "\n" for asset in assets).encode("utf-8"),
        "index.html": (before + start + data + end + after).encode("utf-8"),
    }


def build_checksums(outputs):
    paths = set(PACKAGE_FILES)
    for folder in PACKAGE_DIRS:
        paths.update(path.relative_to(ROOT).as_posix() for path in (ROOT / folder).rglob("*") if path.is_file())
    checksums = {}
    for path in sorted(paths, key=lambda path: PurePosixPath(path).parts):
        content = outputs[path] if path in outputs else (ROOT / path).read_bytes()
        checksums[path] = sha256(content).hexdigest()
    return checksums


def validate_sequences(manifest):
    assets = {asset["id"]: asset for asset in manifest["assets"]}
    if len(assets) != len(manifest["assets"]):
        raise ValueError("Duplicate asset IDs in manifest.json")
    sequence_ids = set()
    for sequence in manifest.get("motion_sequences", []):
        key = sequence["id"]
        timeline = sequence["timeline"]
        loop_start = sequence.get("loop_start_index", 0)
        if key in sequence_ids or not timeline or type(loop_start) is not int or not 0 <= loop_start < len(timeline):
            raise ValueError(f"Invalid motion sequence: {key}")
        sequence_ids.add(key)
        source_id = sequence.get("source_asset_id")
        if source_id and (source_id not in assets or assets[source_id]["frames"] != len(timeline)):
            raise ValueError(f"Motion frame count differs from source: {key}")
        for index, step in enumerate(timeline):
            asset = assets.get(step["asset_id"])
            duration = step["duration_ms"]
            if (not asset or not asset["downloaded"] or not (step.get("preview_path") or asset.get("preview_path"))
                    or type(duration) is not int or duration <= 0):
                raise ValueError(f"Invalid frame in {key}: {step}")
            if source_id and (step["asset_id"] != source_id or step.get("frame_index") != index or not step.get("preview_path")):
                raise ValueError(f"Extracted frames must follow the source order: {key} frame {index + 1}")


def validate_sound_cues(manifest):
    sequences = {sequence["id"]: sequence for sequence in manifest.get("motion_sequences", [])}
    for asset in manifest["assets"]:
        for cue in asset.get("motion_cues", []):
            sequence = sequences.get(cue["sequence_id"])
            index = cue["step_index"]
            if (asset["type"] != "audio" or not asset["downloaded"] or not sequence
                    or type(cue.get("preview", True)) is not bool
                    or type(index) is not int or not 0 <= index < len(sequence["timeline"])):
                raise ValueError(f"Invalid motion cue for {asset['id']}: {cue}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check generated files without writing them")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "manifest.json").read_bytes())
    validate_sequences(manifest)
    validate_sound_cues(manifest)
    refresh_summary(manifest)
    outputs = build_outputs(manifest)
    checksums = build_checksums(outputs)
    for asset in manifest["assets"]:
        if asset["downloaded"] and checksums.get(asset["local_path"]) != asset["sha256"]:
            raise ValueError(f"Original file differs from its manifest hash: {asset['id']}")
    outputs["SHA256SUMS"] = "".join(f"{digest}  {path}\n" for path, digest in checksums.items()).encode("utf-8")

    stale = []
    for name, content in outputs.items():
        path = ROOT / name
        if not path.is_file() or path.read_bytes() != content:
            stale.append(name)
    if args.check and stale:
        parser.exit(1, "Out of sync: " + ", ".join(stale) + "\n")
    for name in stale:
        path = ROOT / name
        with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(outputs[name])
        try:
            temporary.replace(path)
        finally:
            if temporary.exists():
                temporary.unlink()

    print(f"{len(manifest['assets'])} asset records, {len(checksums)} checksummed files")


if __name__ == "__main__":
    main()
