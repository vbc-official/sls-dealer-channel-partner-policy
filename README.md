# Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-dealer-channel-partner-policy` | **Giấy phép:** MIT

Xây dựng cấu trúc Chính sách kênh phân phối (Đại lý cấp 1, cấp 2, CTV, Nhà phân phối vùng) gồm bậc chiết khấu, thưởng doanh số (Rebate), bảo vệ vùng bán hàng và cơ chế giải quyết xung đột giá giữa kênh bán trực tiếp và đại lý.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp muốn mở rộng độ phủ thị trường nhanh chóng thông qua mạng lưới đại lý, nhà phân phối hoặc cộng tác viên.
- Xảy ra tình trạng bán phá giá trên sàn thương mại điện tử, đại lý khu vực này lấn sân sang khu vực khác hoặc tranh khách với đội Sales trực tiếp của hãng.
- Cần thiết kế lại chính sách chiết khấu và thưởng đạt chỉ tiêu (Sell-in / Sell-out) để kích thích đại lý đẩy hàng mạnh hơn.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-dealer-channel-partner-policy` để thực hiện: Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết kế Chính sách đại lý, nhà phân phối và quản trị xung đột kênh."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại 36/2005/QH11 (Mục 5: Đại lý thương mại - quyền, nghĩa vụ các bên và thù lao đại lý).
- Luật Cạnh tranh 23/2018/QH14 (lưu ý quy định về thỏa thuận hạn chế cạnh tranh, áp đặt giá bán lại tối thiểu RPM cần tuân thủ đúng khung pháp luật hiện hành).
- Mô hình quản trị kênh phân phối đa tầng (Channel Tiering, Deal Registration, Price Parity & MAP - Giá niêm yết khuyến nghị).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Cấu trúc giá bán lẻ đề xuất (RRP) & Giá vốn** | Giá bán lẻ thị trường mong muốn và tổng biên độ chiết khấu tối đa có thể chia cho toàn hệ thống kênh. |
| **Phân cấp đối tác dự kiến** | Nhà phân phối độc quyền vùng (NPP), Đại lý cấp 1, Đại lý cấp 2, CTV/Affiliate. |
| **Kênh bán hàng hiện hữu** | Tỷ trọng bán trực tiếp của công ty (Website, Sàn TMĐT, B2B Sales) so với kênh đại lý. |
| **Rủi ro thị trường hiện tại** | Tình trạng phá giá, hàng giả, hoặc tranh chấp khách hàng giữa các kênh. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Cấu trúc giá bán lẻ đề xuất (RRP) & Giá vốn": "<Giá bán lẻ thị trường mong muốn và tổng biên độ >",
  "Phân cấp đối tác dự kiến": "<Nhà phân phối độc quyền vùng (NPP), Đại lý cấp 1>",
  "Kênh bán hàng hiện hữu": "<Tỷ trọng bán trực tiếp của công ty (Website, Sàn>",
  "Rủi ro thị trường hiện tại": "<Tình trạng phá giá, hàng giả, hoặc tranh chấp kh>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết kế Cấu trúc phân cấp đối tác và Bậc chiết khấu
  - Quy định điều kiện đầu vào cho từng cấp (doanh số cam kết tối thiểu theo quý, năng lực kho bãi/nhân sự, mức nhập đơn đầu).
  - Thiết lập bậc thang chiết khấu hợp lý đảm bảo khoảng cách biên lợi nhuận rõ ràng giữa NPP, Đại lý cấp 1 và Đại lý cấp 2.

### Bước 2: Xây dựng cơ chế Thưởng doanh số (Rebate) và Hỗ trợ Marketing
  - Tách phần quyền lợi thành Chiết khấu cứng trên đơn hàng + Thưởng đạt/vượt KPI quý/năm (Rebate) dựa trên Sell-out hoặc Sell-in thanh toán đúng hạn.
  - Thiết lập quỹ hỗ trợ Marketing đồng thương hiệu (MDF - Market Development Fund) cho các đại lý tuân thủ tốt chính sách.

### Bước 3: Thiết lập cơ chế Bảo vệ cơ hội (Deal Registration) và Phân vùng
  - Với B2B: Xây dựng cổng đăng ký cơ hội (Deal Registration); đại lý nào khai báo Lead trước và được duyệt sẽ được bảo vệ giá ưu đãi trong 60-90 ngày.
  - Với phân phối hàng hóa: Phân định rõ ranh giới địa lý hoặc kênh bán (ví dụ: Kênh siêu thị MT vs Kênh truyền thống GT vs Sàn TMĐT).

### Bước 4: Kiểm soát xung đột kênh và chống bán phá giá
  - Công bố Giá bán lẻ khuyến nghị (MSRP/MAP) và chính sách quản lý gian hàng chính hãng (Official Store) không bán thấp hơn giá đại lý.
  - Áp dụng mã truy xuất (Serial/QR code) trên lô hàng xuất cho từng NPP để phát hiện nguồn hàng bán phá giá liên vùng và quy định chế tài cắt thưởng/ngừng cung cấp hàng.

### Bước 5: Soạn thảo Hợp đồng đại lý và Quy trình đồng hành
  - Chuẩn hóa mẫu Hợp đồng nguyên tắc đại lý kèm Phụ lục chính sách thương mại, điều khoản thanh toán/công nợ và bảo mật.
  - Thiết lập lịch đào tạo sản phẩm và rà soát doanh số hàng quý với từng đối tác.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc Waterfall Margin: Tổng chiết khấu các cấp + Thưởng Rebate + Chi phí hỗ trợ phải nằm trong giới hạn bảo toàn Biên lợi nhuận gộp tối thiểu của hãng.
- Quy tắc Chống xung đột trực tiếp: Đội Sales của hãng KHÔNG được chào giá thấp hơn giá đại lý đã đăng ký Deal Registration hợp lệ.
- Thưởng Rebate gắn với công nợ: Chỉ chi trả khoản thưởng quý/năm khi đại lý đã thanh toán 100% công nợ đến hạn và không vi phạm chính sách giá.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Để gian hàng của công ty trên sàn TMĐT chạy flash sale rẻ hơn cả giá nhập của đại lý, khiến toàn bộ hệ thống đại lý đồng loạt bỏ hàng.
- [!] Chỉ tính thưởng theo lượng hàng nhập vào kho đại lý (Sell-in) mà không hỗ trợ đẩy hàng ra người tiêu dùng (Sell-out), gây tồn kho ảo và gãy hệ thống.
- [!] Không có cơ chế Deal Registration khiến đại lý và Sales công ty cùng lao vào giảm giá tranh giành một khách hàng.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu Chính sách đại lý & Nhà phân phối (Chiết khấu, Thưởng Rebate, Điều kiện công nợ, Hỗ trợ MDF).
- [ ] Quy chế Bảo vệ cơ hội (Deal Registration) và Phân định ranh giới kênh bán trực tiếp vs đại lý.
- [ ] Chế tài xử lý vi phạm bán lấn vùng và bán phá giá.
- [ ] Khung nội dung cốt lõi cho Hợp đồng nguyên tắc đại lý thương mại.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-dealer-channel-partner-policy.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-dealer-channel-partner-policy` (Windows) hoặc `~/.gemini/config/plugins/sls-dealer-channel-partner-policy` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-dealer-channel-partner-policy/` vào `.agents/skills/sls-dealer-channel-partner-policy` hoặc `.claude/skills/sls-dealer-channel-partner-policy`.

### Cấu trúc tệp trong Repository
```text
sls-dealer-channel-partner-policy/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-dealer-channel-partner-policy/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
