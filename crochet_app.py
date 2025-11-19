import streamlit as st

st.set_page_config(page_title="Proyecto de Crochet", page_icon="🧶")

st.title("🧶 Seguimiento de proyecto de crochet")
st.write("Marca cada paso como completado conforme avances en tu proyecto.")

# Lista de pasos tal como los pasaste (uno por paso del botón)
PASOS_CROCHET = [
    "Row 1-5: slst blo",
    "Row 6: slstblo 2 stch unworked",
    "Row 7: slstblo until heel stitch (stich 22), then 2 more slst",
    "without chain 1 turn",
    "skip 2 slst",
    "14slst blo",
    "chain 1 and turn",
    "slst blo 14 + 2 slst, turn",
    "skip 2, slst blo 12, ch1, turn",
    "slst blo 12, + 2slst, turn",
    "skip 2, slst blo 10, ch1, turn",
    "slst blo 10+2, turn",
    "skip2, slstblo 8, ch1, turn",
    "slst blo 8+2 turn",
    "skip 2, slstblo 6, ch1, turn",
    "slst blo 6+2 turn",
    "skip 2, slstblo 4, ch1, turn",
    "slstblo 4+2, turn",
    "skip 2, slstblo 2, ch1, turn",
    "cuenta cuantos stitches hay desde el talon a la parte arriba: 12 stitches",
    "slstblo all the way up",
    "row 8: slstblo, 2 stitch unworked",
    "row 9: slstblo",
    "row 10: slstblo, 2 stch unworked",
    "row 11: slstblo",
    "row 12: slstblo, 2 stitch unworked",
    "row 13: slstblo",
    "row 14: slstblo",
    "row 15: slstblo",
    "row 16: slstblo, 8 stch unworked",
    "row 17: slstblo",
    "row 18: slstblo + 2 slst",
    "row 19: slstblo",
    "row 20: slstblo + 2 slst",
    "row 21: slstblo",
    "row 22: slstblo +2 slst",
    "row 23: slstblo",
    "row 24: slstblo",
    "row 25-39 (14 rows): slstblo 14",
    "row 40: slstblo, 2 stch unworked",
    "row 41: slstblo",
    "row 42: slstblo, 2 stch unworked",
    "row 43: slstblo",
    "row44: slstblo, 2 stch unworked",
    "row 45: slstblo",
    "row 46: slstblo, 2 stch unworked",
    "row: 47: slstblo",
    "row: 48: slstblo, including stairs",
    "row 49: slstblo",
    "row 50: slstblo, 8 stch unworked",
    "--",
    "row 51: slstblo",
    "row 52: slstblo + 2 slst",
    "row 53: slstblo",
    "row 54: slstblo+ 2 slst",
    "row 55: slstblo",
    "row 56 (heel):",
    "slstblo until the stitch marker (stch 12) + 2slst",
    "2 slst, ch1, turn",
    "4 slst, ch1, turn",
    "4 slst, ch1, turn",
    "6 slst, ch1, turn",
    "6 slst, ch1, turn",
    "8 slst, ch1, turn",
    "8 slst, ch1, turn",
    "10 slst, ch1, turn",
    "10 slst, ch1, turn",
    "12 slst, ch1, turn",
    "12 slst, ch1, turn",
    "14 slst",
    "slstblo + 2 slst",
    "row: 57: slstblo (14 slst on heel)",
    "row 58: slstblo + 2 slst",
    "row 59-61: slstblo",
]

# Inicializar estado
if "paso_actual" not in st.session_state:
    st.session_state.paso_actual = 0  # índice del paso actual

total_pasos = len(PASOS_CROCHET)
pasos_completados = st.session_state.paso_actual
progreso = pasos_completados / total_pasos if total_pasos > 0 else 0

st.subheader("Progreso")
st.progress(progreso)
st.write(f"Pasos completados: **{pasos_completados} / {total_pasos}**")

st.divider()

# Paso actual
if st.session_state.paso_actual < total_pasos:
    paso = PASOS_CROCHET[st.session_state.paso_actual]
    st.subheader("Paso actual")
    st.write(f"**Paso {st.session_state.paso_actual + 1}:** {paso}")

    if st.button("✅ Marcar este paso como completado"):
        st.session_state.paso_actual += 1
        st.rerun()
else:
    st.subheader("🎉 ¡Proyecto completado!")
    st.write("Has terminado todos los pasos de este proyecto de crochet.")

st.divider()
st.subheader("Lista completa de pasos")

for i, paso in enumerate(PASOS_CROCHET):
    if i < st.session_state.paso_actual:
        st.write(f"✅ **Paso {i+1}:** {paso}")
    elif i == st.session_state.paso_actual:
        st.write(f"➡️ **Paso {i+1}:** {paso} *(en progreso)*")
    else:
        st.write(f"⬜ **Paso {i+1}:** {paso}")
