'''from tinyec import registry
import secrets

curve=registry.get_curve("secp256r1")

alice_priv=secrets.randbelow(curve.field.n)
alice_pub=alice_priv*curve.g

bob_priv=secrets.randbelow(curve.field.n)
bob_pub=bob_priv*curve.g

alice_shared=alice_priv*bob_pub
bob_shared=bob_priv*alice_pub

print("alice shared secret:",alice_shared.x)
print("bob shared secret:",bob_shared.x)'''

from tinyec import registry
import secrets

curve=registry.get_curve("secp256r1")

priv_key=secrets.randbelow(curve.field.n)

pub_key=priv_key*curve.g

print("private key:",priv_key)
print("public key:(x={},y={})".format(pub_key.x,pub_key.y))
































