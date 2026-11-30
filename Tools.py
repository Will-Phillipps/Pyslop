#-----------------------------------------------------------------------------------------------------| Classes
from socket import socket
import os
from scapy.all import *
from scapy.layers.inet import IP, TCP, UDP, ICMP
import requests
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet

filepath = 'encryption.key'

if os.path.isfile(filepath):
    with open(filepath,'rb') as file:
        key = file.read()  
    fernet = Fernet(key)
else:
    key = Fernet.generate_key()
    fernet = Fernet(key)
    with open(filepath , 'wb') as file:
        file.write(key)


clear = lambda : os.system('cls' if os.name == 'nt' else 'clear')


hostdisco_setupyesno, portscanner_setupyesno, logging_setupyesno, packetcapture_setupyesno = False, False, False, False


class portscanner:
    def __init__(self, target_ip, port_range):
        self.target_ip = target_ip
        self.port_range = port_range
        self.open_ports = []
        self.portservices = {}


    def scan_ports(self):
        self.open_ports = []
        bar = ['-','-','-','-','-','-','-','-','-','-']
        for port in range(self.port_range[0], self.port_range[1] + 1):
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.02)
            result = sock.connect_ex((self.target_ip, port))
            scanpercent = ((port - self.port_range[0] + 1) / (self.port_range[1] - self.port_range[0] + 1)) * 100
            scanpercent /= 10
            scanpercent = int(scanpercent)
            scanpercent = scanpercent * 10
            print(f"scanning port: {port}")
            if scanpercent == 0:
                bar[0] = '#'
            else:
                for i in range(scanpercent//10):
                    bar[i] = '#'
            if result == 0:
                self.open_ports.append(port)
            else:
                print(f"no response from port:{port} port is either down or the scan is blocked")
               
            print(''.join(bar),f"scan progress: {scanpercent}%") #rounded to 2 decimal places because i dont want a long decimal
            #clear()
            sock.close()
        portdata = {self.target_ip:self.open_ports}
        return portdata


    def get_port_services(self):
        try:
            if len(self.open_ports) == 0:
                raise ValueError
        except ValueError:
            print("Cannot get services running on ports when there are no open ports scanned")
            print("Please run the port scanner first")
            return


        try:
            os.chdir(portscanlogdir)
            cwd = os.getcwd()
        except FileNotFoundError:
            print(f"Error: Could not find the directory {portscanlogdir}\nPlease check if the directory exists and try again.")
            return




        if len(self.open_ports) > 0:
           
            print(f"getting services running on ports: {self.open_ports}")
            self.portservices = {}




            for port in self.open_ports:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.02)
                try:
                    result = sock.connect_ex((self.target_ip, port))
                    if result == 0:
                        try:
                            service = socket.getservbyport(port,'tcp')
                            print("Port {} is open {} ".format(port, service))
                            self.portservices[port] = service
                        except OSError:
                            print("Port {} is open (unknown service)".format(port))
                            self.portservices[port] = "unknown"
                finally:
                    sock.close()
   
            servicedata = {self.target_ip:self.portservices}
            print(type(servicedata))
            return servicedata


def portscannersetup():
    global portscanner_obj, portscanner_setupyesno,target_ip, start_port, end_port, target_ip_type
    while True:
        portrange = input("Enter the port range you want to scan in the format 'start-end' (e.g. 1-65535)\n    > ")
        try:
            start_port, end_port = map(int, portrange.split('-'))
            break
        except ValueError:
            print(f"Invalid port range as '{portrange}' is not a complete range")
            continue
           
    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("Invalid port range. Please enter a valid range in the format 'start-end' (e.g. 1-65535).")
        return portscannersetup()  # Restart the setup if the range is invalid




    while True:
        target_ip_type = input("(1) Choose to enter an IP address\n(2) Choose to enter a hostname\n1 or 2: ")
        try:
            target_ip_type = int(target_ip_type)
        except ValueError:
            print(f"cannot convert '{target_ip_type}' to an integer")
            continue
           
        if target_ip_type not in (1,2):
            print(f"'{target_ip_type}' is not a valid input as it is not '1' or '2' ")
            continue
        break


    if target_ip_type == 1:
        while True:
            target_ip = input("Enter the target IP address to scan: ")
            try:
                networkip = socket.inet_aton(target_ip) #converts ip address to binary to test for valid ip
                break
            except socket.error:
                print("Invalid IP address. Please enter a valid IP address.")
                continue
               
    elif target_ip_type == 2:
        while True:
            target_ip = input("Enter the target hostname e.g example.com    > ")
            try:
                target_ip = socket.gethostbyname(target_ip) #tries to convert hostname to and ip
                try:
                    networkip = socket.inet_aton(target_ip)
                    break
                except socket.error:
                    print("Invalid IP addess. Please try again")
                    continue
            except socket.gaierror:
                print(f"Hostname resolution failed: {socket.gaierror}")
                continue
                   
    portscanner_obj = portscanner(target_ip, (start_port, end_port))
   
    portscanner_setupyesno = True
   
    print(f"Port scanner setup complete. Target IP: {target_ip}, Port Range: {start_port}-{end_port}")
    print("You can now use the port scanner from the main menu by selecting option (2) Port Scanner.")
    print("To change the target configuration you will have to setup the tool again. ( Main Menu -> (4) -> (2) )")
    return portscanner_obj, portscanner_setupyesno, target_ip, start_port, end_port, target_ip_type


class hostdiscoverytool:
    def __init__(self,target_subnet,longorshort):    #tool only scans /24 network
        self.target_subnet = target_subnet  # need to replace nmap with socket
        self.totalhosts = (2**(32-24))-1
        self.longorshort = longorshort
        self.activehosts = []
        self.activedict = {}

    def scan(self):
        targetstart,targetmid1,targetmid2,_ = map(str,self.target_subnet.split('.'))
        targetprefix = '.'.join((targetstart,targetmid1,targetmid2))


        if self.longorshort == '1': # short 1-100
            for host in range(1,self.totalhosts):
                targetip = targetprefix+'.'+str(host)
               
                for port in range(1,101):

                    sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
                    sock.settimeout(0.02)
                   
                    result = sock.connect_ex((targetip,port))
                    if result == 0:
                        self.activehosts.append(targetip)
                        break
                    else:
                        print(f"no response from {targetip} on port {port} ")
                    sock.close()
                   
        elif self.longorshort == '2': #long 1-1000
            for host in range(1,self.totalhosts):
                targetip = targetprefix+'.'+str(host)
               
                for port in range(1,1001):
                    port = str(port)
                    sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
                    sock.settimeout(0.02)
                    result = sock.connect_ex((targetip,port))
                    if result == 0:
                        self.activehosts.append(targetip)
                        break
                    else:
                        print(f"no response from {targetip} or port {port}")
                    sock.close()
       


        for i in self.activehosts:
            self.activedict[i] = 'active'
        return self.activedict

       
def hostdiscosetup():
    global hostdisco_obj, hostdisco_setupyesno, target_subnet, longorshort
   
    while True:
            target_subnet = input("Input target network IP e.g 192.168.1.0\n    > ")
            user_subnet = input("Input your network IP (First three digits of your IP + .0 at the end)\n    > ")

            try:
                targetstart,targetmiddle1,targetmiddle2,targetend = map(str,target_subnet.split('.'))
                targettuple = (targetstart,targetmiddle1,targetmiddle2,targetend)
                try:
                    for k,v in enumerate(targettuple):
                        v = int(v)
                except ValueError:
                    print(f"Specified network address is invalid as octet: '{k+1}' value: '{v}' is not an integer")
                try:
                    for k,v in enumerate(targettuple):
                        v = int(v)
                        if v < 0 or v > 255 or v == 255:
                            raise ValueError
           
                except ValueError:
                        print(f"Specified network address is invalid as octet: '{k+1}' value: '{v}' is an invalid integer")
                       
            except ValueError:
                print(f"Specified network address is invalid as '{target_subnet}' is an incomplete address ")
                continue
       
            try:
                userstart,usermiddle1,usermiddle2,userend = map(str,user_subnet.split('.'))
                usertuple = (userstart,usermiddle1,usermiddle2,userend)
                try:
                    for k,v in enumerate(usertuple):
                        v = int(v)
                except ValueError:
                    print(f"Specified network address is invalid as octet: '{k+1}' value: '{v}' is not an integer")
                    continue
                try:
                    usertupleint = map(int,usertuple)
                    for k,v in enumerate(usertupleint):
                        if v < 0 or v > 255 or v == 255:
                            raise ValueError
                except ValueError:
                    print(f"Specified network address is invalid as octet: '{k+1}' value: '{v}' is an invalid integer")
                    continue
            except ValueError:
                print(f"Specified network address is invalid as '{user_subnet}' is an incomplete address ")
                continue


           
            if (targetstart,targetmiddle1,targetmiddle2) != (userstart,usermiddle1,usermiddle2):
                print(f"cannot scan target subnet as '{target_subnet}' does not match your network address '{user_subnet}'")
                continue

            break    


    while True:
        longorshort = input("(1) Fast Scan\n(2) Accurate Scan\n    > ")
        if longorshort not in ('1','2'):
            print(f"'{longorshort}' is an invalid input as it is not '1' or '2'")
            continue
        else:
            break
               
    hostdisco_obj = hostdiscoverytool(target_subnet,longorshort)


    hostdisco_setupyesno = True
    #enter a subnet
    #nmap module to discover hosts
    #identify services running
    #display scan progress
    #put results into a json or csv


class packetsniffer:
    def __init__(self,numtosniff):
        self.target_ip_source = ""
        self.ipprefix = ""
        self.numtosniff = numtosniff
        self.packets = []
   
    def sniffer(self):
        packets = sniff(count=self.numtosniff)
        for i in packets:
            self.packets.append(i.summary())
        packets = self.packets
        return packets


             
           
    def dissect(self):
        if len(self.packets) > 0:
            packets = self.packets
            for key, _ in enumerate(packets):
                print(packets[key])
        else:
            print(f"cannot dissect packets when there are none. num: {len(self.packets)}")
             
def packetcapturesetup():
    global packetcapture_obj, packetcapture_setupyesno
   
    while True:
        numtosniff = input("input a whole number of packets to sniff: ")
        try:
            numtosniff = int(numtosniff)
            break
        except ValueError:
            print(f"cannot convert '{numtosniff}' to an integer")


    packetcapture_obj = packetsniffer(numtosniff)
    print(f"Packet Capture Tool setup complete. Number of packets to sniff: {numtosniff}")
    print("You can now use the packet capture tool from the main menu by selecting option (3) Packet Capture.")            
    packetcapture_setupyesno = True
    #scapy module
    #sniff packets on given interface
    #maybe presets e.g eth0, wlan0, lo


def read(filename,operator):
    try:
        with open(filename,'rb') as file:
            encryptedjson = file.read()
            decryptedjson = fernet.decrypt(encryptedjson)
            loadedjson = json.loads(decryptedjson.decode('utf-8'))

            print(loadedjson)
    except FileNotFoundError:
        print(f"The program could not find the file: '{filename}' in {cwd}")
        return


def modify(filename,operator): #ooeeugh
    __ , filetype = map(str,filename.split('.'))
    if filetype == 'json':
        try:
            with open(filename,'rb') as file:
                encryptedjson = file.read()
                decryptedjson = fernet.decrypt(encryptedjson)
                loadedjson = json.loads(decryptedjson.decode('utf-8'))
                
                print(loadedjson)
                print("\n'..' to exit in any input section  ----------------------------------------------------- LOOK AT THIS READ THIS")
                while True:
                    rmquery = input("Remove a key? (y/n)\n    > ").strip().lower()
                   
                    if rmquery == 'y':
                        targetkey = input("enter key to remove: ")
                        try:
                            loadedjson.pop(targetkey)
                        except KeyError:
                            print(f"cannot remove key: '{targetkey}' from '{filename}' as target key does not exist")
                    elif rmquery == 'n':
                        pass
                    
                    elif rmquery == '..':
                        break
                           
                    else:
                        print(f"'{rmquery}' is not a valid option (y/n)")        
                           
                    keyin = input("Key value to modify (can exist or be created)\n    > ")
                    if keyin == '..':
                        break
                    valin = input("Value coressponding to the above key\n    > ")
                   
                    if valin == '..':
                        break
                   
                    print(f"{keyin} : {valin} added to {filename}")
                   
                    loadedjson[keyin] = valin
                    
                    jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                    encryptedjson = fernet.encrypt(jsonbytes)  
                    with open(filename,'wb') as file:
                        file.write(encryptedjson)   
                                       
        except FileNotFoundError:
            print(f"The program could not find the file: '{filename}' in {cwd}")
            return
    else:
        print(f"cannot edit file with type: {filetype}")
           
           
def delete(filename):
    try:
        cwd = os.getcwd()
        os.remove(filename)
    except FileNotFoundError:
        print(f"cannot delete file: '{filename}' in {cwd} as it does not exist")
        return


def create(filename,operator):
    customdict = {}
    print("enter '..' to return to main menu")
    try:
        filename = input("Enter name of new json file without '.json'\n    > ").strip()
        if filename == '..':
            print("exiting file creation, returning to main menu")
        else:
            filename = filename+'.json'
    except FileNotFoundError:
        print(f"The program cannot access the directory '{cwd}'")
        


    while True:
        keyinput = input("key value\n    > ").strip().lower()
        valueinput = input("value for key\n    > ").strip().lower()
        customdict[keyinput] = valueinput
        while True:
            checkmas = input("enter another value? (y/n): ").strip().lower()
            if checkmas not in ('y','n'):
                print(f"specified input '{checkmas}' is not a valid option (not in ('y','n') )")
            elif checkmas == 'y':
                continue
            elif checkmas == 'n':
                print("enter '..' to return to main menu")
                break
        break
        

    try:
        loadedjson = customdict
        jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
        encryptedjson = fernet.encrypt(jsonbytes)
        with open(filename,'wb') as file:
            file.write(encryptedjson)
            
    except Exception as e:
        print(e)
    

class PasswordManager():
    def __init__():
        pass
    password = ""
    
    def checkpassword(password):
        passworddata = bytes(password.encode())
        digest=hashes.Hash(hashes.SHA1())
        digest.update(passworddata)
        rawbytesdigest = digest.finalize()
        hex_digest = rawbytesdigest.hex()
        sha1 = hex_digest.upper()
        prefix,suffix = sha1[:5],sha1[5:]
        request = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
        for line in request.text.splitlines():
            hash_suffix, count = line.split(":")
            if hash_suffix == suffix:
                return int(count)
        return 0

    def managepasswords():
        passlist = []
        passdict = {}
        savedir = os.path.join(cwd,"supersecrethingsdonotenter")
        os.makedirs(savedir,exist_ok=True)
        try:
            os.chdir(savedir)
        except FileNotFoundError as e:
            print(f"Error: {e}")
        try:
            with open('passwords.json','rb') as file:
                encryptedjson = file.read()
                decryptedjson = fernet.decrypt(encryptedjson)
                loadedjson = json.loads(decryptedjson.decode('utf-8'))
                
            while True:
                passchoice = input("'..' to return to main menu\nadd password? (y/n)\n    > ").strip().lower()
                if passchoice == '..':
                    break
                elif passchoice == 'y':
                    passin = input("Enter password to save\n    > ")
                    passlist.append(passin)
                elif passchoice == 'n':
                    if len(passlist) == 0:
                        print("Returning to main menu as there are no passwords to save")
                        break
                    else:
                        for k,v in enumerate(passlist):
                            passdict[k] = v
                            
                        loadedjson = passdict
                        jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                        encryptedjson = fernet.encrypt(jsonbytes)    
                        with open('passwords.json','wb') as file:
                            file.write(encryptedjson)
                        print(f"file: 'passwords.json' saved to {savedir}")
                        break
                else:
                    print(f"specified input: {passchoice} is an invalid input as it is not in: ('y','n','..')")
                    continue
        except FileNotFoundError:
            print(f"File 'passwords.json' does not exist in '{savedir}'")
            print("creating 'passwords.json now'")
            loadedjson = {}
            jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
            encryptedjson = fernet.encrypt(jsonbytes)
            with open('passwords.json','wb') as file:
                file.write(encryptedjson)
                
    def readpassword():
        savedir = os.path.join(cwd,"supersecrethingsdonotenter")
        os.makedirs(savedir,exist_ok=True)
        try:
            os.chdir(savedir)
        except Exception as e:
            print(e)
        try:
            with open('passwords.json','rb') as file:
                encryptedjson = file.read()
                jsonbytes = fernet.decrypt(encryptedjson)
                loadedjson = json.loads(jsonbytes.decode('utf-8'))
                print(loadedjson)
        except Exception as e:
            print(e)
    
#----------------------------------------------------------------------------------------------------------|


def loggingsetup():
   
    global cwd, hostdiscologdir, portscanlogdir, packetcapturelogdir,logging_setupyesno
   
    cwd = input("Do this by copying the file path as text\nEnter the directory you want to save logs to: ")
    if not os.path.exists(cwd):
        os.makedirs(cwd)
       
    hostdiscologdir = os.path.join(cwd,"hostdiscologs")
    portscanlogdir = os.path.join(cwd,"portscanlogs")
    packetcapturelogdir = os.path.join(cwd,"packetcapturelogs")
   
    os.makedirs(hostdiscologdir, exist_ok=True)
    os.makedirs(portscanlogdir, exist_ok=True)  #makedirs instead of mkdir because if it already exists it wont be overwritten
    os.makedirs(packetcapturelogdir, exist_ok=True)


    logging_setupyesno = True
   
    print(f"\nHost Discovery Logs will be saved to: {hostdiscologdir}",
          f"\nPort Scanner Logs will be saved to: {portscanlogdir}",
          f"\nPacket Capture Logs will be saved to: {packetcapturelogdir}")


if __name__ == "__main__":
    print("run the controller")