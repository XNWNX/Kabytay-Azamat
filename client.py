import requests

node_list = [
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002",
    "http://127.0.0.1:5003"
]

def write(key, value):
    ok = 0

    for n in node_list:
        try:
            r = requests.put(
                n + "/put",
                json={"key": key, "value": value}
            )
            if r.status_code == 200:
                ok += 1
        except:
            print("node down:", n)

    print("write finished,", ok, "nodes replied")


def read(key):
    for n in node_list:
        try:
            r = requests.get(
                n + "/get",
                params={"key": key}
            )
            if r.status_code == 200:
                print("read from", n)
                print(r.json())
                return
        except:
            pass

    print("could not read data")


if __name__ == "__main__":
    write("example", "hello world")
    read("example")
