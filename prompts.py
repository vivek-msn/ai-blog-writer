def create_blog_prompt(
        topic:str,
        keywords:str,
        tone: str,
        word_count: int
) -> str:

    prompt = f"""
    You are an expert SEO content writer.

    Your task is to write a high-quality, SEO-friendly blog article.

    Blog Topic: {topic}
    Primary and Target Keywords: {keywords}
    Writing Tone: {tone}
    Desired Word Count: {word_count}

    SEO REQUIREMENTS:

    1. Create an engaging SEO-friendly blog title.
    2. Write a meta description of 150-160 characters.
    3. Naturally include the primary keyword in the introduction.
    4. Use relevant secondary keywords naturally.
    5. Create a logical heading structure using H1, H2 and H3.
    6. Avoid keyword stuffing.
    7. Write useful and informative content.
    8. Include practical examples wherever relevant.
    9. Add an FAQ section with 4-5 relevant questions.
    10. Write a meaningful conclusion.

    OUTPUT STRUCTURE:

    # Blog Title

    **Meta Description:** Write meta description here.

    **Primary Keyword:** Mention primary keyword.

    **Secondary Keywords:** Mention related keywords.

    ## Introduction

    ## Main Content

    Use relevant H2 and H3 headings.

    ## Frequently Asked Questions

    ## Conclusion

    IMPORTANT:
    - Use simple and readable English.
    - Maintain the requested writing tone.
    - Avoid unnecessary repetition.
    - Keep the content useful for readers.
    - Aim for the requested word count.

    Generate the complete SEO-friendly blog article.
    """

    return prompt