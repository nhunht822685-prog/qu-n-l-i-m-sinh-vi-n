import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên")

# 1. Tao du lieu
data = {
    "Ho_va_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 8, 9, 6, 8, 7, 9, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 2. Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 3. Xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Giao dien
st.title("QUAN LY DIEM SINH VIEN")

st.subheader("Bang diem sinh vien")
st.dataframe(df)

st.subheader("Thong ke")

col1, col2, col3 = st.columns(3)

col1.metric("Diem trung binh", round(df["Tong_ket"].mean(), 2))
col2.metric("Diem cao nhat", round(df["Tong_ket"].max(), 2))
col3.metric("So sinh vien dat", int((df["Tong_ket"] >= 5).sum()))

cao = df.loc[df["Tong_ket"].idxmax()]
thap = df.loc[df["Tong_ket"].idxmin()]

st.write("Sinh vien cao diem nhat:", cao["Ho_va_ten"])
st.write("Sinh vien thap diem nhat:", thap["Ho_va_ten"])

# 5. Chon sinh vien
st.subheader("Thong tin tung sinh vien")

ten = st.selectbox("Chon sinh vien", df["Ho_va_ten"])

sv = df[df["Ho_va_ten"] == ten].iloc[0]

st.write("Chuyen can:", sv["Chuyen_can"])
st.write("Giua ky:", sv["Giua_ky"])
st.write("Cuoi ky:", sv["Cuoi_ky"])
st.write("Tong ket:", round(sv["Tong_ket"], 2))
st.write("Xep loai:", sv["Xep_loai"])

# 6. Bieu do
st.subheader("Bieu do diem tong ket")

fig, ax = plt.subplots()
ax.barh(df["Ho_va_ten"], df["Tong_ket"])
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho va ten")
ax.set_xlim(0, 10)

st.pyplot(fig)

# 7. Thong tin nguoi tao
st.caption(" Nguyen Hoang Tu Nhu - 0822308002685")
