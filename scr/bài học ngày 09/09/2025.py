# 1.Write python program:
# a)Convert two lists into a dictionary
def list_to_dict(keys,values):
    return dict(zip(keys, values))
list1 = ["name", "age", "city"]
list2 = ["Alice", 25, "Hanoi"]
ket_qua = list_to_dict(list1,list2)
print("Câu a - Kết quả sau khi chuyển là: ",ket_qua)
# b)Merge two Python dictionaries into one
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict1.update(dict2)
print("Câu b - Dictionary after merging: ",dict1)
# c)Print the value of key ‘history’ from the below dict
#    {‘id’:4, ’history’:’sample’, ’price’:73}
cau_c = {"id":4, "history":"sample", "price":73}
lay_ra = cau_c.get("history")
print("Câu c - The value of key ‘history’ from the below dict is: ",lay_ra)
# a)Initialize dictionary with default values
keys = ["id", "name", "age"]
default_value = "harry"
cau_a = {}
for key in keys:
    cau_a[key] = default_value
print(cau_a)
# b)Create a dictionary by extracting the keys from a given dictionary
cau_b = {"id":4, "history":"sample", "price":73}
keys = ["id","price"]
new_dict = {}
for key in keys:
    if key in cau_b:
        new_dict[key] = cau_b[key]
print("Danh sách mới sau khi đã lấy phần tử trích xuất là: ",new_dict)
# c)Delete a list of keys from a dictionary
cau_c = {"id":4, "history":"sample", "price":73}
xoa_key = ["id","history","price"]
for key in xoa_key:
    if key in cau_c:
        del cau_c[key]
print("Dictionary sau khi xóa keys là: ",cau_c)
# d)Check if a value exists in a dictionary
cau_d = {"id":4, "history":"sample", "price":73}
muon_kiem_tra = ["sample"]
for value in muon_kiem_tra:
    if value in cau_d.values():
        print(f"Value {muon_kiem_tra} đó có tồn tại trong dictionary")
    else:
        print(f"Value {muon_kiem_tra} đó không tồn tại trong dictionary")
# e)Rename key of a dictionary
cau_e = {"id":4, "history":"sample", "price":73}
cau_e["ID"] = cau_e.pop("id")
print("Dictionary sau khi đổi tên là: ",cau_e)
# f)Get the key of a minimum value from the following dictionary
#   {‘a’:4, ’b’:18, ’c’:73}
cau_f = {"a":4, "b" :18, "c":73}
min_key = None
min_value = None
for key, value in cau_f.items():
    if min_key is None or value < min_value:
        min_key = key
        min_value = value
print("Key nhỏ nhất là: ",min_key)
# a)Change value of a key in a nested dictionary
cau_a_phia_duoi = {
    "person1":
        {"name": "Alice", "age": 25},
    "person2":
        {"name": "Bob", "age": 30}
}
cau_a_phia_duoi["person1"]["age"] = 28
cau_a_phia_duoi["person2"]["name"] = "Danniel"
print(cau_a_phia_duoi)
# 2.Write a Python program that counts the number of times characters appear in a text paragraph and its appearing positions.
text = "hello world"

counts = {}
positions = {}
for i in range(len(text)):
    char = text[i]   # lấy ký tự tại vị trí i
    # đếm số lần xuất hiện
    if char not in counts:
        counts[char] = 1
        positions[char] = [i]   # lưu danh sách vị trí
    else:
        counts[char] += 1
        positions[char].append(i)
for char in counts:
    print(f"'{char}' xuất hiện {counts[char]} lần, tại các vị trí {positions[char]}")
# 3.Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
N = 20  # ví dụ cho N = 20
prime_dict = {}
index = 1
for num in range(2, N):
    if is_prime(num):
        prime_dict[index] = num
        index += 1
print("Dictionary các số nguyên tố nhỏ hơn", N, "là:")
print(prime_dict)