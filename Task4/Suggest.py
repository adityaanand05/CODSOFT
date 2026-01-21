import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


df = pd.read_csv('C:/Users/sahil/OneDrive/Desktop/CODSOFT/Task4/imdb_top_1000.csv')

df['Genre'] = df['Genre'].fillna('')
df['Director'] = df['Director'].fillna('')
df['Overview'] = df['Overview'].fillna('')

df['features'] = df['Genre'] + ' ' + df['Director']

cv = CountVectorizer()
count_matrix = cv.fit_transform(df['features'])

similarity = cosine_similarity(count_matrix)

def get_recommendations(movie_title, num_recommendations=5):
    movie_index = df[df['Series_Title'].str.contains(movie_title, case=False)].index
    
    if len(movie_index) == 0:
        return "Movie not found. Try another title."
    
    movie_index = movie_index[0]
    
    similar_movies = list(enumerate(similarity[movie_index]))
    
    similar_movies = sorted(similar_movies, key=lambda x: x[1], reverse=True)
    
    recommendations = similar_movies[1:num_recommendations+1]
    
    print(f"\nMovies similar to '{df.iloc[movie_index]['Series_Title']}':")
    print("-" * 40)
    
    for i, (index, score) in enumerate(recommendations, 1):
        movie = df.iloc[index]
        print(f"{i}. {movie['Series_Title']} ({movie['Released_Year']})")
        print(f"   Genre: {movie['Genre']}")
        print(f"   Director: {movie['Director']}")
        print(f"   Rating: {movie['IMDB_Rating']}")
        print(f"   Similarity: {score:.2%}")
        print()

def search_movies(keyword, num_results=5):
    results = df[df['Series_Title'].str.contains(keyword, case=False)]
    
    if len(results) == 0:
        return "No movies found."
    
    print(f"\nSearch results for '{keyword}':")
    print("-" * 40)
    
    for i, (_, movie) in enumerate(results.head(num_results).iterrows(), 1):
        print(f"{i}. {movie['Series_Title']} ({movie['Released_Year']})")
        print(f"   {movie['Genre']} | {movie['Director']} | Rating: {movie['IMDB_Rating']}")

def top_by_genre(genre, num_results=5):
    genre_movies = df[df['Genre'].str.contains(genre, case=False)]
    
    if len(genre_movies) == 0:
        return f"No {genre} movies found."
    
    top_movies = genre_movies.nlargest(num_results, 'IMDB_Rating')
    
    print(f"\nTop {genre} movies:")
    print("-" * 40)
    
    for i, (_, movie) in enumerate(top_movies.iterrows(), 1):
        print(f"{i}. {movie['Series_Title']} ({movie['Released_Year']})")
        print(f"   Director: {movie['Director']}")
        print(f"   Rating: {movie['IMDB_Rating']}")
        print()

if __name__ == "__main__":
    choice = input("Choose an option:\n1. Get recommendations\n2. Search movies\n3. Top movies by genre\nEnter (1/2/3): ")
    
    match choice:
        case '1':
            title = input("Enter a movie title for recommendations: ")
            number_of_recs = int(input("How many recommendations would you like? "))
            get_recommendations(title, number_of_recs)
        case '2':
            keyword = input("Enter a keyword to search movies: ")
            number_of_results = int(input("How many results would you like? "))
            search_movies(keyword, number_of_results)
        case '3':
            genre = input("Enter a genre to get top movies: ")
            number_of_results = int(input("How many top movies would you like? "))
            top_by_genre(genre, number_of_results)
        case _:
            print("Invalid choice. Exiting.")
            exit()