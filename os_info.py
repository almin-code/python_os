import psutil

cpu_usage = psutil.cpu_percent(interval=1)

cores = psutil.cpu_count(logical=False)
threds = psutil.cpu_count(logical=True)

current_process = psutil.Process()
num_threds = current_process.num_threads()



print(f"Total CPU usage: {cpu_usage:.2f}%")
print(f"Total cores usage: {cores}")
print(f"Total threads usage: {threds}")
print(f"Currently we using {num_threds} threads")