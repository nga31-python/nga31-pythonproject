st.warning("Vui lòng nhập họ tên sinh viên.")

col_search, col_rank, col_reset = st.columns([3, 2, 1])
keyword = col_search.text_input("Tìm theo tên")
rank_filter = col_rank.selectbox("Lọc xếp loại", ["Tất cả", "Giỏi", "Khá", "Trung bình", "Yếu"])
if col_reset.button("Khôi phục 10 SV"):
    st.session_state.students_df = pd.DataFrame(DEFAULT_STUDENTS)
    st.rerun()

df_calc = tinh_bang_diem(st.session_state.students_df)
view_df = df_calc.copy()

if keyword.strip():
    view_df = view_df[view_df["Họ tên"].str.contains(keyword.strip(), case=False, na=False)]
if rank_filter != "Tất cả":
    view_df = view_df[view_df["Xếp loại"] == rank_filter]

m1, m2, m3 = st.columns(3)
m1.metric("Số sinh viên hiển thị", len(view_df))
m2.metric("Điểm tổng kết trung bình", f"{view_df['Tổng kết'].mean():.2f}" if len(view_df) else "0.00")
m3.metric("Tỷ lệ Giỏi / Khá", f"{view_df['Xếp loại'].isin(['Giỏi', 'Khá']).mean() * 100:.0f}%" if len(view_df) else "0%")

st.dataframe(view_df, use_container_width=True, hide_index=True)

csv_data = df_calc.to_csv(index=False).encode("utf-8-sig")
st.download_button("Tải bảng điểm CSV", data=csv_data, file_name="bang_diem_sinh_vien.csv", mime="text/csv")
