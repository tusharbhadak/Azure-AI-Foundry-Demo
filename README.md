# Azure AI Foundry Demo Project

A Python demo project demonstrating how to use Azure AI Foundry Models with the Azure AI Projects SDK. Includes both a CLI demo and a GUI dashboard for text-to-image generation.

## Prerequisites

- Python 3.9 or later
- An Azure subscription
- A project in Azure AI Foundry
- MAI (Microsoft Azure AI) resource with image generation model deployed
- Appropriate role assignments in Azure AI Foundry

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy the example environment file and configure it:

```bash
cp .env.example .env
```

Edit the `.env` file and set your configuration:

```
# Azure AI Foundry Project Configuration
FOUNDRY_PROJECT_ENDPOINT=https://your-resource-name.ai.azure.com/api/projects/your-project-name
FOUNDRY_PROJECT_API_KEY=your_foundry_project_api_key_here
MODEL_DEPLOYMENT_NAME=gpt-4o-mini

# MAI (Microsoft Azure AI) Configuration for Image Generation
# MAI uses a different endpoint format than Azure OpenAI
MAI_ENDPOINT=https://your-resource-name.services.ai.azure.com
MAI_API_KEY=your_mai_api_key_here

# Image generation model deployment name
IMAGE_MODEL_DEPLOYMENT_NAME=MAI-Image-2.5
```

**To find your endpoints and keys:**
- **Foundry Project Endpoint**: Go to [Azure AI Foundry portal](https://ai.azure.com) → Navigate to your project → Copy project endpoint
- **Foundry Project API Key**: Go to [Azure AI Foundry portal](https://ai.azure.com) → Navigate to your project → Keys & Endpoint → Copy key
- **MAI Endpoint**: Format is `https://<resource-name>.services.ai.azure.com` (same resource name as your Foundry project)
- **MAI API Key**: Usually the same as your Foundry Project API Key

## Usage

### Option 1: CLI Demo

Run the command-line demo script:

```bash
python demo.py
```

The demo includes four examples:
1. **Simple Question** - Basic Q&A with the model
2. **Creative Writing** - Generating a haiku about Python programming
3. **Code Generation** - Writing a Python function for factorial calculation
4. **Text Summarization** - Summarizing a long text into one sentence

### Option 2: GUI Dashboard

Launch the Streamlit dashboard:

```bash
streamlit run dashboard.py
```

The dashboard includes:
- **Text to Image Generation**: Generate images from text descriptions with customizable settings
- **Chat with Model**: Interactive chat interface with AI models
- **Model Selection**: Choose from different text and image generation models
- **Configuration Panel**: Adjust image size, quality, and format

## Dashboard Features

### Text to Image Generation
- Enter detailed text prompts to generate images
- Select from multiple image generation models (gpt-image-1, gpt-image-1.5)
- Customize image size (1024x1024, 1792x1024, 1024x1792)
- Choose quality settings (standard, high)
- Select output format (PNG, JPEG)
- Download generated images directly

### Chat with Model
- Interactive chat interface with AI models
- Select from multiple text models (gpt-4o-mini, gpt-4o, gpt-4-turbo, gpt-35-turbo)
- Conversation history maintained during session
- Clear chat history option

## Project Structure

```
.
├── demo.py              # CLI demo script
├── dashboard.py         # Streamlit GUI dashboard
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variables
├── .env                 # Your actual environment variables (not committed)
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Dependencies

- `azure-ai-projects>=2.0.0` - Azure AI Projects client library
- `azure-identity` - Azure authentication library
- `python-dotenv` - Environment variable management
- `streamlit` - GUI framework for the dashboard
- `openai` - OpenAI SDK for image generation
- `pillow` - Image processing library

## Troubleshooting

### Authentication Error
If you encounter authentication errors:
- Verify your FOUNDRY_PROJECT_API_KEY is correct
- Verify your AZURE_OPENAI_API_KEY is correct
- Check that your API keys are valid and not expired
- Ensure you have the appropriate role assignments in Azure AI Foundry

### Project Endpoint Error
If the project endpoint is incorrect:
- Verify the endpoint format: `https://resource_name.ai.azure.com/api/projects/project_name`
- Check that the project exists in your Azure AI Foundry workspace

### Model Not Found
If the model deployment name is incorrect:
- Verify the model deployment name in your Azure AI Foundry project
- Check that the model is deployed and available

### Image Generation Errors
If image generation fails:
- Verify your MAI_ENDPOINT and MAI_API_KEY are correct
- Ensure the MAI model (MAI-Image-2.5) is available in your resource
- Check that you have sufficient quota/credits
- Make sure the model name matches your deployment name exactly

### Dashboard Not Loading
If the Streamlit dashboard has issues:
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that Streamlit is running: `streamlit --version`
- Try clearing the Streamlit cache: `rm -rf .streamlit`

## Resources

- [Azure AI Foundry Documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)
- [Azure AI Projects Python SDK](https://pypi.org/project/azure-ai-projects/)
- [Quickstart Guide](https://learn.microsoft.com/en-us/azure/ai-foundry/quickstarts/get-started-code)
- [Image Generation Guide](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/dall-e)
- [Streamlit Documentation](https://docs.streamlit.io/)

## License

This is a demo project for educational purposes.
