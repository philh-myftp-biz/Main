@echo off
cd /d "%~dp0"

call "E:\venv.bat" create activate install

pushd ".."
for /f "tokens=1*" %%A in ("%*") do (
    python.exe -m AI.%%A %%B
)
popd

call "E:\venv.bat" deactivate

