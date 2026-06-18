"""
Azure AI Foundry Demo Project
A simple demo showing how to use Azure AI Foundry Models with Python
"""

import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load environment variables from .env file
load_dotenv()


def main():
    """Main demo function to interact with Azure AI Foundry models"""
    
    # Get Azure OpenAI endpoint from environment variable
    azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    azure_openai_key = os.getenv("AZURE_OPENAI_API_KEY")
    
    if not azure_openai_endpoint:
        print("Error: AZURE_OPENAI_ENDPOINT environment variable is not set.")
        print("Please set it in your .env file or environment variables.")
        return
    
    if not azure_openai_key:
        print("Error: AZURE_OPENAI_API_KEY environment variable is not set.")
        print("Please set it in your .env file or environment variables.")
        return
    
    # Get model deployment name (optional, defaults to gpt-4o-mini)
    model_name = os.getenv("MODEL_DEPLOYMENT_NAME", "gpt-4o-mini")
    
    print(f"Connecting to Azure OpenAI at: {azure_openai_endpoint}")
    print(f"Using model: {model_name}")
    print("-" * 50)
    
    try:
        # Use Azure OpenAI client directly with API key authentication
        client = AzureOpenAI(
            api_key=azure_openai_key,
            api_version="2024-12-01-preview",
            azure_endpoint=azure_openai_endpoint
        )
        
        # Example 1: Simple text completion
        print("\n=== Example 1: Simple Question ===")
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": "What is the capital of France? Please keep it brief."}]
        )
        print(f"Response: {response.choices[0].message.content}")
        
        # Example 2: Creative writing
        print("\n=== Example 2: Creative Writing ===")
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": "Write a haiku about programming in Python."}]
        )
        print(f"Response:\n{response.choices[0].message.content}")
        
        # Example 3: Code generation
        print("\n=== Example 3: Code Generation ===")
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": "Write a Python function to calculate the factorial of a number."}]
        )
        print(f"Response:\n{response.choices[0].message.content}")
        
        # Example 4: Summarization
        print("\n=== Example 4: Text Summarization ===")
        long_text = """
        Artificial Intelligence (AI) is a branch of computer science that aims to create 
        intelligent machines that can perform tasks that typically require human intelligence. 
        These tasks include learning, reasoning, problem-solving, perception, and language understanding. 
        AI has applications in various fields such as healthcare, finance, transportation, and entertainment.
        Machine learning, a subset of AI, enables systems to learn and improve from experience without 
        being explicitly programmed. Deep learning, a further subset, uses neural networks with 
        multiple layers to analyze various factors of data.
        """
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": f"Summarize this text in one sentence: {long_text}"}]
        )
        print(f"Response: {response.choices[0].message.content}")
        
        print("\n" + "=" * 50)
        print("Demo completed successfully!")
        
    except Exception as e:
        print(f"\nError occurred: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Verify your AZURE_OPENAI_ENDPOINT is correct")
        print("2. Verify your AZURE_OPENAI_API_KEY is correct")
        print("3. Check that the model deployment name exists in your project")


if __name__ == "__main__":
    main()
