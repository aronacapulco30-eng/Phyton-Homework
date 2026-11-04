lesson1 = 120
lesson2 = 85
lesson3 = 150
lesson4 = 110

total = lesson1 + lesson2 + lesson3 + lesson4 
average = total/5

print("Total points: " ,total, "pts")
print("Average per field: ",average, "pts")

price_per_pts = 15
earnings = total* price_per_pts
print("Total earnings     : Pts ", earnings)

bags =total // 25
leftover =total % 25

print("Full Points Earnt: ",)
print("Leftover grain :",leftover,"kg")

last_year =  500
print("Better than last year? :", total > last_year)
print("Same as last year?      :", total == last_year)
print("At least as good?       :", total >= last_year)

total += 30
print("After bonus points:", total,"kg")

total -= 15
print("After points reserve:",total,"kg")


bags = total // 25
print("Final points packed  :", bags)