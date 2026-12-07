set -e
git add -u . || true
# Also pick up new files, but only in the source folders, so a stray file
# dropped in the repo root is never pushed by accident.
git add content pelican-themes pelican-plugins || true
git commit -mcommit || true
git pull --rebase
./venv/bin/pelican content -s pelicanconf.py
cp keybase.txt docs/
cp CNAME docs/CNAME
git add docs
git commit -mdocs
git push
