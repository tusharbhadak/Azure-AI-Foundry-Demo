"""
Azure AI Foundry Dashboard
A GUI dashboard for text-to-image generation and model interaction using Streamlit
"""

import os
import base64
import tempfile
from dotenv import load_dotenv
import streamlit as st
from openai import AzureOpenAI
from azure.core.credentials import AzureKeyCredential
from azure.ai.projects import AIProjectClient
from PIL import Image

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Azure AI Foundry Dashboard",
    page_icon="🎨",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Display current configuration status
    foundry_endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
    foundry_api_key = os.getenv("FOUNDRY_PROJECT_API_KEY")
    mai_endpoint = os.getenv("MAI_ENDPOINT")
    mai_api_key = os.getenv("MAI_API_KEY")
    azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    azure_openai_key = os.getenv("AZURE_OPENAI_API_KEY")
    
    st.subheader("Connection Status")
    
    if foundry_endpoint and foundry_api_key:
        st.success("✅ Foundry Project configured")
    else:
        st.error("❌ Foundry Project configuration missing")
    
    if mai_endpoint and mai_api_key:
        st.success("✅ MAI configured")
    else:
        st.error("❌ MAI configuration missing")
    
    if azure_openai_endpoint and azure_openai_key:
        st.success("✅ Azure OpenAI configured")
    else:
        st.error("❌ Azure OpenAI configuration missing")
    
    st.divider()
    
    # Model selection
    st.subheader("🤖 Model Selection")
    
    # Text model options
    text_models = ["gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "gpt-35-turbo"]
    selected_text_model = st.selectbox(
        "Text Model",
        text_models,
        index=0,
        help="Select the model for text generation"
    )
    
    # Image model options
    image_models = ["MAI-Image-2.5", "gpt-image-1", "gpt-image-1.5"]
    selected_image_model = st.selectbox(
        "Image Generation Model",
        image_models,
        index=0,
        help="Select the model for image generation"
    )
    
    st.divider()
    
    # Image generation settings
    st.subheader("🖼️ Image Settings")
    
    image_size = st.selectbox(
        "Image Size",
        ["1024x1024", "1792x1024", "1024x1792"],
        index=0,
        help="Select the output image dimensions"
    )
    
    image_quality = st.selectbox(
        "Quality",
        ["standard", "high"],
        index=0,
        help="Select image quality (higher quality takes longer)"
    )
    
    image_format = st.selectbox(
        "Output Format",
        ["png", "jpeg"],
        index=0,
        help="Select output image format"
    )
    
    st.divider()
    
    st.info("💡 Configure your API keys in the .env file")

# Main content area
st.title("🎨 Azure AI Foundry Dashboard")
st.markdown("Generate images from text and interact with AI models using Azure AI Foundry")

# Tabs for different functionalities
tab1, tab2 = st.tabs(["🖼️ Text to Image", "💬 Chat with Model"])

# Tab 1: Text to Image Generation
with tab1:
    st.header("Text to Image Generation")
    st.markdown("Generate images from text descriptions using Azure OpenAI image generation models")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        prompt = st.text_area(
            "Enter your image prompt",
            placeholder="A serene mountain landscape at sunset with a crystal clear lake reflecting the golden sky...",
            height=150,
            help="Describe the image you want to generate in detail"
        )
        
        generate_btn = st.button("🚀 Generate Image", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("Tips for better results")
        st.markdown("""
        - Be specific and detailed in your descriptions
        - Include artistic style (e.g., "in the style of Van Gogh")
        - Specify lighting and mood
        - Mention composition and perspective
        - Use descriptive adjectives
        """)
    
    if generate_btn:
        if not prompt:
            st.error("⚠️ Please enter a prompt")
        elif not mai_endpoint or not mai_api_key:
            st.error("⚠️ Please configure MAI_ENDPOINT and MAI_API_KEY in your .env file")
        else:
            with st.spinner("Generating image... This may take a moment..."):
                try:
                    # Use MAI API for image generation
                    import requests
                    
                    # Parse image size
                    width, height = map(int, image_size.split('x'))
                    
                    # MAI API endpoint
                    mai_url = f"{mai_endpoint}/mai/v1/images/generations?api-version=preview"
                    
                    # Request headers
                    headers = {
                        "Content-Type": "application/json",
                        "api-key": mai_api_key
                    }
                    
                    # Request body
                    payload = {
                        "prompt": prompt,
                        "width": width,
                        "height": height,
                        "n": 1,
                        "model": selected_image_model
                    }
                    
                    # Make API call
                    response = requests.post(mai_url, headers=headers, json=payload)
                    response.raise_for_status()
                    
                    # Parse response
                    result = response.json()
                    image_base64 = result['data'][0]['b64_json']
                    generated_image = base64.b64decode(image_base64)
                    
                    # Display the image
                    st.success("✅ Image generated successfully!")
                    
                    # Create columns for display and download
                    img_col1, img_col2 = st.columns([2, 1])
                    
                    with img_col1:
                        st.image(generated_image, caption=f"Generated with {selected_image_model}", use_container_width=True)
                    
                    with img_col2:
                        # Save to temporary file for download
                        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{image_format}") as tmp_file:
                            tmp_file.write(generated_image)
                            tmp_file_path = tmp_file.name
                        
                        with open(tmp_file_path, "rb") as f:
                            st.download_button(
                                label="📥 Download Image",
                                data=f,
                                file_name=f"generated_image.{image_format}",
                                mime=f"image/{image_format}",
                                use_container_width=True
                            )
                    
                    # Clean up temporary file
                    os.unlink(tmp_file_path)
                    
                except Exception as e:
                    st.error(f"❌ Error generating image: {str(e)}")
                    st.info("Troubleshooting tips:")
                    st.markdown("""
                    - Verify your MAI_ENDPOINT and MAI_API_KEY are correct
                    - Ensure the MAI model is available in your resource
                    - Check that you have sufficient quota/credits
                    - Make sure the model name matches your deployment name
                    """)

# Tab 2: Chat with Model
with tab2:
    st.header("Chat with AI Model")
    st.markdown("Interact with Azure AI Foundry models for text generation and conversation")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    if not azure_openai_endpoint or not azure_openai_key:
                        st.error("⚠️ Please configure AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY in your .env file")
                    else:
                        # Use Azure OpenAI client directly with API key authentication
                        openai_client = AzureOpenAI(
                            api_key=azure_openai_key,
                            api_version="2024-12-01-preview",
                            azure_endpoint=azure_openai_endpoint
                        )
                        
                        # Generate response using chat completions
                        response = openai_client.chat.completions.create(
                            model=selected_text_model,
                            messages=[{"role": "user", "content": prompt}]
                        )
                        
                        response_text = response.choices[0].message.content
                        st.markdown(response_text)
                        
                        # Add assistant response to chat history
                        st.session_state.messages.append({"role": "assistant", "content": response_text})
                        
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.info("Verify your AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are correct")
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray; font-size: 0.8rem;'>
    Built with Azure AI Foundry • Streamlit • OpenAI
</div>
""", unsafe_allow_html=True)
