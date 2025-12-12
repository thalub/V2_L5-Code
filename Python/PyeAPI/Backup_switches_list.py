
import yaml
import pyeapi
import os

# Load eAPI configuration
pyeapi.load_config('eapi.conf')

# Load switches from YAML file
with open('switches.yml', 'r') as file:
    data = yaml.safe_load(file)

switches = data['switches']

# Ensure backup directory exists
directory = "configs_new"
os.makedirs(directory, exist_ok=True)

# Backup configs
for switch in switches:
    print(f"Backing up {switch}")
    connect = pyeapi.connect_to(switch)
    running_config = connect.get_config(as_string=True)
    path = directory+'/'+switch+'.cfg'
    file = open(path,'w')
    file.write(running_config)
    file.close()
    print(f"Backing up {switch}")