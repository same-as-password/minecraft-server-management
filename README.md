# minecraft-server-management
Some tools I am working on to make installing and managing a remote minecraft server in a headless environment a bit easier.

# how to use:
Download the install directory to your server machine and run installer.py. Change the lines where server jar is moved around to reflect the modloader you want to use, currently hardcoded for 1.21.5 Fabric as it is but will be adding conf file to set installation dirs and allow other curl commands later.

# what this thing does
Installs ngrok port forwarding, jre-openjdk, and downloads a fabric server jar to copy to your server directory. 
