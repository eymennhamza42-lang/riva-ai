import streamlit as st
import requests

st.set_page_config(
    page_title="Riva AI", 
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Riva - Yapay Zeka Asistanım")
st.markdown("---")

# Soru girişi
soru = st.text_area(
    "Sorunuzu yazın:", 
    placeholder="Örnek: Merhaba, nasılsın? 2+2 kaç eder? Atatürk kimdir?",
    height=100
)

# Gönder butonu
if st.button("Gönder", type="primary"):
    if soru:
        with st.spinner("Düşünüyorum..."):
            try:
                # Ollama'ya bağlan
                r = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "phi",
                        "prompt": soru,
                        "stream": False
                    },
                    timeout=30
                )
                cevap = r.json()["response"]
                st.success("Cevap:")
                st.write(cevap)
            except:
                st.error("Ollama çalışmıyor! Lütfen daha sonra tekrar dene.")
    else:
        st.warning("Lütfen bir soru yazın.")

st.markdown("---")
st.caption("© 2026 Riva AI - Özel Yapay Zeka Asistanı")
