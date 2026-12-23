import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo DataFrame 10 sinh viên (giống hệt file Colab của bạn)
ho_ten = ["Kỳ", "Huy", "Chi", "Hảo", "Hà", "Linh", "Mai", "Ngọc", "Phuc", "Trường"]
chuyen_can = [9.0, 8.5, 7.0, 9.5, 8.0, 6.0, 7.5, 7.5, 9.0, 8.0]
giua_ky =    [9.0, 7.5, 6.5, 9.0, 7.5, 5.5, 8.0, 6.0, 8.5, 9.5]
cuoi_ky =    [9.5, 8.5, 8.0, 9.5, 6.0, 4.0, 9.0, 7.0, 8.0, 8.5]

df = pd.DataFrame({
    "Ho_ten": ho_ten,
    "Chuyen_can": chuyen_can,
    "Giua_ky": giua_ky,
    "Cuoi_ky": cuoi_ky
})

# 3. Tính điểm tổng kết và Xếp loại
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(dkt):
    if dkt >= 8.5:
        return "Giỏi"
    elif 7.0 <= dkt < 8.5:
        return "Khá"
    elif 5.0 <= dkt < 7.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê
st.subheader("Thống kê lớp")
diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

st.write(f"**Điểm trung bình của lớp:** {round(diem_tb, 2)}")
st.write(f"**Sinh viên có điểm cao nhất:** {sv_cao['Ho_ten']} - {sv_cao['Tong_ket']} điểm")
st.write(f"**Sinh viên có điểm thấp nhất:** {sv_thap['Ho_ten']} - {sv_thap['Tong_ket']} điểm")
st.write(f"**Số sinh viên đạt (tổng kết >= 5):** {so_dat}")

# 5. Danh sách xổ xuống (Selectbox) chọn sinh viên
st.subheader("Tra cứu điểm từng sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten_chon].iloc[0]

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Chuyên cần", sv["Chuyen_can"])
col2.metric("Giữa kỳ", sv["Giua_ky"])
col3.metric("Cuối kỳ", sv["Cuoi_ky"])
col4.metric("Tổng kết", sv["Tong_ket"])
col5.metric("Xếp loại", sv["Xep_loai"])

# 6. Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="dodgerblue")
ax.invert_yaxis()
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)

# 7. Họ tên và MSSV người tạo ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Người thực hiện: Lưu Nhã Kỳ - MSSV: 082308003295")