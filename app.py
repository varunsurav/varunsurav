import streamlit as st
import requests

# Hugging Face Inference API endpoint and your IBM 3.2 2B instruct model name
API_URL = "https://api-inference.huggingface.co/models/ibm/3.2-2b-instruct"
API_TOKEN = "YOUR_HUGGINGFACE_API_TOKEN"  # Replace with your token

headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}

def query(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"API returned status code {response.status_code}"}

def generate_prompt(user_input, user_type):
    """
    Generate a prompt for the IBM model that adapts tone and complexity
    based on user demographic (student or professional)
    """
    base_prompt = (
        f"You are a personal finance assistant. "
        f"Provide financial advice tailored to a {user_type}. "
        f"Answer the user's question clearly and concisely.\n\n"
        f"User question: {user_input}\n"
        f"Answer:"
    )
    return base_prompt

def main():
    st.title("Personal Finance Chatbot")

    st.sidebar.header("User Profile")
    user_type = st.sidebar.selectbox("Select User Type", ["Student", "Professional"])

    user_input = st.text_area("Ask your personal finance question:")

    if st.button("Get Advice"):
        if not user_input.strip():
            st.warning("Please enter a question.")
            return

        prompt = generate_prompt(user_input, user_type.lower())
        payload = {
            "inputs": prompt,
            "parameters": {"max_new_tokens": 200, "temperature": 0.7}
        }

        with st.spinner("Generating response..."):
            output = query(payload)
        
        if "error" in output:
            st.error(output["error"])
        else:
            # The model output text is usually in output[0]['generated_text']
            answer = output[0]["generated_text"]
            # Remove prompt from answer if echoed
            answer = answer.replace(prompt, "").strip()
            st.markdown(f"**Chatbot:** {answer}")

if __name__ == "__main__":
    main()
