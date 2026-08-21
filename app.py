import streamlit as st
import pandas as pd
from scrap import scrape_indeed

st.set_page_config(page_title="Scrape")

st.title("Indeed Job Listing Scraper")

st.write("Cari nama lowongan dan lokasi.")

keyword = st.text_input("Nama Lowongan", placeholder= "e.g. Human Resource")

location = st.text_input("Lokasi", placeholder='e.g. Jakarta')

max_pages = st.number_input("Halaman maksimum", min_value=1, max_value=10, value=1)

button = st.button("Scrape", type="primary")

if button:
    if keyword == "" or location == "":
        st.warning("Anda wajib mengisi kedua kolom.")
    else:
        st.info("Scraping data, mohon tunggu.\n"
               "Membuka browser, silahkan selesaikan captcha/verification jika muncul di browser.")
        with st.spinner("Scraping data. Klik tombol enter di terminal anda jika sudah menyelesaikan captcha/verification di browser."):
           data = scrape_indeed(keyword, location, max_pages)
           

        if data:
            df = pd.DataFrame(data)
            st.success(f"Scraping selesai. Total data: {len(data)}")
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
