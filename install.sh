#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="ai-theory-tutor"
CANONICAL_SKILL="${SCRIPT_DIR}/skills/${SKILL_NAME}"

if [[ ! -f "${CANONICAL_SKILL}/SKILL.md" ]]; then
  echo "Error: Canonical skill not found at ${CANONICAL_SKILL}/SKILL.md" >&2
  exit 1
fi

link_skill() {
  local label="$1"
  local target_dir="$2"
  local link_path="${target_dir}/${SKILL_NAME}"

  mkdir -p "${target_dir}"
  if [[ -L "${link_path}" ]]; then
    ln -sfn "${CANONICAL_SKILL}" "${link_path}"
    echo "[updated]   ${label}: ${link_path} -> ${CANONICAL_SKILL}"
  elif [[ -e "${link_path}" ]]; then
    echo "[skipped]   ${label}: ${link_path} already exists and is not a symlink (move or remove it first)." >&2
    return 1
  else
    ln -s "${CANONICAL_SKILL}" "${link_path}"
    echo "[installed] ${label}: ${link_path} -> ${CANONICAL_SKILL}"
  fi
}

usage() {
  cat <<EOF
Usage: ./install.sh [--antigravity] [--claude] [--codex] [--cline] [--all]

Creates symlinks pointing to the single source of truth:
  ${CANONICAL_SKILL}

Because symlinks share the same data/progress.json and data/curriculum.json,
your learning progress stays in sync across all agent harnesses.

Options:
  --antigravity   Install into ~/.gemini/config/skills/${SKILL_NAME}
  --claude        Install into ~/.claude/skills/${SKILL_NAME}
  --codex         Install into ~/.agents/skills/${SKILL_NAME}
  --cline         Install into ~/.cline/skills/${SKILL_NAME}
  --all           Install into all four harness skill directories
  -h, --help      Show this help
EOF
}

if [[ $# -eq 0 ]]; then
  usage
  exit 0
fi

# Always ensure workspace-local .agents/skills symlink exists
mkdir -p "${SCRIPT_DIR}/.agents/skills"
ln -sfn "../../skills/${SKILL_NAME}" "${SCRIPT_DIR}/.agents/skills/${SKILL_NAME}"
echo "[workspace] .agents/skills/${SKILL_NAME} -> ../../skills/${SKILL_NAME}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --antigravity)
      link_skill "Antigravity" "${HOME}/.gemini/config/skills"
      ;;
    --claude)
      link_skill "Claude Code" "${HOME}/.claude/skills"
      ;;
    --codex)
      link_skill "Codex" "${HOME}/.agents/skills"
      ;;
    --cline)
      link_skill "Cline" "${HOME}/.cline/skills"
      ;;
    --all)
      link_skill "Antigravity" "${HOME}/.gemini/config/skills"
      link_skill "Claude Code" "${HOME}/.claude/skills"
      link_skill "Codex" "${HOME}/.agents/skills"
      link_skill "Cline" "${HOME}/.cline/skills"
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage
      exit 1
      ;;
  esac
  shift
done
