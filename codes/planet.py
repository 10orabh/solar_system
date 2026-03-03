class Planet:
    def __init__(self,name,planet_type,star):
        for item in (name,planet_type,star):
            if not isinstance(item,str):
               raise TypeError("name, planet type, and star must be strings")
            elif not(item):
                raise ValueError('name, planet_type, and star must be non-empty strings') 
        self.name = name
        self.planet_type = planet_type
        self.star = star

    def orbit(self):
        return f'{self.name} is orbiting around {self.star}...'

p1 = Planet("Earth","terrestrial","Sun")
print(p1.orbit())
