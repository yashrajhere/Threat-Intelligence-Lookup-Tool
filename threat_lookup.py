import requests
import sys

def check_ip(ip):
    url = f"https://ipinfo.io/{ip}/json"
    response = requests.get(url)
    data = response.json()

    print("\n--- Threat Intelligence Lookup ---")
    print(f"IP: {ip}")
    print(f"City: {data.get('city')}")
    print(f"Region: {data.get('region')}")
    print(f"Country: {data.get('country')}")
    print(f"Organization: {data.get('org')}")
    print("----------------------------------")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python threat_lookup.py <IP>")
    else:
        check_ip(sys.argv[1])
