def cube(number):
    return number*number*number

def by3(number):
    if number %3==0:
        return cube(number)
    else:
        return False
print(by3(9))
print(by3(4))