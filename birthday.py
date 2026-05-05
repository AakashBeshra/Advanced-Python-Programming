from datetime import date
a = date(2003,3,10)
b = date(2026,4,28)
print("No of days he lived: ", (b-a).total_seconds()/3600)