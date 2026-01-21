# -Problem-1873D---1D-Eraser
for _ in range(int(input())):
    n, m = map(int, input().split())
    _str = input().strip()
    count = 0
    count1 = 0
    cnt = 0
    for i in range(n):
        if _str[i] == "B":
            if count == 0:
                count = i+1
                cnt += 1
            else:
                tot = abs((count-1) - i)

                if tot >= m:
                    count = i+1
                    cnt += 1
    print(cnt)
