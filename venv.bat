@echo off

for %%A in (%*) do (
    call :%%~A
)
exit /b 0

:create
    if not exist ".venv\Scripts\activate.bat" (
        python -m venv ".venv"
    )
    exit /b 0

:install
    python -m pip install -r "requirements.txt"
    exit /b 0

:activate
    call ".venv\Scripts\activate.bat"
    exit /b 0

:deactivate
    call ".venv\Scripts\deactivate.bat"
    exit /b 0

