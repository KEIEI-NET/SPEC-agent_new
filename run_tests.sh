#!/bin/bash

echo "============================================================"
echo "Spec Agent System Integration Test"
echo "============================================================"
echo

# Python実行
python3 test_integration.py || python test_integration.py

if [ $? -eq 0 ]; then
    echo
    echo "============================================================"
    echo "SUCCESS: All tests passed!"
    echo "============================================================"
else
    echo
    echo "============================================================"
    echo "FAILED: Some tests failed"
    echo "============================================================"
fi