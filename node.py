from flask import Flask, request, jsonify
import sys

app = Flask(__name__)

memory_box = {}

@app.route("/put", methods=["PUT"])
def put_smth():
    body = request.get_json(silent=True)

    if not body:
        return jsonify({"msg": "nothing came"}), 400

    if "key" not in body:
        return jsonify({"msg": "key missing"}), 400

    memory_box[body["key"]] = body.get("value")
    return jsonify({"msg": "stored", "size": len(memory_box)}), 200


@app.route("/get", methods=["GET"])
def get_smth():
    k = request.args.get("key")

    if not k:
        return jsonify({"msg": "no key"}), 400

    if k not in memory_box:
        return jsonify({"msg": "no such key"}), 404

    return jsonify({"key": k, "value": memory_box[k]}), 200


if __name__ == "__main__":
    p = int(sys.argv[1])
    app.run(port=p)
