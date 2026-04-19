following = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["E"],
    "D": [],
    "E": []
}

def friend_search(start):
    visited = set()
    def dfs(person):
        if person in visited:
            return 
        print(person,end = " ")
        visited.add(person)
        for f in following[person]:
            dfs(f)
    dfs(start)

friend_search("A")

