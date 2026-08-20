from collections import defaultdict, Counter

# creating
default = 'Nm'
d = {"name": "Nilesh", "age": 29}
d.setdefault("city", "Navi Mumbai")

d1 = dict(name="Nilesh", age=29)
d2 = dict([("a",1), ("b",2)])
d3 = dict(zip(["a","b"], [1,2]))
d4 = dict.fromkeys(["a", "b"], 0)
# print(d)
# print(d1)
# print(d2)
# print(d3)
# print(d4)

# print(d["name"])
# print(d.get("age"))
# print(d.get("city", default))

# print(d.keys())
# print(d.values())
# print(d.items())
# print(d.get('city', default))
# print(d.pop('name'))
# d.pop("a", None) 
# print(d.popitem())
# print(d)
# d.update({"State": "Maharashtra"})
# print(d)
# print("name" in d)
# print("Nilesh" in d.values())

# for k,v in d.items():
#     print(k,v)

# for k in d:
#     print(d[k])

# for v in d.values():
#     print(v)

# h = {"a": 1}
# # ks = h.keys()
# h["b"] = 2
# # print(list(ks))

# merge = {**h, **d}
# print(merge)

# scores = {"bob": 3, "amy": 9, "cal": 5}
# print(sorted(scores.items(), key=lambda kv: kv[1], reverse=True)[0])

# dd = defaultdict(list)
# print(dd)
# dd['X'].append(1)
# print(dd)
# print(Counter("mississippi").most_common(3))

# n = {"u": {"p": {"city": "Pune"}}}
# print(n.get("u").get("p").get("city", "?"))

