import hashlib
import json


def add(chain, payload):
    previous = chain[-1]["hash"] if chain else "0" * 64
    body = json.dumps({"previous":previous,"payload":payload},sort_keys=True,separators=(",",":"))
    return chain + [{"previous":previous,"payload":payload,
                     "hash":hashlib.sha256(body.encode()).hexdigest()}]


def valid(chain):
    previous = "0" * 64
    for block in chain:
        body = json.dumps({"previous":previous,"payload":block["payload"]},
                          sort_keys=True,separators=(",",":"))
        if block.get("previous") != previous or block.get("hash") != hashlib.sha256(body.encode()).hexdigest():
            return False
        previous = block["hash"]
    return True
