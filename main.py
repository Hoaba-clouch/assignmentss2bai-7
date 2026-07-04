class MindmapNode:
    """
    Đại diện cho một nút trong cấu trúc Mindmap.
    Mỗi nút có một chủ đề và một danh sách các nút con.
    """
    def __init__(self, topic):
        self.topic = topic
        self.children = []

    def add_child(self, child_node):
        """
        Thêm một nút con vào nút hiện tại.
        :param child_node: Đối tượng MindmapNode sẽ được thêm làm con.
        """
        if isinstance(child_node, MindmapNode):
            self.children.append(child_node)
        else:
            raise TypeError("Child must be an instance of MindmapNode")

    def display(self, indent=0):
        """
        Hiển thị cấu trúc mindmap từ nút hiện tại trở xuống.
        :param indent: Mức thụt lề hiện tại để biểu thị cấp độ phân cấp.
        """
        print("  " * indent + "- " + self.topic)
        for child in self.children:
            child.display(indent + 1)


if __name__ == "__main__":
    # 1. Tạo nút gốc cho Mindmap (Tổng quan buổi học)
    root = MindmapNode("Tổng quan buổi học: Giới thiệu Python")

    # 2. Thêm các chủ đề chính
    intro_python = MindmapNode("1. Giới thiệu về Python")
    data_types = MindmapNode("2. Kiểu dữ liệu cơ bản")
    operators = MindmapNode("3. Toán tử trong Python")
    control_flow = MindmapNode("4. Cấu trúc điều khiển")

    root.add_child(intro_python)
    root.add_child(data_types)
    root.add_child(operators)
    root.add_child(control_flow)

    # 3. Thêm các chủ đề con cho 'Giới thiệu về Python'
    intro_python.add_child(MindmapNode("Lịch sử và đặc điểm"))
    intro_python.add_child(MindmapNode("Cài đặt Python và môi trường phát triển (IDE)"))
    intro_python.add_child(MindmapNode("Chương trình 'Hello World' đầu tiên"))

    # 4. Thêm các chủ đề con cho 'Kiểu dữ liệu cơ bản'
    data_types.add_child(MindmapNode("Số (Integers, Floats)"))
    data_types.add_child(MindmapNode("Chuỗi (Strings)"))
    data_types.add_child(MindmapNode("Boolean"))
    data_types.add_child(MindmapNode("List"))
    data_types.add_child(MindmapNode("Tuple"))
    data_types.add_child(MindmapNode("Set"))
    data_types.add_child(MindmapNode("Dictionary"))

    # 5. Thêm các chủ đề con cho 'Toán tử trong Python'
    operators.add_child(MindmapNode("Toán tử số học"))
    operators.add_child(MindmapNode("Toán tử so sánh"))
    operators.add_child(MindmapNode("Toán tử logic"))
    operators.add_child(MindmapNode("Toán tử gán"))

    # 6. Thêm các chủ đề con cho 'Cấu trúc điều khiển'
    control_flow.add_child(MindmapNode("Câu lệnh điều kiện (if, elif, else)"))
    control_flow.add_child(MindmapNode("Vòng lặp (for, while)"))
    control_flow.add_child(MindmapNode("Câu lệnh rẽ nhánh (break, continue, pass)"))

    # 7. Hiển thị toàn bộ cấu trúc Mindmap
    print("\n--- Cấu trúc Mindmap cho buổi học ---")
    root.display()
    print("------------------------------------\n")

    print("Lưu ý: Đây là biểu diễn cấu trúc dữ liệu của một Mindmap. Để tạo Mindmap trực quan, bạn có thể sử dụng các công cụ như Xmind dựa trên cấu trúc logic này.")
