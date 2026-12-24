"""Reading List: the books you want to read, are reading and have finished."""

import streamlit as st

from storage import load_books, save_books

STATUSES = ["To read", "Reading", "Done"]

st.set_page_config(page_title="Reading List", page_icon=":material/menu_book:")
st.title("Reading List")

if "books" not in st.session_state:
    st.session_state.books = load_books()
books = st.session_state.books

with st.form("new_book", clear_on_submit=True):
    title = st.text_input("Title").strip()
    author = st.text_input("Author").strip()
    status = st.selectbox("Status", STATUSES)
    rating = st.slider("Rating", 1, 5, 3)
    added = st.form_submit_button("Add book")

if added:
    if not title or not author:
        st.error("Type a title and an author.")
    elif any(book["title"].lower() == title.lower() for book in books):
        st.error(f"{title} is already on your list.")
    else:
        book = {"title": title, "author": author, "status": status, "rating": rating}
        books.append(book)
        save_books(books)
        st.success(f"Added {title}.")

counts = [sum(book["status"] == label for book in books) for label in STATUSES]
for column, label, count in zip(st.columns(3), STATUSES, counts):
    column.metric(label, count, border=True)
st.bar_chart({"Status": STATUSES, "Books": counts}, x="Status", y="Books", sort=False)

choice = st.selectbox("Show", ["All"] + STATUSES)
shown = [book for book in books if choice == "All" or book["status"] == choice]
st.dataframe(shown, hide_index=True)
