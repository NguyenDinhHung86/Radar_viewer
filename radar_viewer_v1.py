import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk  # Thêm filedialog để chọn file


def load_radar_database():
    try:
        # Mở hộp thoại cho phép người dùng tự chọn file JSON bằng tay
        file_path = filedialog.askopenfilename(
            title="Chọn file dữ liệu Radar",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
        )

        # Nếu người dùng hủy/tắt hộp thoại chọn file, không làm gì cả
        if not file_path:
            lbl_status.config(text="Trạng thái: Đã hủy chọn file", fg="orange")
            return

        # Đọc file dữ liệu JSON từ đường dẫn được chọn
        with open(file_path, "r", encoding="utf-8") as f:
            radar_list = json.load(f)

        # Xóa dữ liệu cũ trên bảng (nếu có) trước khi nạp dữ liệu mới
        for row in tree.get_children():
            tree.delete(row)

        # Kiểm tra nếu dữ liệu là dạng danh sách
        if isinstance(radar_list, list):
            for item in radar_list:
                # Trích xuất các trường thông tin chính từ file của bạn
                name = item.get("name", "N/A")
                category = item.get("category", "N/A")
                freq = item.get("frequency", "—")
                power = item.get("peak_power", "—")
                r_max = item.get("range", "—")

                # Chèn một dòng vào bảng hiển thị
                tree.insert(
                    "", tk.END, values=(name, category, freq, power, r_max)
                )

            lbl_status.config(
                text=f"Trạng thái: Đã tải thành công {len(radar_list)} đài radar!",
                fg="green",
            )
        else:
            # Trường hợp file chỉ có 1 đối tượng đơn lẻ
            name = radar_list.get("name", "N/A")
            category = radar_list.get("category", "N/A")
            freq = radar_list.get("frequency", "—")
            power = radar_list.get("peak_power", "—")
            r_max = radar_list.get("range", "—")
            tree.insert("", tk.END, values=(name, category, freq, power, r_max))
            lbl_status.config(
                text="Trạng thái: Đã tải cấu hình đơn lẻ!", fg="green"
            )

    except json.JSONDecodeError:
        messagebox.showerror(
            "Lỗi", "Định dạng file JSON bị lỗi hoặc không hợp lệ!"
        )
        lbl_status.config(text="Trạng thái: Lỗi định dạng JSON", fg="red")
    except Exception as e:
        messagebox.showerror("Lỗi hệ thống", f"Gặp lỗi: {str(e)}")
        lbl_status.config(text="Trạng thái: Lỗi hệ thống", fg="red")


# --- KHỞI TẠO GIAO DIỆN ĐỒ HỌA ---
root = tk.Tk()
root.title("Cơ sở dữ liệu Hệ thống Radar - Học viện / Nghiên cứu")
root.geometry("900x550")
root.resizable(True, True)  # Cho phép phóng to cửa sổ để xem rõ hơn

# Tiêu đề chính
lbl_title = tk.Label(
    root,
    text="DANH SÁCH DỮ LIỆU CÁC HỆ THỐNG RADAR THỰC TẾ",
    font=("Arial", 14, "bold"),
    fg="#1a365d",
)
lbl_title.pack(pady=15)

# Khung chứa bảng và thanh cuộn
frame = tk.Frame(root)
frame.pack(pady=10, padx=15, fill=tk.BOTH, expand=True)

# Định nghĩa các cột hiển thị phù hợp với file JSON của bạn
columns = ("name", "category", "frequency", "power", "range")
tree = ttk.Treeview(frame, columns=columns, show="headings")

# Đặt tiêu đề hiển thị bằng tiếng Việt cho các cột
tree.heading("name", text="Tên đài Radar")
tree.heading("category", text="Phân loại / Danh mục")
tree.heading("frequency", text="Tần số hoạt động")
tree.heading("power", text="Công suất đỉnh")
tree.heading("range", text="Cự ly lý thuyết")

# Định hình độ rộng và căn lề cho từng cột
tree.column("name", width=120, anchor=tk.W)
tree.column("category", width=250, anchor=tk.W)
tree.column("frequency", width=150, anchor=tk.CENTER)
tree.column("power", width=100, anchor=tk.CENTER)
tree.column("range", width=120, anchor=tk.CENTER)

# Thêm thanh cuộn dọc (Scrollbar) để duyệt danh sách dài
scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)

# Sắp xếp vị trí bảng và thanh cuộn
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Khung điều khiển phía dưới
bottom_frame = tk.Frame(root)
bottom_frame.pack(pady=10, fill=tk.X, padx=15)

# Thay đổi text thành "Tải dữ liệu" và kết nối với chức năng chọn file thủ công
btn_load = tk.Button(
    bottom_frame,
    text="📁 Tải dữ liệu từ File",
    command=load_radar_database,
    font=("Arial", 10, "bold"),
    bg="#2b6cb0",
    fg="white",
    padx=15,
    pady=5,
)
btn_load.pack(side=tk.LEFT)

lbl_status = tk.Label(
    bottom_frame,
    text="Trạng thái: Sẵn sàng. Nhấn nút để tải file dữ liệu...",
    font=("Arial", 10, "italic"),
    fg="gray",
)
lbl_status.pack(side=tk.RIGHT, pady=5)

# Bỏ dòng tự động nạp dữ liệu cũ (root.after) để người dùng chủ động bấm nút chọn file
root.mainloop()