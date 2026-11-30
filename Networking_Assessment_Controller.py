import os #file paths
import json
import datetime  
import Assessment_Text  #other two project files
import Tools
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

defaultdir = os.getcwd()

while True:
    mainchoice = input(Assessment_Text.mainmenutext)
   
    if mainchoice == "..":
        break
   
    elif mainchoice == '1': #host discovery
        if Tools.hostdisco_setupyesno:
            try:
                os.chdir(Tools.hostdiscologdir)
                cwd = os.getcwd()
                hostdata = Tools.hostdisco_obj.scan()
                
                with open('activehosts.json','rb') as file:
                    encryptedjson = file.read()
                    decryptedjson = fernet.decrypt(encryptedjson)
                    loadedjson = json.loads(decryptedjson.decode('utf-8'))
                    
                    for k,v in hostdata.items():
                        loadedjson[k] = v
                
                jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')      
                encryptedjson = fernet.encrypt(jsonbytes)
                  
                with open('activehosts.json','wb') as file:
                    file.write(encryptedjson)
                print(f"active hosts saved to {cwd}\\activehosts.json")
                
            except FileNotFoundError:
                print(f"Error: Could not find 'activehosts.json' {Tools.hostdiscologdir}\\activehosts.json\nThe file 'activehosts.json' will be created now.")
                loadedjson = hostdata
                jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                encryptedjson = fernet.encrypt(jsonbytes)
                with open('activehosts.json','wb') as file:
                    file.write(encryptedjson)
    
        else:
            print("""Please configure the host discovery tool first.
            Go to: (4) Setup, and then select (1) Host Discovery Setup.
            """)
           
    elif mainchoice == '2': # port scanner

        if Tools.portscanner_setupyesno:
            while True:
                portchoice = input("(1)Scan\n(2)Get Services\n    > ")
               
                try:
                    portchoice = int(portchoice)
                except ValueError:
                    print(f"given input '{portchoice}' is not a number")
                   
                try:
                    if portchoice not in (1,2):
                        raise ValueError
                except ValueError:
                    print(f"given input '{portchoice}' is not a valid input as it is not (1) or (2)")
                   
                break

            if portchoice == 1:
                try:
                    os.chdir(Tools.portscanlogdir)
                    cwd = os.getcwd()
                    portdata = Tools.portscanner_obj.scan_ports()
                    
                    with open("openports.json",'rb') as file:      #to update information inside need to load json as a dict and change it like that
                        encryptedjson = file.read()
                        decryptedjson = fernet.decrypt(encryptedjson)
                        loadedjson = json.loads(decryptedjson.decode('utf-8'))

                        for k,v in portdata.items():
                            loadedjson[k] = v
                            
                    jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                    encryptedjson = fernet.encrypt(jsonbytes)
                            
                    with open('openports.json','wb') as file:
                        file.write(encryptedjson)         #and then re rewrite the file   'r' flag for open, json.loads json.dumps
                    print(f"Open ports saved to {cwd}\\openports.json")
                    
                except FileNotFoundError:
                    print(f"Error: Could not find 'openports.json' {Tools.portscanlogdir}\\openports.json\nThe file 'openports.json' will be created now.")
                    loadedjson = portdata
                    jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                    encryptedjson = fernet.encrypt(jsonbytes)
                    with open("openports.json",'wb') as file:
                        file.write(encryptedjson)


            if portchoice == 2:
                try:
                    os.chdir(Tools.portscanlogdir)
                    cwd = os.getcwd()
                    portservices = Tools.portscanner_obj.get_port_services()
                    
                    with open("portservices.json",'rb') as file:
                        encryptedjson = file.read()
                        decryptedjson = fernet.decrypt(encryptedjson)
                        loadedjson = json.loads(decryptedjson.decode('utf-8'))
                        
                        for k,v in portservices.items():
                            loadedjson[k] = v
                            
                    jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                    encryptedjson = fernet.encrypt(jsonbytes)        
                            
                    with open('portservices.json','wb') as file:    
                        file.write(encryptedjson)
                    print(f"Port services saved to {cwd}\\portservices.json")
                    
                except FileNotFoundError:
                    print(f"Error: Could not fine 'portservices.json' {Tools.portscanlogdir}\\portservices.json\nThe file 'portservices.json' will be created now.")
                    loadedjson = portservices
                    jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                    encryptedjson = fernet.encrypt(jsonbytes)
                    with open('portservices.json','wb') as file:
                        file.write(encryptedjson)
           
        else:
            print("""Please configure the port scanner first.
            Go to: (4) Setup, and then select (2) Port Scanner Setup.
                """)
               
    elif mainchoice == '3': #packet capture
        if Tools.packetcapture_setupyesno:
            while True:
                pcinput = input("(1) Packet Sniffer\n(2) Dissect Packets\n'..' to return to main menu\n    > ")
               
                if pcinput == '..':
                    break
               
                try:
                    pcinput = int(pcinput)
                    pcinput = str(pcinput)
                except ValueError:
                    print(f"Input '{pcinput}' is not a valid input as it is not a whole number ")
                    continue
               
                if pcinput == '1':
                    packets = Tools.packetcapture_obj.sniffer()
                    print(packets)
                    while True:
                        savechoice = input("Do you want to store these packets to a JSON file? y/n \n    > ").strip().lower()
                        if savechoice == 'y':
                            try:
                                packetdata = {}
                                os.chdir(Tools.packetcapturelogdir)
                                cwd = os.getcwd()
                                now = datetime.datetime.now()
                                now = str(now)
                                now = now.replace(':','')
                                now = now.replace('.','')
                                now=now+'.json'
                                filename = fr'packetcapturelog_{now}'
                                for k,v in enumerate(packets):
                                    k,v = str(k),str(v)
                                    packetdata[k] = v
                                loadedjson = packetdata
                                jsonbytes = json.dumps(loadedjson,indent=4).encode('utf-8')
                                encryptedjson = fernet.encrypt(jsonbytes)
                                with open(filename,'wb') as file:
                                    file.write(encryptedjson)
                            except Exception as e:
                                print(f"Error: {e}")
                            break
                        elif savechoice == 'n':
                            break
                        else:
                            print(f"Input: '{savechoice}' is not a valid option\nChoose either 'y' or 'n' ")
                            continue
                elif pcinput == '2':
                    Tools.packetcapture_obj.dissect()
                    print("these packets will not be saved unless you saved them during the sniffing step")
                else:
                    print(f"Input '{pcinput}' is not a valid input as it is not within the given options")
                    continue
           
        else:
            print("""Please configure the packet cature tool first.
            Go to: (4) Setup, and then select (4) Packet Capture Setup
            """)


    elif mainchoice == '4': # setup
       
        setupchoice = input("SETUP\nEnter a number to make a selection\n(1) Host Discovery Setup\n(2) Port Scanner Setup\n(3) Logging Setup\n(4) Packet Capture Setup\n    > ")
        if setupchoice == '1': # host discovery setup
            if Tools.logging_setupyesno:
                Tools.hostdiscosetup()
            else:
                print(Assessment_Text.setuptext)
               
        elif setupchoice == '2': # port scanner setup
            if Tools.logging_setupyesno:
                Tools.portscannersetup()    
            else:
                print(Assessment_Text.setuptext)
               
        elif setupchoice == '3': # logging setup
            Tools.loggingsetup()
           
        elif setupchoice == '4': # packet capture setup
            if Tools.logging_setupyesno:
                Tools.packetcapturesetup()
            else:
                print(Assessment_Text.setuptext)


    elif mainchoice == '5': #JSON Management
        if Tools.logging_setupyesno:
           
            hostdiscologdir = Tools.hostdiscologdir
            portscanlogdir = Tools.portscanlogdir
            packetcapturelogdir = Tools.packetcapturelogdir
            stop = False
            print(f"(1) Host discovery logs are saved to: {hostdiscologdir}",
                  f"\n(2) Port scan logs are saved to: {portscanlogdir}",
                  f"\n(3) Packet capture logs are saved to: {packetcapturelogdir}",
                  "\n'..' to return to main menu")
           
            while True:
                dirinput = input("Choose either one of the 3 options above or input a whole custom filepath\n    > ")
               
                if dirinput == '1':
                    cwd = hostdiscologdir
                    try:
                        os.chdir(cwd)
                        print(f"available files:\n{os.listdir()}")
                        break
                    except FileNotFoundError:
                        print(f"Could not locate the directory: '{cwd}'")
                        continue
   
                elif dirinput == '2':
                    cwd = portscanlogdir
                    try:
                        os.chdir(cwd)
                        print(f"available files:\n{os.listdir()}")
                        break
                    except FileNotFoundError:
                        print(f"Could not locate the directory: '{cwd}'")
                        continue
     
                elif dirinput == '3':
                    cwd = packetcapturelogdir
                    try:
                        os.chdir(cwd)
                        print(f"available files:\n{os.listdir()}")
                        break
                    except FileNotFoundError:
                        print(f"Could not locate the directory: '{cwd}'")
                elif dirinput == '..':
                    stop = True
                    break
                   
                else:
                    try:
                        os.chdir(dirinput)
                        print(f"available files:\n{os.listdir()}")
                        break
                    except FileNotFoundError:
                        print(f"Specified input is invalid as '{dirinput}' is either inaccessible or does not exist")
                        continue

            print(Assessment_Text.jsonmenu)
       
            while stop == False:
               
                filechoice = input("    > ").strip().lower()

                if filechoice == '..':
                    break
                else:
                    try:
                        filelist = os.listdir(cwd)
                        argument , filename = map(str,filechoice.split(':'))
                        argument , filename = argument.strip().lower() , filename.strip()
                       
                    except ValueError as e:
                        print(f"Error while parsing specified input: {e}")
                        continue
                       
                    if argument not in ('read','modify','create','delete'):
                        print(f"argument '{argument}' is not a valid option")
                        continue
                       
                    #if filename not in filelist:
                        #print(f"file: '{filename}' is not a valid option as it is not in '{filelist}' ")
                        #continue
                   
                    arg = Assessment_Text.argdict[argument]
                   
                    if arg == 'r':
                        Tools.read(filename,arg)
                    elif arg == 'w':
                        Tools.modify(filename,arg)
                    elif arg == 'd':
                        Tools.delete(filename)
                    elif arg == 'c':
                        Tools.create(filename,'w')


        else:
            print(Assessment_Text.setuptext)
        pass


    elif mainchoice == '6': #password manager
        if Tools.logging_setupyesno:
            print("enter '..' to return to main menu")
            print("choose one of the below options")
            while True:
                choiceinput = input("(1) HaveIBeenPwned\n(2) Manage Password File\n(3) Read Password File\n   > ").strip().lower()
                if choiceinput == '1':
                    passwordin = input("input password to check (minimum 5 characters)\n    > ")
                    if len(passwordin) >= 5:
                        count = Tools.PasswordManager.checkpassword(passwordin)
                        print(f"found matches {count} for password: {passwordin} from HaveIBeenPwned\n")
                    else:
                        print(f"'{passwordin}' is less than 5 characters")
                        continue
                if choiceinput == '2':
                    Tools.PasswordManager.managepasswords() 
                elif choiceinput == '3':
                    Tools.PasswordManager.readpassword()
                elif choiceinput == '..':
                    break
                else:
                    print(f"{choiceinput} is not a valid selection")
                    continue
        else:
            print(Assessment_Text.setuptext)
           
    elif mainchoice == '7': # user manual
       
        print(Assessment_Text.usermantext)
        while True:
            manualchoice = input('    > ')
            manualchoice = manualchoice.strip()
            manualpath = []
   
            if manualchoice == '..':
                break
               
            else:
                try:
                    intcheck = int(manualchoice)                   #whole lotta error checking
                except:
                    print(f"'{manualchoice}' is not an integer, type: {type(manualchoice)}, input a valid integer")
                    continue
                   
                if manualchoice[0] not in (Assessment_Text.choicerange):
                    print(f"'{manualchoice}' is not a valid input as section: '{manualchoice[0]}' does not exist")
                    continue
                if manualchoice[1] not in ('1','2'):
                    print(f"'{manualchoice}' is not a valid input as subsection: '{manualchoice[1]}' of section {manualchoice[0]} does not exist")
                    continue
                if len(manualchoice) > 2:
                    print(f"'{manualchoice}' is not a valid input as '{manualchoice}' indexes beyond a section and subsection ")
                    continue
                if len(manualchoice) <2:
                    print(f"'{manualchoice}' is not a valid input as you have to choose both a section and a subsection")
                    continue
               
                print(Assessment_Text.usermandict[manualchoice[0]][manualchoice[1]])
   
   
    else:
        print(f"'{mainchoice}' (type: {type(mainchoice)}) is not a valid selection please try again.")
