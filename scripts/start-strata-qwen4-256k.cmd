@echo off
rem Avvia Qwen4-35B-A3B (Strata, 256k, MTP) sul preset salvato; API su http://127.0.0.1:8088/v1
call "%LOCALAPPDATA%\Strata\terminal\current\bin\strata.cmd" launch --preset qwen4-256k --no-tui --yes --restart
