import streamlit as st

st.title("Formulario de registro estudiantil IP-2026")

nombre= st.text_input("Nombre completo")
edad=st.number_input("Edad", min_value=0, max_value=80)
carrera=st.selectbox("Carrera", ["Ingenieria en Computacion", "Diseño Web","Tenico en informatica"] )
comentario=st.text_area("Comentario adicion (opcional)")

if st.button("Enviar"):
    st.write("###Datos registrados")
    st.write(f"**Nombre completo** : {nombre}")
    st.write(f"**Edad** : {edad}")
    st.write(f"**Carrera** : {carrera}")
    st.write(f"**Comentario** : {comentario}")
    st.success("Formulario enviado con exito")