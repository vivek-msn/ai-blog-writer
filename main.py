from blog_writer import generate_blog_content
from prompts import create_blog_prompt

def main():

    prompt = create_blog_prompt(
        topic="Artificial Intelligence",
        keywords="AI, Machine Learning, Automation",
        tone="Professional",
        word_count=800
    )

    try:
        result = generate_blog_content(prompt)

        print("\n-- Gemini Response ---\n")
        print(result)

    except Exception as error:
        print(f"Error: {error}")

if __name__ == "__main__":
    main()