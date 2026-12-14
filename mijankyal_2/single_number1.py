numbers=[45,17,19,45,18,19,17]
def single1(numbers):
    result=0
    for number in numbers:
        result=result^number
    return result
print (single1(numbers))
