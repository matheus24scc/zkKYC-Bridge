import hashlib, json

def commit(attributes):
    canonical = json.dumps(attributes, sort_keys=True, ensure_ascii=False)
    commitment = hashlib.sha256(canonical.encode()).hexdigest()
    proof = {"commitment": commitment, "attributes": attributes}
    return commitment, proof

def verify(proof):
    attrs = proof.get("attributes", {})
    expected = proof.get("commitment")
    canonical = json.dumps(attrs, sort_keys=True, ensure_ascii=False)
    actual = hashlib.sha256(canonical.encode()).hexdigest()
    return actual == expected
