# Ảnh Langfuse còn thiếu để khớp checklist Day26

Đã có hai ảnh Actions: `cp4-pr-green.png`, `cp5-pr-red.png`. Bốn ví dụ CP1 đã có link trace public thay cho ảnh, theo lựa chọn cho phép trong hướng dẫn. Các ảnh dưới đây chưa được chụp; không đổi tên ảnh khác để thay thế nội dung.

Mở trang trace, chọn span `triage`. Nếu giao diện yêu cầu đăng nhập thì dùng tài khoản Langfuse của project. Chỉ chụp trace, không chụp trang API Keys. Dùng Win + Shift + S, lưu PNG vào chính thư mục `submission/evidence`.

1. **`cp2-langfuse-filter-v1.png`**: mở [trace v1 T003](https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/8753f340b609f2358bf6501393cee368), quay về danh sách traces/observations của project, thêm bộ lọc version `v1-417e8368`. Chụp thấy bộ lọc và danh sách kết quả. Nếu không tìm thấy bộ lọc thì báo lại trạng thái giao diện, không chụp trang khác thay thế.
2. **`cp4-trace-v1-vs-v2.png`**: mở [v1 T003](https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/8753f340b609f2358bf6501393cee368) và [v2 T003](https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/e114ea5275655906dd146133c77d4a83) trong hai cửa sổ cạnh nhau. Chọn span triage, mở output/metadata. Chụp thấy ticket T003, version, priority P3 ở v1 so với P1 ở v2; có thể chụp hai ảnh riêng rồi báo tên file nếu màn hình quá nhỏ.
3. **`cp5-trace-hotfix-1.png`**: mở [hotfix T003](https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/5c2115336772bb63a15a5193f95df781). Chọn triage, mở model/cost và metadata. Cần thấy model `logix-pro`, version `v3-4d2525d2`; cost $0.0013625, metadata `latency_ms_simulated=1926.6`.
4. **`cp5-trace-hotfix-2.png`**: mở [hotfix T005](https://jp.cloud.langfuse.com/project/cmxk53pgh00fiad0jvwebqtmy/traces/97a83e5205eaa05a319091d2bb75bbab). Tương tự: model `logix-pro`, version `v3-4d2525d2`, cost $0.001335, metadata `latency_ms_simulated=1971.5`.

Nếu cost/metadata nằm ở hai tab khác nhau, lưu thêm ảnh có hậu tố `-metadata` hoặc `-cost`; không cần ghép thành ảnh giả. Latency hiển thị trên cây span là thời gian thực export/chạy instrumentation, khác latency mô phỏng của mock LLM; bằng chứng regression dùng metadata mô phỏng và metric trong report.

Cuối cùng tự nộp link repository cá nhân trên LMS Day26 và xác nhận đã nộp. Không có thao tác PR nào cần thực hiện trên repo VinUni-AI20k.
