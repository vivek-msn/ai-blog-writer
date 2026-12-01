from blog_writer import generate_blog_content
from prompts import create_blog_prompt
from save_blog import save_blog_to_file


def main():

    print("\n==== AI BLOG WRITER ====\n")

    # Collect user inputs
    topic = input("Enter blog topic: ")
    keyword = input("Enter target keywords: ")
    tone = input("Enter writing tone: ")

    word_count_input = input("Enter desired word count: ")

    try:
        word_count = int(word_count_input)

        if not topic.strip():
            raise ValueError("Blog topic cannot be empty")

        if word_count < 100 or word_count >3000:
            raise ValueError("Word count must be between 100 and 3000")
        
        # Create dynamic prompt
        prompt = create_blog_prompt(
            topic=topic,
            keywords=keyword,
            tone=tone,
            word_count=word_count
        )

        print("\nGenerating your blog... Please wait.\n")

        # Generate blog using Gemini
        blog = generate_blog_content(prompt)

        # Display generated blog
        print("\n-- GENERATED BLOG ---\n")
        print(blog)

        # Save generated blog
        file_path = save_blog_to_file(topic, blog)

        print("\n===== BLOG SAVED SUCCESSFULLY =====")
        print(f"File Location: {file_path}")

    except ValueError as error:
        print(f"Input Error: {error}")

    except Exception as error:
        print(f"Error: {error}")

if __name__ == "__main__":
    main()