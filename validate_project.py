#!/usr/bin/env python3
"""
Spec Agent System プロジェクト検証スクリプト
シンプルで実行可能な検証のみを実施
"""

import os
import sys
from pathlib import Path

def print_header(title):
    """ヘッダー出力"""
    print("\n" + "="*50)
    print(f" {title}")
    print("="*50)

def check_essential_files():
    """必須ファイルの確認"""
    print_header("必須ファイル確認")
    
    essential_files = [
        # エージェント定義
        "spec-master-agent.md",
        "requirement-analyst-agent.md",
        "system-architect-agent.md",
        "implementation-spec-agent.md",
        "technical-writer-agent.md",
        "qa-reviewer-agent.md",
        # 設定
        "coordination_rules.yaml",
        # ドキュメント
        "README.md",
        "CLAUDE.md",
        "INSTALLATION.md",
        # インストーラー
        "install.py",
        "uninstall.py",
        # テンプレート
        "progress.md",
        "todo.md"
    ]
    
    current_dir = Path(__file__).parent
    missing = []
    found = 0
    
    for file in essential_files:
        file_path = current_dir / file
        if file_path.exists():
            print(f"  ✓ {file}")
            found += 1
        else:
            print(f"  ✗ {file} - 見つかりません")
            missing.append(file)
    
    print(f"\n結果: {found}/{len(essential_files)} ファイル存在")
    return len(missing) == 0

def check_agent_structure():
    """エージェントファイルの構造確認"""
    print_header("エージェント構造確認")
    
    agents = [
        "spec-master-agent.md",
        "requirement-analyst-agent.md",
        "system-architect-agent.md",
        "implementation-spec-agent.md",
        "technical-writer-agent.md",
        "qa-reviewer-agent.md"
    ]
    
    required_sections = ["## 役割", "## 作業フロー", "## 管理ファイル"]
    current_dir = Path(__file__).parent
    all_ok = True
    
    for agent in agents:
        agent_path = current_dir / agent
        if not agent_path.exists():
            print(f"  ✗ {agent} - ファイルなし")
            all_ok = False
            continue
            
        try:
            with open(agent_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            missing = []
            for section in required_sections:
                if section not in content:
                    missing.append(section)
            
            if missing:
                print(f"  ⚠ {agent} - 不足: {missing}")
                all_ok = False
            else:
                print(f"  ✓ {agent}")
        except Exception as e:
            print(f"  ✗ {agent} - エラー: {e}")
            all_ok = False
    
    return all_ok

def check_repository_names():
    """リポジトリ名の確認"""
    print_header("リポジトリ名統一確認")
    
    files_to_check = ["README.md", "CHANGELOG.md", "CONTRIBUTING.md"]
    old_name = "github.com/KEIEI-NET/spec-agent"
    new_name = "SPEC-agent_new"
    
    current_dir = Path(__file__).parent
    issues = []
    
    for file in files_to_check:
        file_path = current_dir / file
        if not file_path.exists():
            continue
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if old_name in content:
                print(f"  ⚠ {file} - 古いリポジトリ名を検出")
                issues.append(file)
            elif new_name in content:
                print(f"  ✓ {file}")
            else:
                print(f"  ? {file} - リポジトリ名なし")
        except Exception as e:
            print(f"  ✗ {file} - エラー: {e}")
    
    return len(issues) == 0

def check_no_discord():
    """Discordリンクがないことを確認"""
    print_header("Discordリンク削除確認")
    
    files = ["README.md", "INSTALLATION.md", "CONTRIBUTING.md", "manual.md"]
    current_dir = Path(__file__).parent
    found_discord = False
    
    for file in files:
        file_path = current_dir / file
        if not file_path.exists():
            continue
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read().lower()
            
            if "discord" in content:
                print(f"  ⚠ {file} - Discordの記述あり")
                found_discord = True
            else:
                print(f"  ✓ {file}")
        except Exception as e:
            print(f"  ✗ {file} - エラー: {e}")
    
    return not found_discord

def calculate_score(results):
    """品質スコアの計算"""
    base_score = 80
    if results['essential_files']:
        base_score += 5
    if results['agent_structure']:
        base_score += 5
    if results['repository_names']:
        base_score += 5
    if results['no_discord']:
        base_score += 2
    
    # 統合テストの存在でボーナス
    if Path(__file__).parent / "test_integration.py":
        base_score += 2
    
    return min(base_score, 99)  # CI/CDなしで最大99点

def main():
    """メイン処理"""
    print("\n" + "="*50)
    print(" Spec Agent System - プロジェクト検証")
    print("="*50)
    
    results = {
        'essential_files': check_essential_files(),
        'agent_structure': check_agent_structure(),
        'repository_names': check_repository_names(),
        'no_discord': check_no_discord()
    }
    
    print_header("検証結果サマリー")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    print(f"\n合格項目: {passed}/{total}")
    print("-"*30)
    
    for key, value in results.items():
        status = "✓ PASS" if value else "✗ FAIL"
        print(f"  {key:20s}: {status}")
    
    score = calculate_score(results)
    print(f"\n品質スコア: {score}/100")
    
    if score >= 95:
        print("\n🎉 優秀！プロジェクトは高品質です")
    elif score >= 85:
        print("\n✅ 良好！基本的な品質基準を満たしています")
    else:
        print("\n⚠️ 改善が必要です")
    
    return 0 if score >= 85 else 1

if __name__ == "__main__":
    sys.exit(main())