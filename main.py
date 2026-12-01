from blog_writer import generate_blog_content

def main():

    prompt = "Explain the benefits of Artificial Intelligence in simple English."

    try:
        result = generate_blog_content(prompt)

        print("\n-- Gemini Response ---\n")
        print(result)

    except Exception as error:
        print(f"Error: {error}")

if __name__ == "__main__":
    main()