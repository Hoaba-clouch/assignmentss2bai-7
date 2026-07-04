# [Bài tập] Hệ thống kiến thức Mindmap

## 1. Giới thiệu
Bài tập này yêu cầu sinh viên tự hệ thống lại kiến thức của một buổi học một cách chi tiết bằng hệ thống mindmap. Mục tiêu là để hiểu được tổng quan đến chi tiết của buổi học.

## 2. Giải pháp trong Repository này
Trong ngữ cảnh của bài tập, việc tạo một mindmap trực quan (ví dụ: bằng Xmind) là phương pháp chính. Tuy nhiên, vì không thể trực tiếp tạo các tệp định dạng mindmap đồ họa trong mã nguồn, repository này cung cấp một ví dụ về cách *biểu diễn cấu trúc phân cấp* của một mindmap sử dụng ngôn ngữ Python.

Tệp `main.py` minh họa cách xây dựng một cây dữ liệu (tree structure) để mô tả các chủ đề và chủ đề con, giống như cách một mindmap tổ chức kiến thức. Đây là cơ sở dữ liệu logic mà từ đó một mindmap trực quan có thể được xây dựng.

## 3. Chức năng
- Cung cấp một class `MindmapNode` để tạo các nút (node) trong mindmap, mỗi nút có một chủ đề và có thể có các nút con.
- Cho phép thêm các chủ đề con vào một chủ đề chính.
- Hiển thị cấu trúc phân cấp của mindmap dưới dạng văn bản có thụt lề, giúp dễ dàng hình dung mối quan hệ giữa các chủ đề.

## 4. Hướng dẫn chạy chương trình
Để chạy chương trình Python này và xem cấu trúc mindmap mẫu:

1.  **Môi trường:** Đảm bảo bạn đã cài đặt Python (phiên bản 3.x) trên hệ thống của mình.
2.  **Thực thi:** Mở terminal hoặc command prompt, điều hướng đến thư mục chứa tệp `main.py` và chạy lệnh sau:
    ```bash
    python main.py
    ```

### Kết quả dự kiến:
Chương trình sẽ in ra cấu trúc mindmap mẫu dưới dạng văn bản phân cấp trên console, thể hiện các chủ đề và chủ đề con theo thứ tự đã định nghĩa.