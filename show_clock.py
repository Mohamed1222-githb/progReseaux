from netmiko import ConnectHandler

router = {
    "device_type": "cisco_ios",
    "host": "192.168.1.1",
    "username": "admin",
    "password": "admin",
}

net_connect = ConnectHandler(**router)
output = net_connect.send_command("show clock")
print(output)
net_connect.disconnect()
