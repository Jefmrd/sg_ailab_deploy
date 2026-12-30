import streamlit as st

def Home():
    st.title("Hello world")

    st.header("1. Text")
    st.subheader("This is subheader")
    st.write("Halo, hi")
    st.markdown("Aku itu **tebal** and *italic*")

    st.header("2. Input")
    name = st.text_input("Nama anda")
    color = st.selectbox("Warna Favorit", ["Merah", "Biru", "Hijau"])
    agree = st.checkbox("Aku setuju")

    if st.button("Submit"):
        st.success(f"Hi {name}, you chose {color}")
        st.write("Agree:", agree)

    st.header("3. Layouts")
    left, right = st.columns(2)
    left.write("Left Column")
    rate = left.slider("Seberapa keren aku", min_value=0, max_value=5, value=3)
    left.write(f"Rating: {rate}")

    right.write("Right Column")

def SlidePage():
    st.header("Slider")
    age = st.slider("Umurmu:", min_value=0, max_value=100, value=20)
    st.write("Umur anda:", age)

st.sidebar.title("My AI Kisah")
st.sidebar.write("Ini AI gue")

home_page = st.Page(Home, title="Home", default=True)
slider_page = st.Page(SlidePage, title="Slider")

page = st.navigation([home_page, slider_page], position="hidden")
st.sidebar.page_link(home_page)
st.sidebar.page_link(slider_page)

page.run()
