from datetime import datetime 

# => Get current date and time

getdatetime = datetime.now()

print("Current date and time = ",getdatetime) #  2026-12-23 16:07:02.278121
print("Year = ",getdatetime.year) # 2026
print("Month = ",getdatetime.month) # 12
print("Day = ",getdatetime.day) # 23
print("Hour = ",getdatetime.hour) # 16
print("Minute = ",getdatetime.minute) # 10
print("Second = ",getdatetime.second) # 57 


# => Create a specific datetime 
setdatetime = datetime(2000,5,25,13,30,45)
print("My Birthday = ",setdatetime) # My Birthday =  2000-05-25 13:30:45



# => strftime , Formating Date time
getnow = datetime.now()
formatdatetime = getnow.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted date Time = ", formatdatetime) # Formatted date Time =  2026-12-23 16:15:31


# => strptime() , Convert a string to datetime

strdate = "2026-12-23 16:15:31"
converteddate = datetime.strptime(strdate,"%Y-%m-%d %H:%M:%S")
print("Converted datetime = ",converteddate) # Converted datetime = 2026-12-23 16:15:31
