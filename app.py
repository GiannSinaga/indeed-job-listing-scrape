import streamlit as st
import pandas as pd
from scrap import scrape_indeed

st.set_page_config(page_title="Scrape")

st.title(":blue[Indeed] Job Listing Scraper")

st.write("Cari nama lowongan dan lokasi.")

keyword = st.text_input("Nama Lowongan", placeholder= "e.g. Human Resource")

location = st.text_input("Lokasi", placeholder='e.g. Jakarta')

max_pages = st.number_input("Halaman maksimum", min_value=1, max_value=10, value=1)

col1, col2 = st.columns([5, 1])

with col2:
    button = st.button(
        "Scrape",
        type="secondary",
        use_container_width=True,
    )


if button:
    if keyword == "" or location == "":
        st.warning("Anda wajib mengisi kedua kolom.")
    else:
        st.info("Membuka browser, silahkan selesaikan captcha/verification jika muncul di browser.")
        with st.spinner("Scraping data. Klik enter di terminal anda untuk memulai."):
           data = scrape_indeed(keyword, location, max_pages) #Proses Scraping
           

        if data:
            df = pd.DataFrame(data)
            st.success(f"Scraping selesai! ✅")
            st.dataframe(df, use_container_width=True)

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="vacancies_indeed.csv",
                mime="text/csv"
            )

        else:
            st.warning("Tidak ada data yang ditemukan.")

        col1,col2,col3 = st.columns(3)
        with col1:
            st.metric("Total Lowongan", len(data))
        with col2:
            st.metric("Jumlah Perusahaan", df['Company Name'].nunique())
        with col3:
            st.metric("Jumlah Lokasi", df['Location'].nunique())

        st.subheader("Top 5 Perusahaan dengan Lowongan Terbanyak")
        top_companies = df['Company Name'].value_counts().head(5)
        st.bar_chart(top_companies, color="#30AFFF")








        
