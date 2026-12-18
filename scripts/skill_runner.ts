import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
