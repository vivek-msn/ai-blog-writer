def create_blog_prompt(
        topic:str,
        keywords:str,
        tone: str,
        word_count: int
) -> str:

    prompt = f"""
    You are an experienced professional blog writer.

    Your task is to write a high-quality blog article.

    Blog Topic: {topic}

    Target Keywords: {keywords}

    Writing Tone: {tone}

    Desired Word Count: {word_count}

    Instructions:

    1. Create an engaging and relevant blog title.
    2. Write an interesting introduction.
    3. Divide the blog into meaningful headings.
    4. Explain concepts clearly with relevant examples.
    5. Naturally include the target keywords.
    6. Write a useful conclusion.
    7. Use simple and readable English.
    8. Avoid unnecessary repetition.

    Output Structure:

    # Blog Title

    ## Introduction

    ## Main Content

    ## Conclusion

    Generate the complete blog article.
    """

    return prompt