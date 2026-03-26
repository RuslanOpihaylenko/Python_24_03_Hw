#1
def GetNumbers(list):
    parne = []
    neparne = []
    for i in list:
        if(i%2==0):
            parne.append(i)
        elif(i%2!=0):
            neparne.append(i)
    return parne, neparne
list1 = [1,2,3,4,5,6,7,8,9,10]
result = GetNumbers(list1)
print(result)
#2
def factorial_iter(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
def factorial_rec(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_rec(n - 1)

print(factorial_iter(5))
print(factorial_rec(5))
#3
def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("level"))  
print(is_palindrome("hello"))  
#4
def square_list(n):
    result = []
    for i in range(1, n + 1):
        result.append(i * i)
    return result

print(square_list(5))
#5
def most_frequent(lst):
    max_count = 0
    result = None

    for item in lst:
        count = lst.count(item)
        if count > max_count:
            max_count = count
            result = item

    return result

print(most_frequent([1, 2, 2, 3, 3, 3, 4]))