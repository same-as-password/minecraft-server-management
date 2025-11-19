#!/bin/python3
import os
import time
import subprocess

startdir = os.getcwd()

#this determines what to do in the subprocess.run lines later
with open('configs/config', 'r') as file:
    for i, line in enumerate(file):
        if i == 1:
            installDir = line
        elif i == 3:
            version = line
        elif i == 5:
            ngrok = line
        elif i == 7:
            RAM = line
            break

#stripping the variables from the above code to put into os.mkdir and subprocess.run
installDir = installDir.strip()
version = version.strip()
print("Installing " + version + "to" + installDir)
os.cd("/")
os.mkdir(installDir)
os.cd(startdir)

#setting up the server jar download
with open('configs/.versionindex', 'r') as file:
   for line in enumerate(file):
       if str(version) not in str(line):
           pass
       elif str(version) in str(line):
           configTuple = line
       else:
           raise ValueError("please check your minecraftdir file to ensure you are attempting to install a supported server jar")

#storing future command parameters including server jar download in a dictionary
configString = configTuple[1]
configString = configString.strip()
configDict = dict(item.split('=') for item in configString.split(','))
print(configDict)

#installing systemd units before proceeding
def daemonInstall(service):
    subprocess.run('mv', service, "/etc/systemd/system" + "/" + "service")
for service in os.listdir(Services):
    daemonInstall(service)


#downloading the server jar
print("Downloading Fabric server for " + version)
subprocess.run(["curl", "-OJ", configDict['url']])

#generating the shell files the systemd services will call to start the server
os.cd("/")
#minecraft.service
os.mkdir("/var/minecraft")
with open("/var/minecraft/serverstart.sh", "w") as file:
    file.write("#!/bin/bash")
with open("/var/minecraft/serverstart.sh", "a") as file:
    file.append("." + installDir + "XmX" + RAM + "G" + "-XX:+AlwaysPreTouch nogui")
#ngrok.service
os.mkdir("/var/ngrok")
with open("/var/ngrok/ngrokstart.sh", "w") as file:
    file.write("#bin/bash")
with open("/var/ngrok/ngrokstart.sh", "a") as file:
    file.append(ngrok)

#installing the server
os.cd(startdir)
print("Moving " + "server for " + version + "to " + installDir)
subprocess.run(['mv', configDict['filename'], installDir])
print("executing server to create directories necessary for future config")
subprocess.run(['.' + installDir + configDict['filename']])

#enabling systemd services
svcList = [ngrok, minecraft]
for service in svcList:
    subprocess.run(["systemctl", "enable", service])

time.sleep(15)
subprocess.run(javakill.sh)

