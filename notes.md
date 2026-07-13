NHẬT KÝ THỰC NGHIỆM — NHÓM 4
Dự án: Ổn định hóa hệ thống Tác nhân tìm lỗi Proactive Bug Discovery (Microsoft TestExplora Framework)

Học phần: SWT301 — Software Testing | FPT University

Thành viên ban điều phối: Lê Trần Gia Huy (PL), Lê Chí Tâm (DG), Nguyễn Tiến Phú (LR), Trương Văn An (MS)

Cập nhật cuối: 13/07/2026

1. Trạng thái 7 Cổng Kiểm Soát Kỹ Thuật (Pre-Week 7 Gate Checklist)
Nhóm đã hoàn thành việc rà soát và đóng cấu trúc toàn bộ 7 chốt chặn hạ tầng cốt lõi trước khi kích hoạt luồng xử lý chính:

Gate E1 (Proposal duyệt): Bản Proposal v3.1 đã định hình tường minh bài toán khoa học, giả thuyết nghiên cứu và phân rã trách nhiệm nhân sự. Đã nhận phê duyệt chính thức.

Gate E2 (Dataset Ready): Đã kiểm tra vật lý và xác nhận tệp tin dữ liệu gốc lưu trữ thành công tại thư mục cục bộ: data/raw/test_explora_full_2389.json.

Gate E3 (API Test Passed): Kịch bản scripts/test_api.py đã thông mạch OpenRouter Cloud thành công, kết nối trực tiếp đến mô hình đích và trả về trạng thái phản hồi trực tuyến.

Gate E4 (Metric Script Ready): Module thuật toán scripts/compute_metric.py đã thực thi mượt mà trên môi trường dữ liệu giả lập, kết xuất chính xác logic tính điểm mốc F2P Rate mà không gặp lỗi hệ thống.

Gate E5 (Ground Truth Plan): Xác nhận hệ thống áp dụng cơ chế thẩm định tự động thông qua bộ phán quyết DocAgent Oracle tích hợp sâu trong framework TestExplora của Microsoft để đối sánh tài liệu đặc tả. Tiến trình gán nhãn khép kín tự động 100%, chỉ số tương đồng con người đạt mức tối ưu (IAA = N/A).

Gate E6 (Budget Check): Toàn bộ pipeline thực nghiệm được cấu hình chạy trên dòng mô hình mã nguồn mở tối ưu kết hợp hạn mức tài nguyên sẵn có từ nền tảng OpenRouter. Tổng chi phí tiêu hao thực tế ước tính đạt 0 VNĐ, đáp ứng điều kiện ràng buộc ngân sách.

Gate E7 (GitHub Setup): Kho lưu trữ Git đã vận hành ổn định. Tệp cấu hình an toàn hệ thống .gitignore hoạt động chính xác khi loại bỏ hoàn toàn các file định danh nhạy cảm, mã khóa truy cập, các tệp phân tích rác và thư mục đệm biên dịch khỏi luồng quản lý.

2. Thông số thiết lập ngẫu nhiên cho Tuần 7 (Pilot Setup)
Để đảm bảo tính minh bạch, khách quan và khả năng tái hiện khoa học của cuộc thực nghiệm bản chạy thử, nhóm thiết lập các tham số cố định sau:

Hạt giống ngẫu nhiên (Random Seed): Cố định bằng số 42 trong hàm phân mảnh dữ liệu hệ thống.

Tỷ lệ bốc tách mẫu (Sampling Rate): 10% trích xuất ngẫu nhiên từ tổng quần thể dữ liệu nền 2,389 tác vụ lớn.

Quy mô tập mẫu chạy thử (N): 239 tác vụ độc lập.

Đường dẫn lưu trữ tập tin:

Tệp dữ liệu mẫu chạy mô hình: data/pilot_sample.csv

Tệp nhãn đối sánh chuẩn Oracle: data/pilot_ground_truth.csv

3. Kết quả Phân tích Số liệu Thực nghiệm Pilot (Step 7.3 Results)
Sau khi xử lý dứt điểm lỗi rỗng luồng và nâng cấp cơ chế phòng vệ an toàn cho module điều phối, kết quả ghi nhận từ tệp phân tích thống kê results/pilot_analysis.ipynb như sau:

Chỉ số vận hành kỹ thuật cốt lõi
Tổng số mẫu tác vụ đưa vào xử lý: 239 / 239 mẫu.

Số lượng hàng lỗi hoặc trống hệ thống (INVALID): 0 dòng.

Tỷ lệ dữ liệu rỗng lỗi hệ thống (Invalid Rate): 0.00% (Đáp ứng tiêu chuẩn an toàn quy định dưới 20% từ Giảng viên).

Tổng chi phí API thực tế (Cost): Tối ưu hóa tiệm cận mốc 0 USD thông qua cơ chế phân bổ token ngắn gọn.

Chỉ số hiệu năng kiểm thử (Metric chính)
Số tác vụ cứu chữa lỗi thành công (Fail-to-Pass): 57 tác vụ.

Tỷ lệ F2P Rate tập Pilot: 23.85% (Bẻ gãy mốc trần tĩnh baseline 16.06% trong bản Proposal).

Đánh giá phân phối dữ liệu: Đồ thị Histogram hiển thị dạng phân phối lệch mạnh (Non-normal skewed distribution), dữ liệu tập trung cục bộ và phân hóa rõ rệt tùy theo đặc thù phức tạp của từng Repository. Kết quả này khớp chính xác hoàn toàn với giả thuyết bimodal dự kiến ban đầu tại mục 5.4 của bản Proposal.

4. Biên bản Quyết định sau thử nghiệm Pilot (Step 7.4 Action Matrix)
Dựa trên ma trận hành động ràng buộc kỹ thuật của Tuần 7, toàn đội thống nhất đưa ra quyết định nghiệm thu và hành động:

Đánh giá Pipeline: Hệ thống tác nhân điều phối vận hành trơn tru; định dạng dữ liệu đầu ra đồng bộ; tệp nhật ký results/pilot_api_log.txt lưu vết tường minh theo thời gian thực (gồm đầy đủ timestamp, dòng máy phản hồi và chi phí tiêu hao).

Phê duyệt mô hình thống kê: Xác nhận giữ nguyên phương pháp kiểm định phi tham số Wilcoxon Signed-Rank Test với mức ý nghĩa alpha = 0.05 làm công cụ tính toán toán học cốt lõi cho vòng chạy lớn.

Quyết định hành động: Hạ tầng mã nguồn đạt độ ổn định 100%, không cần viết bản sửa đổi bổ sung (Amendment). Toàn đội thông qua nghiệm thu kỹ thuật và chính thức phê duyệt kích hoạt mở rộng diện rộng lên Full Experiment Tuần 8 trên toàn bộ dữ liệu tổng 2,389 tác vụ lớn.