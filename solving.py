# reading input data
nr_clients_monday = int(input("how many clients on Monday: " ))
nr_clients_tuesday = int(input("how many clients on Tuesday: " ))
nr_clients_wednesday = int(input("how many clients on Wednesday: " ))
nr_clients_thursday = int(input("how many clients on Thursday: " ))
nr_clients_friday = int(input("how many clients on Friday: " ))
nr_clients_saturday = int(input("how many clients on Saturday: " ))
nr_clients_sunday = int(input("how many clients on Sunday: " ))

# sums calculus
total_clients_working_days = nr_clients_monday + nr_clients_tuesday + nr_clients_wednesday + nr_clients_thursday + nr_clients_friday # Total clients for working days from Monday to Friday
total_clients_weekend = nr_clients_saturday + nr_clients_sunday
total_clients_all_week = total_clients_working_days + total_clients_weekend

# display the results
print(f"Total clients from all week:{total_clients_all_week }")
print(f"Total clients from Monday tp Friday:{total_clients_working_days}")
print(f"Total clients from ẃeekend: {total_clients_weekend}")
 
# determine what day from weekend have more clients
if nr_clients_sunday > nr_clients_saturday:
    print("More clients Sunday than Saturday")
else:
    print("More clients or equal number Saturday than Sunday")

# determine if the work days have more clients than weekend days
if total_clients_working_days > total_clients_weekend:
    print("More clients in working days than in weekend")
else:
    print("More clients or a equal number in weekend than working days")

# test if exists day from weekend that have more than 100 clients
if nr_clients_saturday > 100 and nr_clients_sunday > 100:
    print("Both days of the weekend had more than 100 customers")
elif nr_clients_saturday > 100 or nr_clients_sunday > 100:
    print("Just one weekend day had more than 100 customers")
else:
    print("No weekend day had more than 100 customers")


      

