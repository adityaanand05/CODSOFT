# CODSOFT - AI Tasks

A collection of practical AI and machine learning projects developed as part of the CODSOFT internship program. This repository contains multiple intelligent applications demonstrating core concepts in NLP, computer vision, and data science.

## 📁 Project Structure

The repository is organized into the following tasks:

```
CODSOFT/
├── Task1/       - AI-powered Personal Assistant (Hydra)
├── Task4/       - Movie Recommendation System
├── Task5/       - Face Recognition & Verification
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🚀 Projects Overview

### Task 1: Hydra - AI Personal Assistant

**Description:** An intelligent conversational AI assistant that responds to user queries using natural language processing.

**Features:**
- **Joke Generation** - Generate random jokes on demand
- **Wikipedia Integration** - Get quick information about any topic
- **Capital Lookup** - Find capitals of countries
- **Conversational Responses** - Predefined intelligent responses for common queries
- **Interactive Dialogue** - Maintains a continuous conversation loop

**Technology Stack:**
- Python 3
- `pyjokes` - Joke generation
- `wikipedia-api` - Information retrieval
- `country_capitals` - Geographic data

**Usage:**
```bash
python Task1/hydra.py
```

**Supported Commands:**
- Type `joke` - Get a random joke
- Type `who is [person]` or `what is [topic]` - Get information from Wikipedia
- Type `capital of [country]` - Get the capital of a country
- Type `exit`, `quit`, or `stop` - Exit the program

---

### Task 4: Movie Recommendation System

**Description:** A content-based movie recommendation engine that analyzes IMDB's top 1000 movies and suggests similar films based on genre and director.

**Features:**
- **Movie Recommendations** - Get similar movies based on a movie title
- **Movie Search** - Search movies by title keywords
- **Genre-Based Discovery** - Find top-rated movies by genre
- **Similarity Scoring** - Uses cosine similarity to rank recommendations

**Technology Stack:**
- Python 3
- `pandas` - Data manipulation
- `scikit-learn` - Machine learning (CountVectorizer, cosine_similarity)
- CSV dataset (IMDB Top 1000)

**Dataset:**
- File: `Task4/imdb_top_1000.csv`
- Contains information about the top 1000 movies on IMDB including title, year, genre, director, and rating

**Usage:**
```bash
python Task4/Suggest.py
```

**Features Menu:**
1. **Get Recommendations** - Enter a movie title and get similar movies
2. **Search Movies** - Search for movies by keyword
3. **Top Movies by Genre** - Discover top-rated movies in a specific genre

**Example:**
```
Choose an option:
1. Get recommendations
2. Search movies
3. Top movies by genre
Enter (1/2/3): 1
Enter a movie title for recommendations: Inception
How many recommendations would you like? 5
```

---

### Task 5: Face Recognition & Verification

**Description:** A facial recognition system that verifies whether two images contain the same person using advanced deep learning models.

**Features:**
- **Face Verification** - Compare two face images and determine if they belong to the same person
- **Deep Learning Model** - Uses ArcFace model for accurate face embeddings
- **High Accuracy** - Leverages state-of-the-art deep face recognition technology

**Technology Stack:**
- Python 3
- `deepface` - Face recognition library
- Pre-trained ArcFace model for face embeddings

**Usage:**
```bash
python Task5/facerecognition.py
```

**Instructions:**
1. Run the script
2. Enter the path to the first image when prompted
3. Enter the path to the second image when prompted
4. The program will return whether the faces belong to the same person

**Example:**
```
Enter the path of the first image: /path/to/image1.jpg
Enter the path of the second image: /path/to/image2.jpg
Are the two faces of the same person?: True
```

---

## 📋 Requirements

All dependencies are listed in `requirements.txt`:

```
pyjokes
wikipedia
deepface
numpy
pandas
scikit-learn
```

## ⚙️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/adityaanand05/CODSOFT.git
   cd CODSOFT
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install individually:
   ```bash
   pip install pyjokes wikipedia deepface numpy pandas scikit-learn
   ```

3. **Run any project:**
   ```bash
   python Task1/hydra.py       # Personal Assistant
   python Task4/Suggest.py     # Movie Recommendation
   python Task5/facerecognition.py  # Face Recognition
   ```

---

## 🔧 System Requirements

- **Python:** 3.8 or higher
- **RAM:** Minimum 2GB (recommended 4GB+)
- **Storage:** ~100MB for dependencies
- **OS:** Windows, macOS, or Linux

---

## 📝 Notes

- The Movie Recommendation System uses the IMDB Top 1000 dataset. Ensure the CSV file path is correctly set.
- Face Recognition requires clear, frontal face images for best results.
- The Personal Assistant requires an internet connection for Wikipedia queries.

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Aditya Anand** - CODSOFT Intern

---

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve these projects.

---

## 📚 Learning Outcomes

This repository demonstrates:
- Natural Language Processing (NLP) and conversational AI
- Machine Learning for content-based recommendations
- Deep Learning for computer vision (face recognition)
- Data manipulation and analysis with pandas
- Integration of external APIs and pre-trained models
