@echo off
cd /d "%~dp0"

call "E:\venv.bat" create activate install

pushd ".."
python.exe -m API %*
popd

call "E:\venv.bat" deactivate

