# Kiểm tra ảnh và việc còn lại

Đã mở và kiểm tra trực tiếp toàn bộ ảnh người học cung cấp:

| File | Nội dung đã xác nhận |
|---|---|
| `cp2-langfuse-filter-v1.png` | Danh sách Tracing có điều kiện `version:v1-417e8368` và kết quả |
| `cp4-trace-v1-vs-v2.png` | Cùng T003, v2/P1 bên trái và v1/P3 bên phải |
| `cp4-pr-green.png` | Actions nhánh v2 thành công |
| `cp5-pr-red.png` | Actions nhánh hotfix thất bại, exit 1 đúng với gate FAIL |
| `cp5-trace-hotfix-1.png` | Metadata model logix-pro, version v3-4d2525d2, digest, latency mô phỏng 1926.6 |
| `cp5-trace-hotfix-2.png` | Metadata tương ứng, latency mô phỏng 1971.5 |

Hai ảnh CP5 đã được người học lưu đè dưới tên gốc. Không cần file có hậu tố `-metadata`. Cost chính xác và trace id đối chiếu qua report `cp5-regression-traced.json` và `langfuse-live.md`.

CP1 dùng bốn link trace public trong `langfuse-live.md` theo lựa chọn được phép của hướng dẫn.

Điểm chưa xác minh đủ: GitHub hiện chỉ có workflow dispatch trên nhánh PR, chưa tự gắn check từ sự kiện `pull_request`. Ảnh Actions chứng minh kết quả gate của nhánh; không coi đó là bằng chứng required PR checks.

Người học cần tự nộp link repository cá nhân lên LMS Day26 và xác nhận đã nộp. Không tạo PR vào repo VinUni-AI20k.
