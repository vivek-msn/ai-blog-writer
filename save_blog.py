
import os
import re


def save_blog_to_file(topic: str, content: str) -> str:

    # Validate content
    if not content or not content.strip():
        raise ValueError("Blog content cannot be empty")

    # Create output directory
    output_dir = "generated_blogs"
    os.makedirs(output_dir, exist_ok=True)

    # Create a safe filename
    filename = re.sub(
        r"[^a-z0-9]+",
        "_",
        topic.lower()
    ).strip("_")

    if not filename:
        filename = "generated_blog"

    # Generate unique filename
    file_path = os.path.join(
        output_dir,
        f"{filename}.md"
    )

    counter = 2

    while os.path.exists(file_path):
        file_path = os.path.join(
            output_dir,
            f"{filename}_{counter}.md"
        )
        counter += 1

    # Save blog content
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    return file_path
