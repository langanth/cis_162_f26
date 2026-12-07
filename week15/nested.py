
artist = {}

artist['Streetlight Manifesto'] = {
    "Albums": ["Everything Goes Numb",
                "Keasbey Nights",
                "Somewhere in the Between", 
                "The Hands That Thieve"
            ],
    "Years Active": [2002, 2026],
    "Genre": ["Punk Rock", "Ska Punk"]
}

print(artist["Streetlight Manifesto"])
print(artist["Streetlight Manifesto"]["Years Active"])
check = artist.get("Lorna Shore", "NOT FOUND")
if isinstance(check, dict):
    print(check["Genre"])
print(artist["Lorna Shore"]["Genre"])