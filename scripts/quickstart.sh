#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="261"
SKILL_SLUG="xnk-demurrage-detention-container"
REPO_URL="https://github.com/vbc-official/xnk-demurrage-detention-container.git"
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
  printf '  - %s: %s\n' "Thông tin lịch trình tàu (ETA/ETD)" "Ngày tàu cập cảng thực tế (ATA) hoặc ngày hạ bãi chờ xuất."
  printf '  - %s: %s\n' "Loại container & số lượng" "20DC, 40DC, 40HC, hay container lạnh (Reefer - phí cắm điện và lưu cont rất cao)."
  printf '  - %s: %s\n' "Chính sách Free Time trên Booking/Arrival Notice" "Số ngày miễn DEM, DET (hoặc gộp Combined DEM/DET) tại cảng đến/cảng đi."
  printf '  - %s: %s\n' "Tiến độ thông quan & năng lực rút hàng" "Thời gian dự kiến hoàn tất kiểm tra chuyên ngành, lấy hàng và trả vỏ rỗng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng theo dõi hạn DEM/DET/Storage (Countdown Tracker) cho từng lô hàng."
  printf '%s\n' "2. [ ] Mẫu email đàm phán xin gia hạn Free Time gửi hãng tàu/Forwarder."
  printf '%s\n' "3. [ ] Bảng so sánh chi phí giữ container tại cảng vs kéo về kho bảo quản."
  printf '%s\n' "4. [ ] Checklist trả vỏ rỗng tại Depot và thu hồi tiền cược container."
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
