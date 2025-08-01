import streamlit as st
from policy_rag import extract_text_from_pdf, chunk_text, get_vectorstore
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Insurance Policy Q&A", layout="wide")
st.title("📋 Insurance Policy Q&A Agent")

# --- Upload PDF ---
uploaded_file = st.file_uploader("Upload your Insurance Policy PDF", type="pdf")

# Check if a new file was uploaded
if uploaded_file is not None:
    # Check if this is a new file (not the same as before)
    if 'uploaded_file_name' not in st.session_state or st.session_state['uploaded_file_name'] != uploaded_file.name:
        with st.spinner("Extracting and processing your policy..."):
            text = extract_text_from_pdf(uploaded_file)
            chunks = chunk_text(text)
            vectorstore = get_vectorstore(chunks)
            st.session_state['vectorstore'] = vectorstore
            st.session_state['uploaded_file_name'] = uploaded_file.name
        st.success("Policy uploaded and processed successfully!")

# --- Ask Question ---
if 'vectorstore' in st.session_state:
    question = st.text_input("Ask a question about your policy:")
    if question:
        with st.spinner("Thinking..."):
            # Set up Groq LLM
            llm = ChatGroq(model_name="llama-3.3-70b-versatile")
            retriever = st.session_state['vectorstore'].as_retriever()
            # Create a proper prompt template
            prompt_template = PromptTemplate(
                template="You are a helpful assistant for answering questions about insurance policies. "
                         "Answer ONLY using the provided context from the policy document. "
                         "If the answer is not found in the policy, say 'I don't know' or 'This information is not available in the policy.' "
                         "Provide clear, accurate answers based solely on the policy content.\n\n"
                         "Context:\n{context}\n\nQuestion: {question}\nAnswer:",
                input_variables=["context", "question"]
            )
            
            qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=retriever,
                return_source_documents=True,
                chain_type_kwargs={
                    "prompt": prompt_template
                }
            )
            result = qa_chain({"query": question})
            st.markdown("**Answer:**")
            st.write(result["result"])
            # Optionally show sources
            with st.expander("Show relevant policy excerpts"):
                for i, doc in enumerate(result["source_documents"]):
                    st.markdown(f"**Excerpt {i+1}:**")
                    st.write(doc.page_content)
                    st.markdown("---")
else:
    st.info("Please upload a policy PDF to begin.")