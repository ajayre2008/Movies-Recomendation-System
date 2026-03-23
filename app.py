import streamlit as st
import pickle
import joblib
import nltk 
import sklearn
import pandas as pd 
st.title("move Recomendation System")

with open("movies.pickle",'rb') as m:
    movies=pickle.load(m)

similarity=joblib.load("similarity.joblib")

movie_names=movies['title_x'].values

def recomend(Name_Movies): #copied from exisitng code 
    movie_index=movies[movies['title_x'] == Name_Movies].index[0]
    recomend=similarity[movie_index]   # recomendations 
    movie_list=sorted(enumerate(recomend),reverse=True,key=lambda x : x[1])[1:6] # u will be getting indexes

    recomend_movies=[]

    for i in movie_list:
        recomend_movies.append(movies.iloc[i[0]].title_x)
        # st.write(movies.iloc[i[0]].title_x)
    return recomend_movies


Name_Movies=st.selectbox("Enter The Movie Name:",movie_names)

if st.button("Recomend"):
    R=recomend(Name_Movies)
    st.write("The recomended movies are :")
    for i in R:
        st.write(i)
