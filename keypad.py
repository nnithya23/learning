num_pd = ((1, 2, 3),
          (4, 5, 6),
          (6, 7, 8),
          ("*", 0, "#"))

for row in num_pd:
    for num in row:
        print(num, end=" ")
    print()
