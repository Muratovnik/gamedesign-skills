import io
import posixpath
import subprocess
import zipfile
from pathlib import PurePosixPath
from urllib.parse import urlsplit

from check import ROOT, document

BASE = "67a0df0beacd3c415b0fece2cebfbe0e5dadb0d7"
SKILLS = ROOT / "skills"


def sources():
    data = subprocess.check_output(
        ["git", "archive", "--format=zip", BASE, "skills"], cwd=ROOT
    )
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        return {PurePosixPath(name).relative_to("skills"): archive.read(name)
                for name in archive.namelist() if not name.endswith("/")}


def location(owner, source):
    if source.parts[0] == owner:
        return source.relative_to(owner)
    if source.name == "SKILL.md":
        source = source.with_name("method.md")
    return "references" / source


def export(files):
    links = {}
    for path, data in files.items():
        if path.suffix == ".md":
            links[path] = [url.path for url in map(urlsplit, document(data.decode())[0])
                           if url.path and not url.scheme and not url.netloc]

    for entry in files:
        if entry.name != "SKILL.md":
            continue
        owner = entry.parts[0]
        pending = {path for path in files if path.parts[0] == owner}
        visited = set()
        while pending:
            path = pending.pop()
            if path in visited:
                continue
            visited.add(path)
            dest = location(owner, path)
            data = files[path]
            for href in links.get(path, ()):
                target = PurePosixPath(posixpath.normpath(path.parent / href))
                pending.add(target)
                relative = posixpath.relpath(location(owner, target), dest.parent)
                data = data.replace(b"](" + href.encode(), b"](" + relative.encode())
            yield SKILLS / owner / dest, data

        providers = {path.parts[0] for path in visited}
        for path in files.keys() - visited:
            if path.parts[0] in providers and path.parts[1] in {"assets", "scripts"}:
                yield SKILLS / owner / location(owner, path), files[path]


if __name__ == "__main__":
    files = sources()
    outputs = dict(export(files))
    for path, data in outputs.items():
        if path.resolve() != path or not path.is_relative_to(SKILLS):
            raise ValueError(path)
        if path.exists() and path.read_bytes() not in (data, files.get(path.relative_to(SKILLS))):
            raise ValueError(f"Would overwrite local changes in {path}")
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
