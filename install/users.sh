sudo adduser minecraft
sudo groupadd minecraft-server
sudo adduser ngrok
sudo usermod -aG minecraft-server minecraft
sudo usermod -aG minecraft-server ngrok
sudo chown minecraft:minecraft-server /var/minecraft/serverstart.sh
sudo chmod 750 /var/minecraft/serverstart.sh
sudo chown ngrok:minecraft-server /var/ngrok/serverstart.sh
sudo chmod 750 /var/ngrok/serverstart.sh
