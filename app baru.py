import streamlit as st

st.set_page_config(page_title="Prediksi Risiko Retur Produk")

st.title("Prediksi Risiko Retur Produk")

price_usd = st.number_input("Harga Produk (USD)", min_value=0.0)
discount_pct = st.number_input("Diskon (%)", min_value=0.0, max_value=100.0)
customer_tenure_months = st.number_input("Lama Berlangganan (bulan)", min_value=0)
prior_purchases = st.number_input("Jumlah Pembelian Sebelumnya", min_value=0)
prior_return_rate = st.number_input("Riwayat Retur", min_value=0.0)
product_rating = st.number_input("Rating Produk", min_value=0.0, max_value=5.0)

if st.button("Prediksi"):
    st.success("Hasil Prediksi")
    st.write("Produk Berpotensi Diretur")