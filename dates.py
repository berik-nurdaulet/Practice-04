#1
from datetime import datetime, timedelta
cd = datetime.now()
print((cd - timedelta(days=5)).date())

#2
from datetime import datetime, timedelta
today = datetime.now()
yesterday = today - timedelta(days=1)
tomorrow = today + timedelta(days=1)
print(yesterday)
print(today)
print(tomorrow) 

#3
from datetime import datetime, timedelta
currently = datetime.now()
without_microsec = currently.date()
print(without_microsec)

#4
from datetime import datetime, timedelta
currently = datetime.now()
date2 = datetime(2026,2,28,0,0)
diff = date2 - currently
print(int(diff.total_seconds()))