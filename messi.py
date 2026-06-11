import random
keys="&()!&E()&!()R&/(&)(R^T%($#@!~}{][?><:;+=-_|\*"
keylong=int(input ("Parola uzunluğunu giriniz: "))
password=""
for i in range (keylong) :
    password+=random.choice(keys)
print("Oluşturulan parola: ",password)
