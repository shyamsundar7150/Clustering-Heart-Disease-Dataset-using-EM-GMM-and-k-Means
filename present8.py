import streamlit as st
import pandas as pd
import base64

st.set_page_config(page_title="Clustering Heart Disease Dataset using EM (GMM) and k-Means", layout="wide")

# ---------- BACKGROUND IMAGE ----------
def set_bg(image_file):

    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        h1,h2,h3,h4,h5,h6,p,li {{
            color:white;
        }}

        .slide-box{{
        height:80vh;
        display:flex;
        justify-content:center;
        align-items:center;
        }}

        .slide-content{{
        text-align:left;
        font-size:28px;
        margin-top:-110px;
        }}

        .slide-title{{
        text-align:center;
        font-size:48px;
        font-weight:bold;
        margin-bottom:25px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

set_bg("stream3.png")


# ---------- SIDEBAR ----------
st.sidebar.title("Presentation Slides")

st.sidebar.markdown(
"""
### Project Link
[Open Colab Project](https://colab.research.google.com/drive/1yUUmenUiRBm2bwfnpYczwUubgoKmasXC)

📊 **PPT Presentation**  
[Open PPT Presentation](https://onedrive.live.com/personal/7cf96e7fa5ee36e6/_layouts/15/doc.aspx?resid=aa9fa432-e1dd-471d-9463-483f3e6a3228&cid=7cf96e7fa5ee36e6)

"""
)

slide = st.sidebar.radio(
    "Go to",
    [
        "Title",
        "Aim",
        "Purpose",
        "Clustering Concept",
        "Working Principle",
        "Applications",
        "Advantages"
    ]
)


# -------- TITLE SLIDE --------
if slide == "Title":

    st.markdown("""
    <div style="
    height:80vh;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    text-align:center;
    color:white;
    font-family:'Patrick Hand', cursive;
    ">

    <p style="font-size:45px;">	 
    Clustering Heart Disease Dataset using EM (GMM) and k-Means <br>

    <h2>Machine Learning Algorithm Lab</h2>
	
    <h3>MSc DS & AI</h3>​ 
    
    <h3>Shyam Sundar V</h3> 

    <h3>Reg No: 253692301025</h3> 

    </p>

    </div>
    """, unsafe_allow_html=True)


# -------- AIM --------
elif slide == "Aim":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Aim</div>

    • To apply the Expectation-Maximization (EM) algorithm on a heart disease dataset <br>
    • To apply the k-Means clustering algorithm on the same dataset <br>
    • To compare clustering performance between EM (GMM) and k-Means <br>
    • To analyze clustering quality and interpret the results

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- PURPOSE --------
elif slide == "Purpose":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Purpose</div>

    • To understand unsupervised learning techniques <br>
    • To explore clustering methods in medical datasets <br>
    • To evaluate how different algorithms group similar patient data

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- CONCEPT --------
elif slide == "Clustering Concept":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Clustering Concept</div>

    • Clustering is an unsupervised machine learning technique <br>
    • It groups similar data points based on feature similarity <br>
    • k-Means partitions data into k clusters using centroids <br>
    • EM (GMM) models clusters using probability distributions

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- WORKING PRINCIPLE --------
elif slide == "Working Principle":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Working Principle</div>

    • Load the heart disease dataset <br>
    • Apply k-Means clustering to group patient records <br>
    • Apply EM algorithm using Gaussian Mixture Model <br>
    • Compare clustering results and evaluate performance

    </div>
    </div>
    """, unsafe_allow_html=True)



# -------- APPLICATIONS --------
elif slide == "Applications":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Applications</div>

    • Patient segmentation in healthcare analytics <br>
    • Disease risk grouping in medical datasets <br>
    • Customer segmentation in marketing <br>
    • Pattern discovery in large datasets

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- ADVANTAGES --------
elif slide == "Advantages":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Advantages</div>

    • Helps discover hidden patterns in data <br>
    • Useful for exploratory data analysis <br>
    • k-Means is simple and computationally efficient <br>
    • EM algorithm provides probabilistic clustering

    </div>
    </div>
    """, unsafe_allow_html=True)