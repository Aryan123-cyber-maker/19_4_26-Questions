friends = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"]
}

def friend_search(start):
    visited = set() 
    def dfs(person):
        if person in visited:
            return
        print(person,end = " ")
        visited.add(person)
        for f in friends[person]:
            dfs(f)
    dfs(start)
friend_search("A")



