import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")

st.set_page_config(page_title="News App", page_icon="📰")

st.title("📰 Latest News App")
st.write("Enter the City Name for news information ")

search = st.text_input("Enter City Name:")

if st.button("Fetch News"):

    if search.strip() == "":
        st.warning("Please enter a keyword.")
    else:
        API_URL = f"https://newsapi.org/v2/everything?q={search}&sortBy=publishedAt&language=en&apiKey={API_KEY}"

        response = requests.get(API_URL)
        news = response.json()

        if news["status"] == "ok":

            articles = news["articles"]

            if len(articles) == 0:
                st.warning("No news found.")
            else:
                for article in articles:

                    title = article.get("title")
                    author = article.get("author")
                    description = article.get("description")
                    image = article.get("urlToImage")
                    source = article.get("source", {}).get("name")
                    published_at = article.get("publishedAt")
                    article_url = article.get("url")

                    st.subheader(title)

                    if image:
                        st.image(image, use_container_width=True)

                    st.write("Author:", author)
                    st.write("Source:", source)
                    st.write("Published:", published_at)
                    st.write(description)

                    st.markdown(f"[Read Full Article]({article_url})")

                    st.divider()

        else:
            st.error(news.get("message"))