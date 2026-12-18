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
