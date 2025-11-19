#!/bin/python3
import os
import subprocess
import time

#useful starting point when files need to be moved out of installer directory
startDir=os.getcwd()
#putting all systemd units where they will be recognized
os.chdir("Services")
serviceList=os.listdir()
for service in serviceList:
    newPath=("/etc/systemd/system/" + service)
    subprocess.run("mv", service, newPath)

#curling the server jar
subprocess.run("curl", "-OJ", "https://meta.fabricmc.net/v2/versions/loader/1.21.5/0.17.3/1.1.0/server/jar")

#prepping the separate new server while keeping old one archived
os.chdir("/")
os.mkdir("/stjohn/minecraft")
os.chdir(startDir)

#initializing server
print("moving server jar to intended directory")
subprocess.run("mv", "serverjar.jar", "/stjohn/minecraft/custom-java-21.jar")
subprocess.run("./stjohn/minecraft/custom-java-21.jar")
time.sleep(60)

#stopping server for mod installs
try:
    subprocess.run('serverstop.sh')
except:
    print('failed to stop server for farther config')

def enableService(service):
    subprocess.run("systemctl", "enable", Service)

For service in ServiceList:
    enableService(service)

