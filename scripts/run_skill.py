#!/usr/bin/env python3
"""Python runner and input validator for xnk-demurrage-detention-container."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "261",
  "slug": "xnk-demurrage-detention-container",
  "title": "Quản trị thời gian lưu container (DEM/DET) và tránh phí phạt cảng",
  "description": "Kiểm soát định mức ngày miễn phí lưu bãi tại cảng (DEM), lưu vỏ container tại kho (DET) và lưu bãi cảng (Storage), quy trình xin gia hạn Free Time và xử lý tối ưu để tránh chi phí phạt lũy tiến.",
  "category": "Xuất Nhập Khẩu, Hải quan & Logistics",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin lịch trình tàu (ETA/ETD)",
      "detail": "Ngày tàu cập cảng thực tế (ATA) hoặc ngày hạ bãi chờ xuất."
    },
    {
      "field": "Loại container & số lượng",
      "detail": "20DC, 40DC, 40HC, hay container lạnh (Reefer - phí cắm điện và lưu cont rất cao)."
    },
    {
      "field": "Chính sách Free Time trên Booking/Arrival Notice",
      "detail": "Số ngày miễn DEM, DET (hoặc gộp Combined DEM/DET) tại cảng đến/cảng đi."
    },
    {
      "field": "Tiến độ thông quan & năng lực rút hàng",
      "detail": "Thời gian dự kiến hoàn tất kiểm tra chuyên ngành, lấy hàng và trả vỏ rỗng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân biệt rõ 3 loại phí lưu giữ: DEM, DET và Storage",
      "actions": [
        "DEM (Demurrage): Phí hãng tàu thu khi container đầy nằm tại bãi cảng quá hạn.",
        "DET (Detention): Phí hãng tàu thu khi khách hàng giữ vỏ container ở ngoài cảng (từ lúc lấy cont ra khỏi cảng đến khi trả vỏ rỗng về depot) quá hạn.",
        "Storage: Phí cảng thu trực tiếp cho việc sử dụng diện tích bãi cảng (khác với DEM của hãng tàu)."
      ]
    },
    {
      "stepTitle": "Đàm phán xin thêm Free Time trước khi tàu chạy",
      "actions": [
        "Đối với hàng nhập có kiểm tra chuyên ngành hoặc hàng nhiều container, yêu cầu Forwarder/hãng tàu cấp tối thiểu 10-14 ngày Combined DEM/DET (hoặc 7 ngày DEM + 7 ngày DET) ngay trên Booking.",
        "Yêu cầu xác nhận chính sách Free Time bằng văn bản hoặc ghi rõ trên Booking Confirmation để làm căn cứ đối soát khi tàu cập cảng."
      ]
    },
    {
      "stepTitle": "Lập bảng theo dõi đếm ngược (Countdown) từ ngày tàu cập (ATA)",
      "actions": [
        "Ghi nhận ngày bắt đầu tính DEM (thường là ngày tàu cập hoặc ngày dỡ hàng xong) và ngày hết hạn miễn phí (Last Free Day).",
        "Thiết lập cảnh báo trước 48 giờ khi sắp hết hạn DEM để thúc đẩy thông quan hoặc xin Mang hàng về bảo quản."
      ]
    },
    {
      "stepTitle": "Tối ưu phương án rút hàng và trả vỏ rỗng",
      "actions": [
        "Nếu kẹt thông quan tại cảng quá lâu với hàng rời/hàng không cần nguyên seal, cân nhắc phương án rút ruột sang xe tải tại cảng (nếu được phép) để giải phóng vỏ cont.",
        "Kiểm tra đúng Depot chỉ định trả vỏ rỗng trên Lệnh hạ rỗng, vệ sinh sạch sẽ và chụp ảnh vỏ trước khi giao để tránh bị phạt phí sửa chữa/vệ sinh vô lý."
      ]
    },
    {
      "stepTitle": "Quyết toán phí phát sinh và thu hồi tiền cược container",
      "actions": [
        "Đối chiếu hóa đơn DEM/DET/Storage của hãng tàu và cảng trước khi thanh toán để tránh tính trùng ngày lễ hoặc sai mức bậc thang.",
        "Nộp phiếu hạ rỗng (EIR) và biên lai cược vỏ để làm thủ tục hoàn tiền Container Deposit đúng hạn."
      ]
    }
  ],
  "rules": [
    "Biểu phí DEM/DET luôn tính theo BẬC THANG LŨY TIẾN (ví dụ: ngày 1-5 giá X USD/ngày, ngày 6-10 giá 2X USD/ngày, từ ngày 11 giá 3X USD/ngày).",
    "Phí DEM/DET với container lạnh (Reefer) hoặc container đặc biệt (Open Top, Flat Rack) thường cao gấp 2-4 lần container khô (Dry).",
    "Combined DEM/DET có lợi hơn tách rời vì tổng số ngày được dùng linh hoạt giữa lưu cảng và lưu ngoài cảng."
  ],
  "pitfalls": [
    "Nhầm lẫn giữa DEM của hãng tàu và phí lưu bãi (Storage) của cảng, dẫn đến dự toán thiếu chi phí.",
    "Đợi hàng về đến cảng rồi mới xin gia hạn Free Time (lúc này hãng tàu gần như không duyệt hoặc chỉ giảm rất ít).",
    "Quên làm thủ tục hoàn tiền cược container (Container Deposit) sau khi trả vỏ rỗng đúng hạn."
  ],
  "checklist": [
    "Bảng theo dõi hạn DEM/DET/Storage (Countdown Tracker) cho từng lô hàng.",
    "Mẫu email đàm phán xin gia hạn Free Time gửi hãng tàu/Forwarder.",
    "Bảng so sánh chi phí giữ container tại cảng vs kéo về kho bảo quản.",
    "Checklist trả vỏ rỗng tại Depot và thu hồi tiền cược container."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
