from setuptools import find_namespace_packages, setup
from pip_requirements_parser import RequirementsFile
from fnmatch import fnmatch
from pathlib import Path

EXCLUDES = [".git*", "*.venv*", "*__pycache__*", "*.egg-info*", "build*", "dist*"]

# Auto-discover all subpackages recursively
packages = ["server_main"]
for pkg in find_namespace_packages(".", EXCLUDES):
    packages.append(f"server_main.{pkg}")

# Auto-discover every requirements.txt and map it to [Folder.Subfolder]
extras_require = {}
for req_file in Path(".").rglob("requirements.txt"):

    if any(fnmatch(part, pat) for part in req_file.parts for pat in EXCLUDES):
        continue

    name = "-".join(req_file.parent.parts).lower() # e.g., Plex/Torrenting -> "plex-torrenting"
    rf = RequirementsFile.from_file(str(req_file))
    extras_require[name] = [req.dumps() for req in rf.requirements]

setup(
    package_dir = {"server_main": "."},
    packages = packages,
    extras_require = extras_require,
)

