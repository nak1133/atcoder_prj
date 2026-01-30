def main():
    N, Q = map(int, input().split())

    A = list(map(int, input().split()))

    cum_A = [0]
    sum = 0
    for a in A:
        sum += a
        cum_A.append(sum)

    print(cum_A)

    for _ in range(Q):
        query = list(map(int, input().split()))

        if query[0] == 1:
            x = query[1] - 1
            diff_1 = cum_A[x + 1] - cum_A[x]
            diff_2 = cum_A[x + 2] - cum_A[x + 1]
            cum_A[x + 1] = cum_A[x] + diff_2
            cum_A[x + 2] = cum_A[x + 1] + diff_1
        else:
            l, r = query[1], query[2]
            print(cum_A[r] - cum_A[l-1])
        
        print("-----------")



if __name__ == "__main__":
    main()
