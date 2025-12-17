import d_l_m_s
import streamlit as st
if 'library' not in st.session_state:
    st.session_state.library = d_l_m_s.Library()
if 'current_user' not in st.session_state:
    st.session_state.current_user = None
if 'message' not in st.session_state:
    st.session_state.message = ""
st.title("Digital Library Management System")
st.write("Built By Umair Shah Using Streamlit")
menu  = st.sidebar.selectbox(
    "Select Action",
    ["Add New Book","Search Book By Title","Search Book By Author","Borrow Book","Return Book","View Borrowed Records","View All Books","Check Book Availability"]
)
# Add New Book
if menu == "Add New Book":
    st.header("Add New Book")
    title = st.text_input("Book Title")
    author = st.text_input("Book Author")
    book_id = st.number_input("Book ID", min_value = 1111, max_value = 999999)
    total_copies = st.number_input("Total Copies",min_value = 1)
    if st.button("Add Book"):
        msg = st.session_state.library.add_new_book(title, author, book_id, total_copies)
        st.success(msg)
# Search Book by Title
elif menu == "Search Book By Title":
    st.header("Search Book By Title")
    title = st.text_input("Book Title")
    if st.button("Show Book"):
        result = st.session_state.library.search_book_by_title(title)
        st.write(result)
# Search Book by Author
elif menu == "Search Book By Author":
    st.header("Search Book By Author")
    author = st.text_input("Book Author")
    if st.button("Show Book"):
        result = st.session_state.library.search_book_by_author(author)
        if isinstance(result, list):
            for book in result:
                st.write(book)
        else:
            st.error(result)
# Borrow Book
elif menu == "Borrow Book":
    st.header("Borrow Book")
    user_id = st.number_input("Enter User ID", min_value = 1111, max_value = 9999)
    user_name = st.text_input("Enter User Name")
    book_id = st.number_input("Enter Book ID", min_value = 1111, max_value = 999999)
    if st.button("Borrow Book"):
        msg = st.session_state.library.borrow_book(user_id, user_name, book_id)
        st.success(msg)
# Return Book
elif menu == "Return Book":
    st.header("Return Book")
    user_id = st.number_input("Enter User ID", min_value = 1111, max_value = 9999)
    book_id = st.number_input("Enter Book ID", min_value = 1111, max_value = 999999)
    if st.button("Return Book"):
        msg = st.session_state.library.return_book(user_id, book_id)
        st.success(msg)
# View Borrowed Records
elif menu == "View Borrowed Records":
    st.header("View Borrowed Records")
    if st.button("Show Borrowed Records"):
        records = st.session_state.library.borrow_records
        if not records:
            st.info("No books have been borrowed yet.")
        else:
            for user_id, book_id in records:
                user_name = st.session_state.library.users[user_id].user_name
                book_title = st.session_state.library.books[book_id].title
                st.write(f"User: {user_name} (ID: {user_id}) Borrowed Book: {book_title} (ID: {book_id})")
# View All books
elif menu == "View All Books":
    st.header("View All Books")
    if st.button("Show All Books"):
        books = st.session_state.library.view_all_books()
        for book in books:
            st.write(book)
# Check Book Availability
elif menu == "Check Book Availability":
    st.header("Check Book Availability")
    book_id = st.number_input("Enter Book ID", min_value = 1111, max_value = 999999)
    if st.button("Check"):
        msg = st.session_state.library.check_book_availability(book_id)
        st.success(msg)