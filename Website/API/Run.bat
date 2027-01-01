@echo off
cd /d "%~dp0"

call "E:\venv.bat" create activate install

mklink /J "%~dp0\.venv\Lib\site-packages\Torrenting" "E:\Plex\Torrenting"

pushd ".."
python.exe -m API %*
popd

call "E:\venv.bat" deactivate

