
# Import required libraries
import streamlit as st
import pandas as pd
from io import BytesIO
from pypdf import PdfReader

# Import the Gemini function
from ai_engine import ask_ai


# Configure the Streamlit page
st.set_page_config(
    page_title="AI Business Assistant",
    page_icon="🤖",
    layout="centered"
)


# App heading
st.title("🤖 AI Business Assistant")
st.caption("Your AI-powered business growth partner")

st.divider()

# Ask the user to upload files
st.subheader("📎 Upload Your Files")

uploaded_files = st.file_uploader(
    "Attach PDF, Excel or CSV files",
    type=["pdf", "xlsx", "xls", "csv"],
    accept_multiple_files=True
)


# Function to extract text from PDF files
def extract_pdf(file):

    # Read the uploaded PDF
    pdf_reader = PdfReader(BytesIO(file.getvalue()))

    extracted_text = ""

    # Extract text from every page
    for page_number, page in enumerate(pdf_reader.pages):
        page_text = page.extract_text() or ""

        extracted_text += (
            f"\n--- Page {page_number + 1} ---\n"
            f"{page_text}"
        )

    return extracted_text


# Function to extract data from Excel files
def extract_excel(file):

    # Read all sheets from the Excel file
    sheets = pd.read_excel(
        BytesIO(file.getvalue()),
        sheet_name=None
    )

    extracted_text = ""

    # Extract data from each sheet
    for sheet_name, dataframe in sheets.items():

        extracted_text += f"\n--- Sheet: {sheet_name} ---\n"

        extracted_text += dataframe.to_string(index=False)

    return extracted_text


# Function to extract data from CSV files
def extract_csv(file):

    # Read the CSV file
    dataframe = pd.read_csv(BytesIO(file.getvalue()))

    return dataframe.to_string(index=False)


# Function to process uploaded files
def process_files(files):

    all_file_content = ""

    for file in files:

        st.write(f"Reading: {file.name}")

        # Identify the file type
        file_extension = file.name.split(".")[-1].lower()

        if file_extension == "pdf":
            content = extract_pdf(file)

        elif file_extension in ["xlsx", "xls"]:
            content = extract_excel(file)

        elif file_extension == "csv":
            content = extract_csv(file)

        else:
            continue

        # Add extracted content to the combined text
        all_file_content += (
            f"\n\nFILE NAME: {file.name}\n"
            f"{content}\n"
        )

    return all_file_content


st.divider()

# Ask the user's question
st.subheader("💬 Ask Your Business Question")

question = st.text_area(
    "What would you like help with?",
    placeholder="Example: Analyse the uploaded sales report and identify the top-performing products..."
)


# Generate answer button
if st.button("Generate Answer", type="primary"):

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        try:

            with st.spinner("Reading files and generating your answer..."):

                # Extract content from uploaded files
                file_content = ""

                if uploaded_files:

                    file_content = process_files(uploaded_files)

                # Prepare the prompt for Gemini
                if file_content:

                    prompt = f"""
                    You are an intelligent AI Business Assistant.

                    Answer the user's question using the uploaded
                    document information wherever relevant.

                    If the answer is not available in the uploaded
                    files, clearly mention that.

                    Do not invent data or facts.

                    UPLOADED FILE CONTENT:

                    {file_content}

                    USER QUESTION:

                    {question}
                    """

                else:

                    prompt = question

                # Send the prompt to Gemini
                answer = ask_ai(prompt)

            # Display the AI response
            st.subheader("🤖 AI Response")
            st.write(answer)

        except Exception as e:

            st.error(f"Something went wrong: {e}")


# Display uploaded file names
if uploaded_files:

    st.divider()
    st.subheader("📁 Attached Files")

    for file in uploaded_files:
        st.success(f"✓ {file.name}")
