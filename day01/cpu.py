# cpu= float(input("enter the CPU % : "))

# if cpu > 50:
#     print("CPU Overloaded")

# elif cpu < 20 and cpu > 50:
#     print("Send Notification")

# else:
#     print("CPU Normal")


# import psutil

# print(psutil.cpu_times())
# print(psutil.cpu_percent(interval=1))

# import psutil

# for i in range(5):
#     print(psutil.cpu_percent(interval=1))


# import psutil

# thresold = float(input("enter CPU % : "))

# for i in range(5):

#     if psutil.cpu_percent(interval=1) > thresold:
    
#         print("CPU is Unhealthy")


# reusable code

# import psutil

# cpu= psutil.cpu_percent(interval=1),
# memory= psutil.virtual_memory().percent,
# disk= psutil.disk_usage("/").percent

# system_info = {
#     "CPU": cpu,
#     "MEMORY": memory,
#     "DISK" : disk

# }

# print(system_info )


import psutil

def get_system_detail(): 
    cpu= psutil.cpu_percent(interval=1),
    memory= psutil.virtual_memory().percent,
    disk= psutil.disk_usage("/").percent

    system_info = {
        "CPU": cpu,
        "MEMORY": memory,
        "DISK" : disk
    }

    return system_info





