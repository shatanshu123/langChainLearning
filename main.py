from dotenv import load_dotenv
import os
load_dotenv()

def main():
    print("Hello from langchainlearning!")
    print(os.environ.get("HUGGINGFACE_API_KEY"))


if __name__ == "__main__":
    main()
