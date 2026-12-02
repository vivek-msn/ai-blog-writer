# AI Blog Writer ✍️

An AI-powered blog writing application built using Python, Google Gemini API, and Streamlit.

Generate SEO-friendly blog articles by providing a topic, target keywords, writing tone, and desired word count.

## Features

- AI-powered blog generation using Google Gemini
- Custom prompt engineering
- SEO-friendly titles and meta descriptions
- Primary and secondary keyword optimization
- Structured blog content with headings
- Automatic FAQ generation
- Multiple writing tones
- Customizable word count
- Save generated blogs as Markdown files
- Download generated blogs

## Tech Stack

- Python
- Google Gemini API
- Google GenAI SDK
- Streamlit
- python-dotenv

## Project Structure

```text
ai-blog-writer/
├── generated_blogs/
├── main.py
├── blog_writer.py
├── prompts.py
├── save_blog.py
├── .env.example
├── .gitignore
└── requirements.txt
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-blog-writer
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the environment (Git Bash):

```bash
source venv/Scripts/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_gemini_model_name
```

Replace the placeholders with your own configuration.

Never commit your `.env` file or expose your API key publicly.

## Run the Application

```bash
python -m streamlit run main.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## How to Use

1. Enter your blog topic.
2. Provide target keywords.
3. Select a writing tone.
4. Choose the desired word count.
5. Click Generate Blog.
6. Preview and download your generated article.

Generated Markdown files are stored in the `generated_blogs/` directory.

## Future Improvements

- Blog generation history
- Advanced SEO analysis
- Blog editing functionality
- Automated content evaluation
- Cloud deployment

## License

This project is created for learning and portfolio purposes.