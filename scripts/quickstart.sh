#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="191"
SKILL_SLUG="sls-dealer-channel-partner-policy"
REPO_URL="https://github.com/vbc-official/sls-dealer-channel-partner-policy.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Cấu trúc giá bán lẻ đề xuất (RRP) & Giá vốn" "Giá bán lẻ thị trường mong muốn và tổng biên độ chiết khấu tối đa có thể chia cho toàn hệ thống kênh."
  printf '  - %s: %s\n' "Phân cấp đối tác dự kiến" "Nhà phân phối độc quyền vùng (NPP), Đại lý cấp 1, Đại lý cấp 2, CTV/Affiliate."
  printf '  - %s: %s\n' "Kênh bán hàng hiện hữu" "Tỷ trọng bán trực tiếp của công ty (Website, Sàn TMĐT, B2B Sales) so với kênh đại lý."
  printf '  - %s: %s\n' "Rủi ro thị trường hiện tại" "Tình trạng phá giá, hàng giả, hoặc tranh chấp khách hàng giữa các kênh."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Tài liệu Chính sách đại lý & Nhà phân phối (Chiết khấu, Thưởng Rebate, Điều kiện công nợ, Hỗ trợ MDF)."
  printf '%s\n' "2. [ ] Quy chế Bảo vệ cơ hội (Deal Registration) và Phân định ranh giới kênh bán trực tiếp vs đại lý."
  printf '%s\n' "3. [ ] Chế tài xử lý vi phạm bán lấn vùng và bán phá giá."
  printf '%s\n' "4. [ ] Khung nội dung cốt lõi cho Hợp đồng nguyên tắc đại lý thương mại."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
