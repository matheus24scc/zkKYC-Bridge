from zkkyc_bridge import core

def test_commit_verify():
    attrs = {"name": "ana", "age": 30}
    comm, proof = core.commit(attrs)
    assert core.verify(proof)

def test_tamper():
    attrs = {"name": "ana"}
    _, proof = core.commit(attrs)
    proof["attributes"]["name"] = "evil"
    assert not core.verify(proof)

def test_deterministic():
    a = {"x": 1, "y": 2}; b = {"y": 2, "x": 1}
    assert core.commit(a)[0] == core.commit(b)[0]
