# Báo cáo Day26 — Mai Lê Bá Vương — 2A202603872

## 1. Thông tin

- Họ tên: Mai Lê Bá Vương; MSSV: `2A202603872`.
- Repository: https://github.com/bavuong2005/K5-Track2-DAY26-MaiLeBaVuong-2A202603872-LLMOps-AgentOps-Release-Observability
- Môi trường: Windows, PowerShell, Python 3.11.9; ngày thực hiện 12/12/2026.
- Dataset main: `ds-473f1f671c`; peak: `ds-9ffbc09a19`; mỗi eval chọn 20 ticket theo MSSV.
- Email: không cung cấp.
- Trạng thái: hoàn thành code, cả hai bonus, các lần chạy thật có Langfuse trace và ảnh Actions xanh/đỏ. Các report có hậu tố `-traced.json` và các release cuối là bằng chứng nộp chính; report offline ban đầu giữ nguyên để bảo toàn lịch sử. Xác nhận nộp LMS đang chờ bổ sung.

## 2. CP1 — Trace agent ADK

Đã cài TODO 2–7: instrument Google ADK, đăng ký say_hello, named trace `hello-agent-request`, tags `google-adk`, `cookbook`, metadata `example=named-trace`, workflow researcher → writer qua state `research_findings`, tạo trace id và score `user-feedback=1` kiểu NUMERIC với comment `The answer was helpful.`

Đã chạy đủ bốn ví dụ với ADK 2.16.1 và Gemini thật; log [cp1-retry-execution.txt](../../submission/evidence/cp1-retry-execution.txt) kết thúc bằng `Scored trace_id: 8ffc07af31ef350e3909585c1c1deb32`. Bằng chứng API và link public ở [langfuse-live.md](../../submission/evidence/langfuse-live.md):

| Ví dụ | Trace id | Bằng chứng đã kiểm qua API |
|---|---|---|
| Tool | `d6f5b277beef07635eaeef88cc9bcbc3` | `say_hello`, hai generation |
| Named trace | `1612fc9394e58ec9075d60ed38952193` | tên `hello-agent-request`, tags `google-adk`, `cookbook`, metadata `example=named-trace` |
| Pipeline | `074964c59432586064d8d7d0c425f71b` | `agent_run [researcher]`, `agent_run [writer]`; generation usage 401 và 718 token |
| Score | `8ffc07af31ef350e3909585c1c1deb32` | `adk-request`; `user-feedback=1`, NUMERIC, đúng comment |

`run_async()` chạy trong context async hiện tại, giữ context OpenTelemetry từ `propagate_attributes` tới span agent con. Runner đồng bộ có thể chuyển thực thi qua thread và làm mất attributes; do đó Example 2 dùng async iteration bên trong context. API của trace named ở trên xác nhận metadata/tags được truyền vào cả tool và LLM spans.

## 3. CP2 — Release unit và baseline

V1: `sha256:417e8368e80dc27a`. Digest lấy model, params, prompt, tools có mặt, serialize JSON với sort_keys đệ quy và separators cố định, UTF-8, lấy 16 hex đầu SHA256. Name, description, commit_message không điều khiển hành vi nên bỏ qua. Version giữ nội dung bất biến; nhãn production có thể chuyển để promote/rollback.

Baseline thật: [cp2-baseline-traced.json](../../submission/reports/cp2-baseline-traced.json), score 0.683333; category 0.90, priority 0.45, escalate 0.70; JSON valid 1.0; tool error 0; p95 1084.5 ms; cost/item $0.000064. Priority yếu nhất vì prompt chỉ liệt kê P1/P2/P3 mà thiếu định nghĩa.

Hai ticket minh họa: T003 (`8753f340b609f2358bf6501393cee368`) và T005 (`b7c3710ef322d625e3841f363de0be21`) đều trả priority P3 và `correct.priority=false`. Trace có version `v1-417e8368`, tool lookup_order và generation triage; các link public ở langfuse-live.md. [Ảnh lọc version v1](../../submission/evidence/cp2-langfuse-filter-v1.png) thấy điều kiện `version:v1-417e8368` và danh sách kết quả. Tổng khoảng 70 observation trên giao diện gồm nhiều lần chạy v1; mỗi report baseline nộp chính vẫn chỉ có 20 ticket.

Sửa pinned field sau đăng ký sẽ làm digest file khác digest registry và CLI từ chối chạy production, tránh version cũ âm thầm đổi nội dung. Cần tạo bundle mới; thí nghiệm trên production v2 được lưu tại submission/evidence/cp2-immutability.txt; file được khôi phục byte nguyên trạng sau kiểm tra.

## 4. CP3 — Eval gate

Eval v1 với `--limit 10 --out submission/reports/cp3-limit10-traced.json`, gate so với cp2-baseline-traced: INCONCLUSIVE do n=10 < 15, đã kiểm exit code đúng 2. [Log](../../submission/evidence/cp3-gate-inconclusive-traced.txt).

Bundle [scratch/v1-temp.yaml](../../scratch/v1-temp.yaml) tăng temperature 0.2 → 0.9. Score giảm 0.683333 → 0.583333; score_drop=0.10 > 0.02 nên FAIL; bốn check khác đạt. [Log](../../submission/evidence/cp3-gate-scratch-traced.txt), [report](../../submission/reports/cp3-scratch-traced.json).

INCONCLUSIVE là thiếu bằng chứng: thiếu metric, thiếu mẫu, coverage thấp hoặc mẫu số baseline không dương. FAIL là đủ bằng chứng nhưng chất lượng/hiệu năng không đạt. Cả hai không được promote bình thường. Kiểm tra evidence trước quality để thiếu dữ liệu không bị biến thành PASS hay FAIL giả. So score với baseline bắt regression dù score vẫn vượt một ngưỡng tuyệt đối.

## 5. CP4 — Candidate và phát hành

V2 `sha256:efb416880d599965`, vẫn logix-mini, temperature 0.2, max_tokens 256, giữ schema order_id. Thêm định nghĩa P1/P2/P3, luật escalate và ví dụ ngắn. Prompt nhắm trực tiếp priority yếu nhất, đồng thời làm rõ escalation.

| Metric | V1 | V2 |
|---|---:|---:|
| Score | 0.683333 | 0.900000 |
| Category | 0.90 | 1.00 |
| Priority | 0.45 | 0.90 |
| Escalate | 0.70 | 0.80 |
| JSON valid | 1.00 | 1.00 |
| Tool error | 0 | 0 |
| p95 ms | 1084.5 | 1130.5 |
| Cost/item USD | 0.000064 | 0.000080 |

Nguồn: [baseline](../../submission/reports/cp2-baseline-traced.json), [v2](../../submission/reports/cp4-v2-traced.json). Latency ratio 1.042416 <= 1.3; cost ratio 1.25 <= 2.0. Prompt dài hơn tốn input token hơn, đổi lại score tăng 21.67 điểm phần trăm.

`rel-20e1849610`: PAUSED với judge-timeout=1, cả baseline và candidate coverage=0, score=null; production vẫn v1. `rel-6a6e4007e1`: PROMOTED khi eval đủ, production v2. Cả hai đã có trace; evidence baseline/candidate/gate nằm trong [audit](../../release/audit_log.jsonl). Các lần replay thêm dòng audit, không sửa lịch sử cũ.

Workflow dispatch trên nhánh v2 đã SUCCESS, nhánh hotfix đã FAILURE; PR không tự gắn check pull_request. Ảnh Actions nhánh v2: [cp4-pr-green.png](../../submission/evidence/cp4-pr-green.png); ảnh hotfix: [cp5-pr-red.png](../../submission/evidence/cp5-pr-red.png). Đây là ảnh workflow run trên nhánh PR, không khẳng định required PR checks đã được bật. PR/CI xem [github-ci.txt](../../submission/evidence/github-ci.txt). Trên cùng T003, v1 trace `8753f340b609f2358bf6501393cee368` so với v2 `e114ea5275655906dd146133c77d4a83`: priority được sửa từ P3 sai sang P1 đúng. [Ảnh so sánh](../../submission/evidence/cp4-trace-v1-vs-v2.png) hiển thị v2/P1 bên trái và v1/P3 bên phải, cùng input T003. T005: v1 `b7c3710ef322d625e3841f363de0be21`, v2 `9239086d5e4eeafb5a7ddd8edb5eebe8`. Link ở langfuse-live.md.

## 6. CP5 — Báo cáo sự cố hotfix

Hotfix được sinh nguyên trạng bằng CLI `make-fault` theo MSSV sau khi promote v2; không sửa tay. Digest `sha256:4d2525d2e7c9660a`. [Diff](../../submission/evidence/cp5-diff.txt) chỉ đổi model logix-mini → logix-pro, commit message “Nâng model để tăng chất lượng phân loại”.

Timeline có timestamp UTC chính xác trong [audit_log.jsonl](../../release/audit_log.jsonl); giờ Việt Nam = UTC+7:

1. 15:40:10 GMT+7, `rel-5aea96de65`: gate FAIL, BLOCKED, production giữ v2.
2. 15:40:16 GMT+7, `rel-f61577e8a1`: emergency override, OVERRIDE-PROMOTED sang v3.
3. Eval production lưu [cp5-regression-traced.json](../../submission/reports/cp5-regression-traced.json): xác nhận regression chi phí/độ trễ với trace thật.
4. 15:40:22 GMT+7, `rel-212990b08a`: ROLLBACK về version 2.

Nguyên nhân: model lớn hơn tăng base latency, ms/token và giá token. Score tăng 0.90 → 0.966667 nhưng p95 tăng 1130.5 → 1971.5 ms (ratio 1.743919 > 1.3); cost/item tăng $0.000080 → $0.001330 (ratio 16.625 > 2). Nguồn: [gate](../../submission/reports/rel-5aea96de65-gate.json) và candidate report cùng release. Hai trace T003/T005 của production regression cuối cùng được dẫn đầy đủ ở mục Latest production regression trong [langfuse-live.md](../../submission/evidence/langfuse-live.md), khớp trace_id trong report. Latency là giá trị mô phỏng trong metadata `latency_ms_simulated`; không dùng thời gian export OTel để thay thế metric mô phỏng của bài.

[Ảnh hotfix T003](../../submission/evidence/cp5-trace-hotfix-1.png) và [ảnh hotfix T005](../../submission/evidence/cp5-trace-hotfix-2.png) hiển thị tab Metadata: model `logix-pro`, version `v3-4d2525d2`, digest `sha256:4d2525d2e7c9660a`, student_id đúng và latency mô phỏng lần lượt 1926.6 / 1971.5 ms. Đây là hai ảnh Metadata được lưu đè dưới tên gốc; cost chính xác đối chiếu qua report và link trace ở langfuse-live.md.

Nếu chỉ có absolute checks hiện tại thì **không bắt được**: JSON valid=1 >=0.95, tool_error=0 <=0.05. Score không tụt; regression nằm ở relative latency và cost.

Override: tên `emergency-promotion-v1`, reason `Sales yeu cau phat hanh khan cap hotfix v3`, ticket `INC-2601`. Trong thực tế cần quyền phê duyệt riêng, thời hạn override, canary và giám sát SLO. Override không sửa kết quả gate FAIL; audit lưu đầy đủ lý do/ticket và production sau hành động.

Rollback: `python src/run.py rollback --to-version 2 --reason "Phat hien regression sau override hotfix v3" --ticket INC-2601`. Dời alias sang bundle đã tồn tại, không build/deploy/eval lại, nên nhanh hơn rollback code. Không đo wall time riêng nên không công bố thời lượng giả.

Phòng ngừa: giữ relative cost/latency gate, review model/schema/decoding, bảo vệ nhánh theo CI, theo dõi budget theo release version; emergency override cần cảnh báo tự động và người chịu trách nhiệm rollback. PR đỏ xem evidence github-ci.txt; không merge hotfix PR.

## 7. Bonus

B1: hai test riêng kiểm ramp 5→25→50→100→0 không đổi cohort 1000 session, và abort trả danh sách drain đã sort, giữ canary session đang mở, session mới stable, session kết thúc được giải phóng. Hash ổn định vẫn chưa đủ: cùng bucket nhưng ngưỡng tăng có thể chuyển session stable sang canary; phải cache assignment. Abort không đổi bundle giữa hội thoại; drain khi ticket đóng.

B2: [drift log](../../submission/evidence/b2-drift.txt), PSI=0.6219 >0.2, drift đáng kể. Giao trễ tăng 35%→57.5%, hàng hỏng giảm 30%→5% (PSI dùng toàn bộ dữ liệu peak theo CLI). [Eval peak có trace](../../submission/reports/b2-peak-traced.json) dùng 20 ticket được chọn theo MSSV: score 0.883333 so 0.90 main; category/priority/escalate 0.85/0.85/0.95; JSON valid 0.95; p95 1118.4 ms; cost/item $0.000081. Bundle không đổi mà phân phối đầu vào khác vẫn đổi metric. PSI không chứng minh model lỗi: cảnh báo <0.1 ổn định, 0.1–0.2 theo dõi, >0.2 điều tra với eval theo slice và kiểm tra coverage, không tự động promote model mới.

## 8. Khó khăn và xử lý

Python không nằm trong PATH: tìm Python 3.11.9 Windows Store, tạo .venv và cài requirements. Pytest tmp mặc định bị Access denied: dùng `--basetemp=.pytest_cache/tmp`. Kết nối GitHub trong sandbox bị chặn, kiểm tra ngoài sandbox xác nhận tài khoản hợp lệ. Ban đầu thiếu key nên chạy offline; sau khi người dùng cấu hình, auth_check=True và đã replay toàn bộ bằng chứng có trace. CP1 gặp Gemini 429 (5 request/phút), thêm retry 429/503 có backoff 15–60 giây và hoàn tất đủ bốn ví dụ. API traces cũ trả 410; dùng observations v2 và scores v3 của SDK. Project thuộc vùng JP, link lấy từ SDK để tránh nhầm host EU. Computer Use bị chặn URL validation nên chưa thể xác minh giao diện/chụp ảnh; người dùng đã bổ sung ảnh Actions xanh/đỏ và đã kiểm tra trực tiếp nội dung ảnh.

## 9. Tự đánh giá

Không tự nhận 100/100: C1 đã có đủ bốn trace public và score; C2–C5 có code, số liệu, trace thật và audit. Đã kiểm tra trực tiếp đủ ảnh Langfuse CP2/CP4/CP5 và ảnh Actions xanh/đỏ. C4/C5 workflow dispatch xác minh kết quả nhánh nhưng chưa có PR checks tự gắn. C6 chờ xác nhận nộp LMS. Test tổng cộng 30/30 (gồm public, canary và các ca biên evidence/digest/PSI); B1/B2 đã triển khai, chạy và giải thích, mục tiêu bonus 5+5 (test ẩn/điểm cuối do coach xác nhận). Bài học chính: chất lượng cao hơn vẫn có thể không đủ điều kiện phát hành khi latency/cost vượt budget, và override cần audit cùng đường rollback rõ ràng.

Kiểm chứng cuối: [final-verification.txt](../../submission/evidence/final-verification.txt) xác nhận 33 report tái tạo khớp, digest đúng, hotfix khớp generator, file gốc không đổi, năm audit cuối đủ trạng thái và production v2. [pytest.txt](../../submission/evidence/pytest.txt) ghi 30 test đạt.

## 10. Tài liệu tham khảo

README, RULES, CHECKPOINTS, RUBRIC, SUBMISSION, HUONG_DAN_THUC_HIEN_DAY26, docstring và tests của repo; source Workflow trong google-adk 2.16.1 đã cài. Dùng OpenAI Codex để đọc yêu cầu, hỗ trợ cài TODO, chạy kiểm tra/kịch bản và tổng hợp báo cáo từ artifact thật. Người học cần tự đọc và giải thích code trước khi nộp.
