from netmiko import ConnectHandler

# One line for each room: the IP address of its switch, then its port
rooms = [
    ["10.0.99.21", "FastEthernet0/3"],  # Room-109
    ["10.0.99.22", "FastEthernet0/3"],  # Room-208
    ["10.0.99.23", "FastEthernet0/7"]   # Room-310
]

for switch, port in rooms:
    commands = [
        "vlan 40",
        "name ARTISTS",
        "interface " + port,
        "switchport access vlan 40",
    ]
    connection = ConnectHandler(
        device_type="cisco_ios",
        host=switch,
        username="admin",
        password="JingleBells",
        secret="JingleBells",
    )
    connection.enable()
    connection.send_config_set(commands)
    connection.save_config()
    connection.disconnect()
    print(switch, port, "is in VLAN 40")
