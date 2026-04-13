import streamlit as st       # Streamlit is a library used for creating web applications with simple Python scripts.
import google.generativeai as genai
import os

## Function To get response from Gemini model

def handle_response(input_text,no_words,blog_style, api_key) ->str :
    genai.configure(api_key=api_key)

    # Set up the model
    generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 0,
    "max_output_tokens": 8192,
    }

    safety_settings = [
    {
        "category": "HARM_CATEGORY_HARASSMENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_HATE_SPEECH",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    ]

    model = genai.GenerativeModel(model_name="gemini-1.5-pro-latest",
                                generation_config=generation_config,
                                safety_settings=safety_settings)

    convo = model.start_chat(history=[])

    response = convo.send_message(f"Write a blog post on the topic {input_text} in a style suitable for {blog_style} readers. Ensure the blog adheres to a word limit of approximately {no_words} words. Use a clear and engaging writing style with relevant examples and explanations. Focus on providing valuable information and insights for the target audience.")
    return response.text


st.set_page_config(page_title="Generate Blogs",
                    page_icon='🤖',
                    layout='centered',
                    initial_sidebar_state='collapsed')

with st.sidebar:
    st.title("⚙️ Configuration")
    api_key_input = st.text_input("Gemini API Key", type="password")
    st.caption("You can get your API key from Google AI Studio.")

st.header("Generate Blogs ")

input_text=st.text_input("Enter the Blog Topic")

## creating to more columns for additonal 2 fields

col1,col2=st.columns([5,5])

with col1:
    no_words=st.text_input('No of Words')
with col2:
    blog_style=st.selectbox('Writing the blog for',('Researchers','Data Scientist','Common People'),index=0)
    #to add style to the blog 
submit=st.button("Generate")

## Final response
if submit:
    if not api_key_input:
        st.error("⚠️ Please enter your Gemini API Key in the sidebar configuration to proceed.")
    else:
        with st.spinner("Generating your blog..."):
            try:
                st.write(handle_response(input_text,no_words,blog_style, api_key_input))
            except Exception as e:
                st.error(f"Failed to generate block due to error: {e}")

# This block allows you to run this python file directly like a normal script
if __name__ == '__main__':
    import sys
    import os
    from streamlit.web import cli as stcli
    if "STREAMLIT_RUNNING" not in os.environ:
        os.environ["STREAMLIT_RUNNING"] = "true"
        sys.argv = ["streamlit", "run", sys.argv[0]]
        sys.exit(stcli.main())