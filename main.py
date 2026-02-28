

def two_sum(arr, n):

    for i in range(len(arr)):
        temp = n - arr[i]

        for j in range(i, len(arr)):
            if temp == arr[j]:
                return [i, j]



def two_sum_sorted(arr, n): 
    left, right = 0, len(arr) - 1

    while left < right:
        if arr[left] + arr[right] < n:
            left += 1
        elif arr[left] + arr[right] > n:
            right -= 1
        else:
            return [left, right]


def main():

    print(two_sum([2, 7,11, 15], 9))
    print(two_sum([-4, -3, 3, 9, 11], -1))
    print(two_sum_sorted([0, 1, 2, 3, 4, 5, 6, 7, 8], 13))
    print(two_sum_sorted([0, 1, 2, 3, 4, 5, 6, 7, 8], 5))
    


if __name__ == "__main__":
    main()



