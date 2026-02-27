def odd():
    lis = [1]
    def sum_odd():
        n = 1
        while n < 5:
            n = n + 2
            lis.append(n)
        return
    sum_odd()
    print('sum of odd number is',sum(lis))
    return
odd()
def even():
    lis = [2]
    def sum_even():
        n = 2
        while n < 4:
            n = n + 2
            lis.append(n)
        return
    sum_even()
    print('sum of even number is',sum(lis))
    return
even()