# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Spec Agent System is a comprehensive Japanese specification document generation framework using multiple specialized AI agents. Six expert agents collaborate through a structured workflow to create complete software specifications.

## Commands

### Installation and Setup
```bash
# Install agent system (Python 3.x required)
python install.py

# Alternative installation methods
./install.sh   # Linux/macOS
install.bat    # Windows

# Uninstall
python uninstall.py
```

### Testing and Validation
```bash
# No built-in test suite - agents validate each other's output
# Manual validation through qa-reviewer-agent
@qa-reviewer-agent 仕様書の整合性をチェック
```

### Agent Invocation
```bash
# Start new project
@spec-master-agent プロジェクトを初期化

# Phase-specific agents
@requirement-analyst-agent 要求を分析
@system-architect-agent アーキテクチャを設計
@implementation-spec-agent 実装仕様を作成
@technical-writer-agent ドキュメントを整形
@qa-reviewer-agent 仕様書をレビュー
```

## Architecture

### Agent System Structure
The system consists of 6 specialized agents that work in a coordinated workflow:

1. **spec-master-agent**: Orchestrates the entire process, manages `progress.md` and `todo.md`
2. **requirement-analyst-agent**: Analyzes and documents requirements → `requirement_spec.md`
3. **system-architect-agent**: Designs system architecture → `architecture_design.md`, `data_model.md`
4. **implementation-spec-agent**: Creates implementation details → `implementation_spec.md`, `api_spec.md`, `test_spec.md`
5. **technical-writer-agent**: Formats and standardizes all documents
6. **qa-reviewer-agent**: Reviews and validates all specifications → `review_report.md`

### Workflow Coordination
The workflow is defined in `coordination_rules.yaml`:
- Sequential phases: Requirements → Architecture → Implementation → Documentation → Review
- Each agent can request support from others
- Master agent handles escalations and conflicts
- All agents update `progress.md` for tracking

### Key Files and Directories
```
spec-agent/
├── Agent Definitions (*.md files)
│   └── Each contains role, workflow, and communication rules
├── coordination_rules.yaml        # Workflow and escalation rules
├── install.py                     # Secure installer with validation
├── specifications/                # Generated output directory
├── progress.md                    # Real-time progress tracking
└── todo.md                       # Task management
```

### Inter-Agent Communication Protocol
- Agents communicate through structured markdown files
- Input validation required before processing
- Output follows predefined schemas in agent definition files
- Progress tracked in `progress.md`, tasks in `todo.md`
- Conflicts escalated through levels: Agent → Master → User

## Development Guidelines

### Language Conventions
- **Documentation**: Japanese for all specifications
- **Code Comments**: English for international compatibility
- **User Interaction**: Japanese primary, English supported
- **Error Messages**: Bilingual (Japanese primary, English secondary)

### Agent Development Practices
- Each agent action must be atomic and self-contained
- Always validate input/output against schemas
- Update `progress.md` and `todo.md` continuously
- Log errors to `progress.md` and attempt graceful recovery
- Use structured markdown for all agent outputs

### Customization Points
- User-level: `~/.claude/agents/spec-agent/[agent-name].md`
- Project-level: `./.claude/agents/[agent-name].md`
- Workflow rules: `coordination_rules.yaml`

## Common Workflows

### Complete Specification Generation
```bash
@spec-master-agent ECサイトの仕様書を作成
# Follow prompts through all phases
# Check specifications/ for outputs
```

### Partial Updates
```bash
# Add new requirements
@requirement-analyst-agent 新機能の要求を追加

# Update architecture for new requirements
@system-architect-agent アーキテクチャを更新

# Regenerate specific documents
@technical-writer-agent API仕様書を再生成
```

### Quality Assurance
```bash
# Full specification review
@qa-reviewer-agent 全仕様書の整合性をチェック

# Check specific documents
@qa-reviewer-agent requirement_spec.mdとarchitecture_design.mdの整合性を確認
```

## Error Handling and Recovery

### Common Issues
- **Missing Dependencies**: Run `python install.py` to ensure all files are present
- **Permission Errors**: Check write permissions for `specifications/` directory
- **Agent Communication Failures**: Check `progress.md` for error logs
- **Specification Conflicts**: Master agent will escalate to user for resolution

### Recovery Procedures
1. Check `progress.md` for last successful step
2. Review `todo.md` for pending tasks
3. Re-run failed agent with specific instructions
4. Use `@qa-reviewer-agent` to validate recovered state