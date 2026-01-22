import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

col1, col2 = st.columns(2)

with col1:
    st.image("images/photo.png")

with col2:
    st.title("Prashant Sharma")
    content = """
    Hi, I’m Prashant—a passionate Python programmer, an enthusiastic learner, and a dedicated
    student. I completed my high school education last year and am currently in a gap
    year, which has given me the perfect opportunity to explore my interests more deeply
    and grow both personally and professionally. During this time, I've been immersing myself 
    in the world of Python, sharpening my skills, and building a solid foundation in programming. 
    I'm especially interested in developing practical applications, exploring libraries like 
    pandas, Streamlit, and geopy, and diving into real-world problem-solving using Python. 
    I'm truly looking forward to what lies ahead and the opportunities this path will unfold.
    """
    st.info(content)

content2 = """
Below you can find some of the apps I have built in Python. Feel free to contact me!
"""
st.write(content2)

col3, empty_col, col4 = st.columns([1.5, 0.5, 1.5])

df = pd.read_csv("data.csv", sep=";")

with col3:
    for index, row in df[:10].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image(r"images/"+row["image"])
        st.write(f"[Source Code]({row['url']})")

with col4:
    for index, row in df[10:].iterrows():
        st.header(row["title"])
        st.write(row["description"])
        st.image(r"images/"+row["image"])
        st.write("[Source Code](https://pythonhow.com)")



