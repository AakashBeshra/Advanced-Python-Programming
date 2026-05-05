from datetime import datetime
import pytz
a = pytz.timezsone("Asia/Kolkata")
b = datetime.now(a)
print(b)
for i in pytz.all_timezones:
    print(i)