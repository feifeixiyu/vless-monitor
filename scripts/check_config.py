import json
p = "/etc/v2raya/config.json"   
c = json.load(open(p))
for i in c.get("inbounds", []):
    print("inbound :", i.get("protocol"), i.get("listen", "0.0.0.0"), i.get("port"), "tag=", i.get("tag"))
for o in c.get("outbounds", []):
    s = o.get("settings", {})
    hosts = [f'{v.get("address")}:{v.get("port")}' for v in s.get("vnext", []) + s.get("servers", [])]
    print("outbound:", o.get("protocol"), hosts, "tag=", o.get("tag"))
print("routing rules:", len(c.get("routing", {}).get("rules", [])))
