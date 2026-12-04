print("Hello")

# data types
# int,string,bool,float
name= "Hari"
no_of_days= 6
is_working= True

print(type(name))
print(name)
print(no_of_days)
print(type(is_working))

# data structure
# list,tuple,set,dict

env= ["dev","uat","prod"]

print(type(env))

info= {
    "name": "hari",
    "year" : 20.26,
    "env": ["dev", "uat", "prod"]

}

print(type(info))
print(info["env"])
print(info["name"])
print(info["year"])


#tuples

name_of_weeks = ("mon", "tue", "wed", "thu","fri", "sat","sun")

name_of_weeks[2]  #wed

print(name_of_weeks[2])

# sets

abc= {0,1,2,2,3,4,5,1,3,5,4,5,6,7,6,7,8,9,8,9}

print(abc)