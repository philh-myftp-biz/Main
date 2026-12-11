@echo off
cd /d "%~dp0"

call "E:\venv.bat" create activate install

pushd ".."
python.exe -m Indexer
popd

call "E:\venv.bat" deactivate

