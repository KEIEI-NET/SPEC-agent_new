#!/usr/bin/env python3
"""
簡易動作確認スクリプト
"""
import sys
import os
from pathlib import Path

def check_files():
    """ファイル存在確認"""
    print("=== ファイル存在確認 ===")
    
    files = [
        "README.md",
        "install.py",
        "coordination_rules.yaml",
        "spec-master-agent.md"
    ]
    
    current_dir = Path(__file__).parent
    all_ok = True
    
    for file in files:
        file_path = current_dir / file
        if file_path.exists():
            print(f"✓ {file}: OK")
        else:
            print(f"✗ {file}: NOT FOUND")
            all_ok = False
    
    return all_ok

if __name__ == "__main__":
    print("Spec Agent System - 簡易チェック")
    print("-" * 40)
    
    if check_files():
        print("\n✅ 基本ファイル: すべて存在")
        sys.exit(0)
    else:
        print("\n❌ 一部ファイルが不足")
        sys.exit(1)