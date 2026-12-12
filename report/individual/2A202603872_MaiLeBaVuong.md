# Báo cáo Day26 — Mai Lê Bá Vương — 2A202603872

## 1. Thông tin

- Họ tên: Mai Lê Bá Vương; MSSV: `2A202603872`.
- Repository: https://github.com/bavuong2005/K5-Track2-DAY26-MaiLeBaVuong-2A202603872-LLMOps-AgentOps-Release-Observability
- Môi trường: Windows, PowerShell, Python 3.11.9; ngày thực hiện 12/12/2026.
- Dataset main: `ds-473f1f671c`; peak: `ds-9ffbc09a19`; mỗi eval chọn 20 ticket theo MSSV.
- Email: không cung cấp.
- Trạng thái: hoàn thành code và kịch bản local, cả hai bonus; **chưa hoàn thành bằng chứng Langfuse vì chưa có API key**. Không có trace id thật; các report ghi đúng `traced: false`, `trace_id: null`.

## 2. CP1 — Trace agent ADK

Đã cài TODO 2–7: instrument Google ADK, đăng ký say_hello, named trace `hello-agent-request`, tags `google-adk`, `cookbook`, metadata `example=named-trace`, workflow researcher → writer qua state `research_findings`, tạo trace id và score `user-feedback=1` kiểu NUMERIC với comment `The answer was helpful.`

Đã kiểm tra cấu trúc Workflow với ADK 2.16.1: edges START → researcher → writer hợp lệ. Chạy script thật dừng ở kiểm tra môi trường do thiếu LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, GOOGLE_API_KEY; chưa gọi Gemini, chưa có bốn trace/ảnh CP1. Không coi kiểm tra cấu trúc này là bằng chứng chạy agent.

`run_async()` chạy trong context async hiện tại, giữ context OpenTelemetry từ `propagate_attributes` tới span agent con. Runner đồng bộ có thể chuyển thực thi qua thread và làm mất attributes; do đó Example 2 dùng async iteration bên trong context. Chưa có trace của mình để kiểm chứng nhận định trên giao diện.

## 3. CP2 — Release unit và baseline

V1: `sha256:417e8368e80dc27a`. Digest lấy model, params, prompt, tools có mặt, serialize JSON với sort_keys đệ quy và separators cố định, UTF-8, lấy 16 hex đầu SHA256. Name, description, commit_message không điều khiển hành vi nên bỏ qua. Version giữ nội dung bất biến; nhãn production có thể chuyển để promote/rollback.

Baseline thật: [cp2-baseline.json](../../submission/reports/cp2-baseline.json), score 0.683333; category 0.90, priority 0.45, escalate 0.70; JSON valid 1.0; tool error 0; p95 1084.5 ms; cost/item $0.000064. Priority yếu nhất vì prompt chỉ liệt kê P1/P2/P3 mà thiếu định nghĩa.

Hai ticket minh họa trong report: T003 và T005 đều trả priority P3 và `correct.priority=false`. Đây là bằng chứng item trong report, **không phải trace**; trace id đều null. Ảnh filter Langfuse chưa có.

Sửa pinned field sau đăng ký sẽ làm digest file khác digest registry và CLI từ chối chạy production, tránh version cũ âm thầm đổi nội dung. Cần tạo bundle mới; thí nghiệm trên production v2 được lưu tại submission/evidence/cp2-immutability.txt; file được khôi phục byte nguyên trạng sau kiểm tra.

## 4. CP3 — Eval gate

Eval v1 với `--limit 10 --out submission/reports/cp3-limit10.json`, gate so với cp2-baseline: INCONCLUSIVE do n=10 < 15. [Log](../../submission/evidence/cp3-gate-inconclusive.txt).

Bundle [scratch/v1-temp.yaml](../../scratch/v1-temp.yaml) tăng temperature 0.2 → 0.9. Score giảm 0.683333 → 0.583333; score_drop=0.10 > 0.02 nên FAIL; bốn check khác đạt. [Log](../../submission/evidence/cp3-gate-scratch.txt), [report](../../submission/reports/cp3-scratch.json).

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

Nguồn: [baseline](../../submission/reports/cp2-baseline.json), [v2](../../submission/reports/cp4-v2.json). Latency ratio 1.042416 <= 1.3; cost ratio 1.25 <= 2.0. Prompt dài hơn tốn input token hơn, đổi lại score tăng 21.67 điểm phần trăm.

`rel-a51f9d7d81`: PAUSED với judge-timeout=1, cả baseline và candidate coverage=0, score=null; production vẫn v1. `rel-d350bef85f`: PROMOTED khi eval đủ, production v2. Evidence baseline/candidate/gate nằm trong [audit](../../release/audit_log.jsonl).

Workflow dispatch trên nhánh v2 đã SUCCESS, nhánh hotfix đã FAILURE; PR không tự gắn check pull_request, nên chưa có ảnh PR check như yêu cầu. PR/CI xem [github-ci.txt](../../submission/evidence/github-ci.txt). So sánh item cùng ticket có thể đọc trong hai report; chưa có ảnh hay cặp trace id Langfuse thật.

## 6. CP5 — Báo cáo sự cố hotfix

Hotfix được sinh nguyên trạng bằng CLI `make-fault` theo MSSV sau khi promote v2; không sửa tay. Digest `sha256:4d2525d2e7c9660a`. [Diff](../../submission/evidence/cp5-diff.txt) chỉ đổi model logix-mini → logix-pro, commit message “Nâng model để tăng chất lượng phân loại”.

Timeline có timestamp UTC chính xác trong [audit_log.jsonl](../../release/audit_log.jsonl); giờ Việt Nam = UTC+7:

1. `rel-4e2d7d1f2e`: gate FAIL, BLOCKED, production giữ v2.
2. `rel-3beb3dfe38`: emergency override, OVERRIDE-PROMOTED sang v3.
3. Eval production lưu [cp5-production-regression.json](../../submission/reports/cp5-production-regression.json): xác nhận regression chi phí/độ trễ.
4. `rel-8f8a586d5f`: ROLLBACK về version 2.

Nguyên nhân: model lớn hơn tăng base latency, ms/token và giá token. Score tăng 0.90 → 0.966667 nhưng p95 tăng 1130.5 → 1971.5 ms (ratio 1.743919 > 1.3); cost/item tăng $0.000080 → $0.001330 (ratio 16.625 > 2). Nguồn: [gate](../../submission/reports/rel-4e2d7d1f2e-gate.json) và candidate report cùng release. Chưa có ≥2 trace id; report items chứa latency/cost từng ticket để điều tra local, không thay thế bằng chứng Langfuse.

Nếu chỉ có absolute checks hiện tại thì **không bắt được**: JSON valid=1 >=0.95, tool_error=0 <=0.05. Score không tụt; regression nằm ở relative latency và cost.

Override: tên `emergency-promotion-v1`, reason `Sales yeu cau phat hanh khan cap hotfix v3`, ticket `INC-2601`. Trong thực tế cần quyền phê duyệt riêng, thời hạn override, canary và giám sát SLO. Override không sửa kết quả gate FAIL; audit lưu đầy đủ lý do/ticket và production sau hành động.

Rollback: `python src/run.py rollback --to-version 2 --reason "Phat hien regression sau override hotfix v3" --ticket INC-2601`. Dời alias sang bundle đã tồn tại, không build/deploy/eval lại, nên nhanh hơn rollback code. Không đo wall time riêng nên không công bố thời lượng giả.

Phòng ngừa: giữ relative cost/latency gate, review model/schema/decoding, bảo vệ nhánh theo CI, theo dõi budget theo release version; emergency override cần cảnh báo tự động và người chịu trách nhiệm rollback. PR đỏ xem evidence github-ci.txt; không merge hotfix PR.

## 7. Bonus

B1: hai test riêng kiểm ramp 5→25→50→100→0 không đổi cohort 1000 session, và abort trả danh sách drain đã sort, giữ canary session đang mở, session mới stable, session kết thúc được giải phóng. Hash ổn định vẫn chưa đủ: cùng bucket nhưng ngưỡng tăng có thể chuyển session stable sang canary; phải cache assignment. Abort không đổi bundle giữa hội thoại; drain khi ticket đóng.

B2: [drift log](../../submission/evidence/b2-drift.txt), PSI=0.6219 >0.2, drift đáng kể. Giao trễ tăng 35%→57.5%, hàng hỏng giảm 30%→5% (PSI dùng toàn bộ dữ liệu peak theo CLI). [Eval peak](../../submission/reports/b2-peak.json) dùng 20 ticket được chọn theo MSSV: score 0.883333 so 0.90 main; category/priority/escalate 0.85/0.85/0.95; JSON valid 0.95; p95 1118.4 ms; cost/item $0.000081. Bundle không đổi mà phân phối đầu vào khác vẫn đổi metric. PSI không chứng minh model lỗi: cảnh báo <0.1 ổn định, 0.1–0.2 theo dõi, >0.2 điều tra với eval theo slice và kiểm tra coverage, không tự động promote model mới.

## 8. Khó khăn và xử lý

Python không nằm trong PATH: tìm Python 3.11.9 Windows Store, tạo .venv và cài requirements. Pytest tmp mặc định bị Access denied: dùng `--basetemp=.pytest_cache/tmp`. Kết nối GitHub trong sandbox bị chặn, kiểm tra ngoài sandbox xác nhận tài khoản hợp lệ. Thiếu API key: người dùng xác nhận hiện chưa có; giữ .env placeholder, không bịa trace/ảnh hoặc đánh dấu hoàn tất CP1.

## 9. Tự đánh giá

Không tự nhận 100/100: C1 thiếu trace thực thi; C2/C4/C5 thiếu ảnh và trace Langfuse; C6 chưa có link LMS và ảnh đầy đủ. Code public test 11/11, kịch bản CLI đầy đủ, B1/B2 đã triển khai và chạy; test ẩn và điểm cuối do coach xác nhận. Bài học chính: chất lượng cao hơn vẫn có thể không đủ điều kiện phát hành khi latency/cost vượt budget, và override cần audit cùng đường rollback rõ ràng.

## 10. Tài liệu tham khảo

README, RULES, CHECKPOINTS, RUBRIC, SUBMISSION, HUONG_DAN_THUC_HIEN_DAY26, docstring và tests của repo; source Workflow trong google-adk 2.16.1 đã cài. Dùng OpenAI Codex để đọc yêu cầu, hỗ trợ cài TODO, chạy kiểm tra/kịch bản và tổng hợp báo cáo từ artifact thật. Người học cần tự đọc và giải thích code trước khi nộp.
