import re
import streamlit as st


def check_password(password: str) -> tuple[int, list[str]]:
    """Return a score from 0 to 5 and improvement tips."""
    checks = {
        "Gunakan minimal 12 karakter.": len(password) >= 12,
        "Tambahkan huruf kecil.": bool(re.search(r"[a-z]", password)),
        "Tambahkan huruf besar.": bool(re.search(r"[A-Z]", password)),
        "Tambahkan angka.": bool(re.search(r"\d", password)),
        "Tambahkan simbol, misalnya !, @, atau #.": bool(re.search(r"[^A-Za-z0-9]", password)),
    }
    score = sum(checks.values())
    tips = [tip for tip, passed in checks.items() if not passed]

    if password and re.search(r"(.)\1{2,}", password):
        score = max(0, score - 1)
        tips.append("Hindari mengulang karakter yang sama berkali-kali.")
    if password and re.search(r"password|qwerty|123456|admin", password, re.I):
        score = max(0, score - 2)
        tips.append("Hindari kata sandi umum atau urutan yang mudah ditebak.")

    return score, tips


st.set_page_config(page_title="Pengecek Kekuatan Kata Sandi", page_icon="🔐")
st.title("🔐 Pengecek Kekuatan Kata Sandi")
st.write("Periksa kekuatan kata sandi dan dapatkan saran untuk membuatnya lebih aman.")
st.info("Kata sandi hanya diperiksa oleh aplikasi ini dan tidak disimpan.")

password = st.text_input("Masukkan kata sandi", type="password", help="Kata sandi tidak akan ditampilkan.")

if password:
    score, tips = check_password(password)
    levels = {
        0: ("Sangat lemah", "🔴"),
        1: ("Sangat lemah", "🔴"),
        2: ("Lemah", "🟠"),
        3: ("Cukup", "🟡"),
        4: ("Kuat", "🟢"),
        5: ("Sangat kuat", "🟢"),
    }
    label, icon = levels[score]
    st.subheader(f"{icon} Kekuatan: {label}")
    st.progress(score / 5, text=f"Skor: {score}/5")

    st.markdown("#### Saran perbaikan")
    if tips:
        for tip in tips:
            st.write(f"- {tip}")
    else:
        st.success("Bagus! Kata sandi memenuhi semua pemeriksaan.")
else:
    st.caption("Mulai mengetik untuk melihat penilaian dan saran.")

with st.expander("Bagaimana cara penilaian?"):
    st.write("Pemeriksaan melihat panjang minimal 12 karakter, huruf kecil dan besar, angka, serta simbol. Pengulangan karakter dan kata sandi umum mengurangi skor.")
