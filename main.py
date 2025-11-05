# print("good morning")
# Building a movie info finder
import requests
api_key = "b0028b93"
url = "  http://www.omdbapi.com/?i=tt3896198&apikey=b0028b93"

def fetch_movie(movie_title):
    file = {
        "t": movie_title,
        "api_key" : api_key

    }
    
    responce = requests.get(url,params=file)
    
    if responce.status_code != 200:
        print(f" {movie_title} cannot be found, pls type the correct movie name ")
        return None
    result = responce.json()
    information = {
        "Title": result["Title"],
        "Year" : result["Year"],
        "Genre" : result["Genre"],
        "Director" : result["Director"],
        "Plot summary" : result['Plot'],
        "Imdb rating" : result["imdbRating"]

    }
    # print(information)
    return information
    # print(information)
    # print(result["imdbRating"])
    # print(responce)
    
def run():
    print("Movie info finder")
    movie_title = input("enter your movie title: ")
    movie = fetch_movie(movie_title)
    if movie:
        # print(movie)
        print(f"The Title of the movie is {movie["Title"]}")
        print(f"Year is {movie["Year"]}")
        print(f"Genre is {movie["Genre"]}")
        print(f" Director: {movie["Director"]}")
        print(f" Plot summary: is {movie['Plot summary']}")
        print(f" Imdb rating : {movie["Imdb rating"]}")
    else:
        print("Sorry we cannot fetch the movie from the database...")

run()    