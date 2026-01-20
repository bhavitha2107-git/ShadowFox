# You have a list of superheroes representing the Justice
#League. justice_league = ["Superman", "Batman", "Wonder
#Woman", "Flash", "Aquaman", "Green Lantern"] 


# Initial list
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]
print(justice_league)

# 1. Number of members
print(len(justice_league))

# 2. Add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print(justice_league)

# 3. Move Wonder Woman to the beginning
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print(justice_league)

# 4. Separate Aquaman and Flash by moving Superman between them
justice_league.remove("Superman")
flash_index = justice_league.index("Flash")
justice_league.insert(flash_index, "Superman")
print(justice_league)

# 5. Replace with new team
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print(justice_league)

# 6. Sort alphabetically
justice_league.sort()
print(justice_league)
