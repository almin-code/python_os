import platform

python_version = platform.python_version_tuple()

python_main_version = python_version[0]
python_main_version = int(python_main_version)

if python_main_version > 3:
    print("Ne koristite dobru verziju pythona")
else:
    print("Koristite dobru verziju pythona")