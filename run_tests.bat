@echo off
echo ============================================================
echo Spec Agent System Integration Test
echo ============================================================
echo.

REM Python実行
python test_integration.py

IF %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================================
    echo SUCCESS: All tests passed!
    echo ============================================================
) ELSE (
    echo.
    echo ============================================================
    echo FAILED: Some tests failed
    echo ============================================================
)

pause