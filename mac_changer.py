import subprocess
import optparse
import re

def get_arguments(): 
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="interface", help="Interface to change its mac address")
    parser.add_option("-m", "--mac", dest="new_mac", help="New Mac Address")

    (options, arguments) = parser.parse_args()

    if not options.interface:
        parser.error("[-] Please Specify An Interface, use --help for more info")
    elif not options.new_mac:
        parser.error("[-] Please Specify A New Mac, use --help for more info")

    return options


def change_mac(interface, new_mac): 
    print("[+] Changing Mac Address for " + interface + " to " + new_mac)

    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "hw", "ether", new_mac])
    subprocess.call(["ifconfig", interface, "up"])


def get_current_Mac_Address(interface):
    ifconfig_result = subprocess.check_output(
        ["ifconfig", interface],
        text=True
    )

    mac_address_search_result = re.search(
        r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w",
        ifconfig_result
    )

    if mac_address_search_result:
        return mac_address_search_result.group(0)
    else:
        print("[-] Could Not read MAC Address")

options = get_arguments()

current_Mac = get_current_Mac_Address(options.interface)

print("Current Mac = " + str(current_Mac))

change_mac(options.interface,options.new_mac)
  
current_Mac = get_current_Mac_Address(options.interface)
if current_Mac == options.new_mac:
   print ("[+] Mac Address was Sucessfully Changed to "+ current_Mac )
else :
   print ("[-] Mac Address did not get changed ")
   
    
























