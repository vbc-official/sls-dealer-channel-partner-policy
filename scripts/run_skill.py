#!/usr/bin/env python3
"""Python runner and input validator for sls-dealer-channel-partner-policy."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "191",
  "slug": "sls-dealer-channel-partner-policy",
  "title": "Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh",
  "description": "Xây dựng cấu trúc Chính sách kênh phân phối (Đại lý cấp 1, cấp 2, CTV, Nhà phân phối vùng) gồm bậc chiết khấu, thưởng doanh số (Rebate), bảo vệ vùng bán hàng và cơ chế giải quyết xung đột giá giữa kênh bán trực tiếp và đại lý.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Cấu trúc giá bán lẻ đề xuất (RRP) & Giá vốn",
      "detail": "Giá bán lẻ thị trường mong muốn và tổng biên độ chiết khấu tối đa có thể chia cho toàn hệ thống kênh."
    },
    {
      "field": "Phân cấp đối tác dự kiến",
      "detail": "Nhà phân phối độc quyền vùng (NPP), Đại lý cấp 1, Đại lý cấp 2, CTV/Affiliate."
    },
    {
      "field": "Kênh bán hàng hiện hữu",
      "detail": "Tỷ trọng bán trực tiếp của công ty (Website, Sàn TMĐT, B2B Sales) so với kênh đại lý."
    },
    {
      "field": "Rủi ro thị trường hiện tại",
      "detail": "Tình trạng phá giá, hàng giả, hoặc tranh chấp khách hàng giữa các kênh."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết kế Cấu trúc phân cấp đối tác và Bậc chiết khấu",
      "actions": [
        "Quy định điều kiện đầu vào cho từng cấp (doanh số cam kết tối thiểu theo quý, năng lực kho bãi/nhân sự, mức nhập đơn đầu).",
        "Thiết lập bậc thang chiết khấu hợp lý đảm bảo khoảng cách biên lợi nhuận rõ ràng giữa NPP, Đại lý cấp 1 và Đại lý cấp 2."
      ]
    },
    {
      "stepTitle": "Xây dựng cơ chế Thưởng doanh số (Rebate) và Hỗ trợ Marketing",
      "actions": [
        "Tách phần quyền lợi thành Chiết khấu cứng trên đơn hàng + Thưởng đạt/vượt KPI quý/năm (Rebate) dựa trên Sell-out hoặc Sell-in thanh toán đúng hạn.",
        "Thiết lập quỹ hỗ trợ Marketing đồng thương hiệu (MDF - Market Development Fund) cho các đại lý tuân thủ tốt chính sách."
      ]
    },
    {
      "stepTitle": "Thiết lập cơ chế Bảo vệ cơ hội (Deal Registration) và Phân vùng",
      "actions": [
        "Với B2B: Xây dựng cổng đăng ký cơ hội (Deal Registration); đại lý nào khai báo Lead trước và được duyệt sẽ được bảo vệ giá ưu đãi trong 60-90 ngày.",
        "Với phân phối hàng hóa: Phân định rõ ranh giới địa lý hoặc kênh bán (ví dụ: Kênh siêu thị MT vs Kênh truyền thống GT vs Sàn TMĐT)."
      ]
    },
    {
      "stepTitle": "Kiểm soát xung đột kênh và chống bán phá giá",
      "actions": [
        "Công bố Giá bán lẻ khuyến nghị (MSRP/MAP) và chính sách quản lý gian hàng chính hãng (Official Store) không bán thấp hơn giá đại lý.",
        "Áp dụng mã truy xuất (Serial/QR code) trên lô hàng xuất cho từng NPP để phát hiện nguồn hàng bán phá giá liên vùng và quy định chế tài cắt thưởng/ngừng cung cấp hàng."
      ]
    },
    {
      "stepTitle": "Soạn thảo Hợp đồng đại lý và Quy trình đồng hành",
      "actions": [
        "Chuẩn hóa mẫu Hợp đồng nguyên tắc đại lý kèm Phụ lục chính sách thương mại, điều khoản thanh toán/công nợ và bảo mật.",
        "Thiết lập lịch đào tạo sản phẩm và rà soát doanh số hàng quý với từng đối tác."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc Waterfall Margin: Tổng chiết khấu các cấp + Thưởng Rebate + Chi phí hỗ trợ phải nằm trong giới hạn bảo toàn Biên lợi nhuận gộp tối thiểu của hãng.",
    "Quy tắc Chống xung đột trực tiếp: Đội Sales của hãng KHÔNG được chào giá thấp hơn giá đại lý đã đăng ký Deal Registration hợp lệ.",
    "Thưởng Rebate gắn với công nợ: Chỉ chi trả khoản thưởng quý/năm khi đại lý đã thanh toán 100% công nợ đến hạn và không vi phạm chính sách giá."
  ],
  "pitfalls": [
    "Để gian hàng của công ty trên sàn TMĐT chạy flash sale rẻ hơn cả giá nhập của đại lý, khiến toàn bộ hệ thống đại lý đồng loạt bỏ hàng.",
    "Chỉ tính thưởng theo lượng hàng nhập vào kho đại lý (Sell-in) mà không hỗ trợ đẩy hàng ra người tiêu dùng (Sell-out), gây tồn kho ảo và gãy hệ thống.",
    "Không có cơ chế Deal Registration khiến đại lý và Sales công ty cùng lao vào giảm giá tranh giành một khách hàng."
  ],
  "checklist": [
    "Tài liệu Chính sách đại lý & Nhà phân phối (Chiết khấu, Thưởng Rebate, Điều kiện công nợ, Hỗ trợ MDF).",
    "Quy chế Bảo vệ cơ hội (Deal Registration) và Phân định ranh giới kênh bán trực tiếp vs đại lý.",
    "Chế tài xử lý vi phạm bán lấn vùng và bán phá giá.",
    "Khung nội dung cốt lõi cho Hợp đồng nguyên tắc đại lý thương mại."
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
