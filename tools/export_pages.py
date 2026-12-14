"""Export the catalog previews and playable audio for GitHub Pages."""

import argparse
import base64
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath

from rebuild_catalog import AUDIO_TYPES, DATA_START, IMAGE_TYPES, ROOT


EXTENSIONS = {mime: suffix for suffix, mime in {**IMAGE_TYPES, **AUDIO_TYPES}.items()}
EXTENSIONS["image/jpeg"] = ".jpg"


def export_media(record, key, output):
    value = record.get(key)
    if not value:
        return
    header, _, encoded = value.partition(",")
    if not header.startswith("data:") or not header.endswith(";base64"):
        raise ValueError(f"Expected embedded media for {key}")
    extension = EXTENSIONS[header[5:-7]]
    content = base64.b64decode(encoded, validate=True)
    name = sha256(content).hexdigest() + extension
    path = output / "media" / name
    if not path.exists():
        path.write_bytes(content)
    record[key] = "./media/" + name


def without_local_paths(record):
    if isinstance(record, dict):
        return {
            key: without_local_paths(value)
            for key, value in record.items()
            if key not in {"local_path", "preview_path", "animated_preview_path"}
            and not (isinstance(value, str) and value.startswith(("/workspace/scratch/", "/workspace/tasks/")))
        }
    if isinstance(record, list):
        return [without_local_paths(item) for item in record]
    return record


def export_pages(output):
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    before, start, rest = html.partition(DATA_START)
    data, end, after = rest.partition("</script>")
    if not start or not end:
        raise ValueError("Cannot locate embedded catalog data in index.html")
    if output.exists() and any(output.iterdir()):
        raise ValueError("The Pages export directory must be empty.")
    catalog = json.loads(data)
    (output / "media").mkdir(parents=True)

    for asset in catalog["assets"]:
        export_media(asset, "thumbnail", output)
        export_media(asset, "animated_thumbnail", output)
        if asset.get("audio_data"):
            asset["download_filename"] = PurePosixPath(asset["local_path"]).name
            export_media(asset, "audio_data", output)
    for sequence in catalog.get("motion_sequences", []):
        for step in sequence["timeline"]:
            export_media(step, "thumbnail", output)

    catalog["presentation"] = "web"
    catalog["summary"]["web_preview_count"] = sum(
        bool(asset.get("thumbnail") or asset.get("audio_data")) for asset in catalog["assets"]
    )
    media = list((output / "media").iterdir())
    catalog["summary"]["web_media_bytes"] = sum(path.stat().st_size for path in media)
    payload = json.dumps(without_local_paths(catalog), ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("<", "\\u003c")
    (output / "index.html").write_bytes((before + start + payload + end + after).encode("utf-8"))
    (output / ".nojekyll").touch()
    print(f"Exported {len(media):,} media files to {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new or empty export directory")
    export_pages(parser.parse_args().output)
