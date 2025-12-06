# 1-mashq
my_tuple = ("apple", "banana", "ok")

natija = tuple(s[::-1] for s in my_tuple)

print(natija)


# 2-mashq
my_dict = {"a": "1", "b": "2"}

natija = {v: k for k, v in my_dict.items()}

print(natija)


# 3-mashq
animals = {"it": "vov", "mushuk": "miyov", "sigir": "muu"}

hayvon = input()

if hayvon in animals:
    print(animals[hayvon])
else:
    print("Bunday hayvon bazada yo‘q")
