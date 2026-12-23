
from netmiko import ConnectHandler
import yaml

# Variables: one line for each spare, its IP address, then its sheet
spares = [
    ["10.0.99.31", "sw-floor2.yaml"],
    ["10.0.99.32", "sw-floor3.yaml"],
]

for switch, sheet_file in spares:

    # Read the sheet
    sheet = yaml.safe_load(open(sheet_file))

    # The commands
    commands = []

    # Name
    commands.append(f"hostname {sheet['hostname']}")

    # VLANs
    for vlan in sheet["vlans"]:
        commands.append(f"vlan {vlan['id']}")
        commands.append(f"name {vlan['name']}")
        commands.append("exit")

    # Ports
    for port in sheet["ports"]:
        commands.append(f"interface {port['port']}")
        commands.append(f"description {port['name']}")
        commands.append(f"switchport mode access")
        commands.append(f"switchport access vlan {port['vlan']}")
        commands.append("spanning-tree portfast")
        commands.append("exit")

    # Trunk
    commands.append(f"interface {sheet['trunk']}")
    commands.append("switchport mode trunk")
    commands.append("exit")

    # Send the commands to the switch
    connection = ConnectHandler(
        device_type="cisco_ios",
        host=switch,
        username="admin",
        password="JingleBells",
        secret="JingleBells",
    )
    connection.enable()
    connection.send_config_set(commands)
    connection.set_base_prompt()
    connection.save_config()
    connection.disconnect()
    print(switch, "is now", sheet["hostname"])
