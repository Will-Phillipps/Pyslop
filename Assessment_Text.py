usermantext = """
USER MANUAL
Enter a whole number that represents a path e.g 11 for Network-Scanner/Setup
|
|--(1) Host Discovery
|   |____(1) Setup
|   |____(2) Scanning/After Scanning
|
|--(2) Port Scanner
|   |____(1) Setup
|   |____(2) Scanning/After Scanning
|
|--(3) Logging
|   |____(1) Setup
|   |____(2) Reading the Logs
|
|--(4) Packet Capture
|   |____(1) Setup
|   |____(2) Scanning/After Scanning
|
|--(5) JSON Management
|   |____(1) Setup
|   |____(2) JSON Management
|
|--(6) Password Manager
|   |___(1) Setup
|   |___(2) Usage
|
Enter “..” to return to main menu"""


jsonmenu = """
    Select a File.
    Enter the function and the file you want to apply the function to out of the available files listed in the below format.
               
        > read: myfile.json
        > modify: myfile.json
        > delete: myfile.json
        > create

    available functions are: read, modify, create, delete

    although this is intended to only be used with jsons other file formats can be read and deleted
    DO NOT USE MODIFY ON NON JSON FILES

    '..' to return to main menu
"""

hostdiscosetuptext = """11 - Host Discovery Setup
You will need to specify both your target network IP and your network IP (the tool assumes you are using a /24 network)
this is to ensure that the target subnet is actually possible to scan

during the setup you will also be asked if you want to do a short scan or an accurate scan
the short scan scans the first 100 tcp ports for every host
the accurate scan scans the first 1000 tcp ports for every host
"""
   
hostdiscoscantext = """12 - Host Discovery Scanning
during the scanning if a host is found to be open it will be saved and the tool will start scanning the next host in the network
"""
   
portscansetuptext = """ 21 - Port Scanner Setup
need to specify target IP and target port range
this will be used in the scanning
scanner checks if it is configured and then after if there are no scanned ports you cant check for services
    """
   
portscanscantext = """22 - Port Scanner Scanning
After setting up the port scanner and running it the tool will scan the specified port range

you can choose to get the services running on said ports after the scan has completed and you have a list of the open ports
they will be saved to a json file

note that the services are guessed depending on the ports e.g port 80 -> http
    """
   
loggingsetuptext = """ 31 - Logging Setup
To set up logging you will need to specify a directory where the logs will be saved.
This application will create three subdirectories within the specified directory.

For example, if you enter: C:/Users/Public/Documents
Three folders will be created:

    C:/Users/Public/Documents/hostdiscologs
    C:/Users/Public/Documents/portscanlogs
    C:/Users/Public/Documents/packetcapturelogs

These folders will contain the logs for their respective functions.

To set up logging, in the main menu select option 4 (Setup) and then select option 3 (Logging Setup)
Then enter the directory you want to save the logs to.
"""
loggingreadingtext = """ 32 - Log Reading
Logs are saved in standard JSON format.
When the file is opened for viewing it will look similar to:

{
    {
        'name':'abc',
        'key1':'value1',
        'key2':'value2'
    },
   
    {
        'name':'xyz',
        'key1':'value1',
        'key2':'value2'
    }
}

The information inside the fields will change depending on the tool used.
The files will still maintain this format regardless of the tool used.
"""

packetcapturesetuptext = """ 41 - Packet Capture Setup
To setup the packet capture tool you will need to specify a number of packets to sniff
The tool will then sniff for the specified number of packets.

To setup up the Packet Capturing Tool, in the main menu select option 4 (Setup), and then select option 4 (Packet Capture Setup)
"""
   
packetcapturescantext = """42 - Packet Capture Scanning
Once configured and ran, the packet capture tool with sniff for the specified number of packets
Once sniffed these packets are saved to both a JSON file where logging was configured and to a list.  
    (the packets can then be from the list and used in 2 functions)

The function (dissect) will display detailed information about the captured packets in the terminal window
    (Depending on the number of packets you capture and what packets they are this function can return a very long list of results)
   
"""
JSONmanagersetuptext = """51 - JSON Manager Setup
to run the JSON manager you first have to configure logging

once logging is configured you have to choose a directory to search for files

once a directory has been chosen you can then use 3 functions on a file inside the directory
"""

JSONmanagerusetext = """52 - JSON Management
the 4 functions provided for use in the JSON manager are: read, modify, create, and delete
as you might be able to assume from the names;
read prints the file, modify lets you modify the file, create lets you create a file, and delete deletes a specified file

the json manager needs JSON files as an input (unsuprisingly)
do not use with non JSON files
"""

passwordmanagersetuptext = """61 - Password Manager Setup
to set up the password manager all you have to do is set up logging
"""

passwordmanagerusetext = """62 - Password Manager Usage
after the password manager has been setup when the tool is run there will be (x) options.

(1) HaveIBeenPwned
    - checks if your password has been compromised in a data leak
    
(2) Add Passwords
    - adds passwords to an encrypted file

there would be more functionality with the password manager but I ran out of time
"""


usermandict = {
    '1':{"1":hostdiscosetuptext,"2":hostdiscoscantext},
    '2':{"1":portscansetuptext,"2":portscanscantext},
    '3':{"1":loggingsetuptext,"2":loggingreadingtext},
    '4':{"1":packetcapturesetuptext,"2":packetcapturescantext},
    '5':{'1':JSONmanagersetuptext,'2':JSONmanagerusetext},
    '6':{'1':passwordmanagersetuptext,'2':passwordmanagerusetext}
    }




setuptext = """Logging is not configured.
    To configure logging, from the main menu select (4) Setup, then (3) Logging
    """


mainmenutext = """
    MAIN MENU
    Enter a number to make a selection
    (1) Host Discovery
    (2) Port Scanner
    (3) Packet Capture
    (4) Setup
    (5) JSON Management
    (6) Password Manager
    (7) User Manual
    Enter ".." to exit application
        > """




choicerange = ('1','2','3','4','5','6')


argdict={
    'read':'r',
    'modify':'w',
    'delete':'d',
    'create':'c'
}




if __name__ == "__main__":
    print("run the controller")

