from netmiko import ConnectHandler

# Paramètres de connexion avec options de stabilité ajoutées
device = {
    'device_type': 'cisco_xe',  #
    'host': 'sandbox-iosxe-latest-1.cisco.com', #
    'username': 'admin', #
    'password': 'Cisco12345', #
    'port': 22, #
    # AJOUTS POUR CORRIGER L'ERREUR D'AUTHENTIFICATION :
    'look_for_keys': False,   # Ignore les clés SSH de votre dossier Users/Dell
    'allow_agent': False,      # Empêche l'usage d'un agent SSH Windows
    'session_log': 'session.log' # Crée un journal pour voir ce qui se passe
}

try:
    print(f"Tentative de connexion à {device['host']}...")
    # Initialisation de la connexion SSH
    net_connect = ConnectHandler(**device)
    print("Connexion établie avec succès.")

    # 1. Affiche la date côté routeur (show clock)
    #
    clock_output = net_connect.send_command("show clock")
    print(f"\n--- Heure du routeur ---\n{clock_output}")

    # 2. Affiche les interfaces et écrit dans interfaces.txt (sh ip int br)
    #
    interfaces_output = net_connect.send_command("show ip int br")
    with open("interfaces.txt", "w") as file:
        file.write(interfaces_output)
    print("\nSuccès : Le fichier 'interfaces.txt' a été créé.")

    # 3. Configure l'interface loopback (10.8.8.8/28)
    # Le masque /28 est bien 255.255.255.240
    #
    config_commands = [
        'interface loopback 0',
        'ip address 10.8.8.8 255.255.255.240',
        'no shutdown'
    ]
    print("\nEnvoi de la configuration...")
    output = net_connect.send_config_set(config_commands)
    print("Résultat de la configuration :")
    print(output)

    # Fermeture de la connexion
    net_connect.disconnect()
    print("\nConnexion fermée proprement.")

except Exception as e:
    print(f"\nERREUR CRITIQUE : {e}")
    print("\nNOTE : Si l'erreur est 'Authentication failed', vérifiez si vous pouvez")
    print("vous connecter manuellement avec 'ssh admin@sandbox-iosxe-latest-1.cisco.com'.")
    print("Si le SSH manuel échoue aussi, c'est que Cisco a changé le mot de passe du serveur.")