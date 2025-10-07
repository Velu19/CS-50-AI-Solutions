import csv
import sys
from collections import deque
from typing import final

from util import Node, StackFrontier, QueueFrontier

# Maps names to a set of corresponding person_ids
names = {}

# Maps person_ids to a dictionary of: name, birth, movies (a set of movie_ids)
people = {}

# Maps movie_ids to a dictionary of: title, year, stars (a set of person_ids)
movies = {}


def load_data(directory):
    """
    Load data from CSV files into memory.
    """
    # Load people
    with open(f"{directory}/people.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            people[row["id"]] = {
                "name": row["name"],
                "birth": row["birth"],
                "movies": set()
            }
            if row["name"].lower() not in names:
                names[row["name"].lower()] = {row["id"]}
            else:
                names[row["name"].lower()].add(row["id"])

    # Load movies
    with open(f"{directory}/movies.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies[row["id"]] = {
                "title": row["title"],
                "year": row["year"],
                "stars": set()
            }

    # Load stars
    with open(f"{directory}/stars.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                people[row["person_id"]]["movies"].add(row["movie_id"])
                movies[row["movie_id"]]["stars"].add(row["person_id"])
            except KeyError:
                pass


def main():
    if len(sys.argv) > 2:
        sys.exit("Usage: python degrees.py [directory]")
    directory = sys.argv[1] if len(sys.argv) == 2 else "large"

    # Load data from files into memory
    print("Loading data...")
    load_data(directory)
    print("Data loaded.")

    # Fix the source as Johnny Depp
    source = person_id_for_name("Will Smith")
    if source is None:
        sys.exit("Johnny Depp not found in dataset.")

    # Path to your CSV file
    csv_path = r"E:\CS 50 AI\1. Search\Degree game\large\people.csv"

    # Open and read the CSV
    with open(csv_path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            target_name = row["name"]

            # Skip if target is Johnny Depp himself
            if target_name.lower() == "will smith".lower():
                continue

            target = row["id"]
            if target is None:
                print(f"Target {target_name} not found in dataset.")
                continue

            path = shortest_path(source, target)

            if path is None:
                print(f"{target_name}: Not connected.")
            else:
                degrees = len(path)
                if(degrees > 5):
                    print(f"{target_name}: {degrees} degrees of separation.")
                    path = [(None, source)] + path
                    for i in range(degrees):
                        person1 = people[path[i][1]]["name"]
                        person2 = people[path[i + 1][1]]["name"]
                        movie = movies[path[i + 1][0]]["title"]
                        print(f"   {i + 1}: {person1} and {person2} starred in {movie}")
                else:
                    print(f"{target_name}: {degrees} degrees of separation.")

#Using DFS approach to solve the problems helps here.
#but the most optimal one here is BFS. which I will implement Later.
def shortest_path(source, target):
    """
    Returns the shortest list of (movie_id, person_id) pairs
    that connect the source to the target.

    If no possible path, returns None.
    """

    # If the source actor and target actor are the same,
    # no path is needed, return None
    if source == target :
        return None


    # List of already explored actors (to avoid revisiting)
    explored_stars = []

    start = Node(state=source, parent=None, action=None)
    frontier = QueueFrontier()
    frontier.add(start)


    while True:
        if frontier.empty():
            return None

        node = frontier.remove()

        if node.state == target:
            #Create Pathlist Later.
            finalPath = []
            while node.parent is not None:
                finalPath.append((node.action, node.state))
                node = node.parent

            finalPath.reverse()
            return finalPath

        explored_stars.append(node.state)

        neighbours = neighbors_for_person(source)


        for (movie , star ) in neighbours:
            if star not in explored_stars:
                child = Node(state=star, parent=node, action=movie)
                frontier.add(child)




def person_id_for_name(name):
    """
    Returns the IMDB id for a person's name,
    resolving ambiguities as needed.
    """
    person_ids = list(names.get(name.lower(), set()))
    if len(person_ids) == 0:
        return None
    elif len(person_ids) > 1:
        print(f"Which '{name}'?")
        for person_id in person_ids:
            person = people[person_id]
            name = person["name"]
            birth = person["birth"]
            print(f"ID: {person_id}, Name: {name}, Birth: {birth}")
        try:
            person_id = input("Intended Person ID: ")
            if person_id in person_ids:
                return person_id
        except ValueError:
            pass
        return None
    else:
        return person_ids[0]


def neighbors_for_person(person_id):
    """
    Returns (movie_id, person_id) pairs for people
    who starred with a given person.
    """
    movie_ids = people[person_id]["movies"]
    neighbors = set()
    for movie_id in movie_ids:
        for person_id in movies[movie_id]["stars"]:
            neighbors.add((movie_id, person_id))
    return neighbors


if __name__ == "__main__":
    main()
