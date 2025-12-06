import random as rand
rlu="QWERTYUIOPASDFGHJKLZXCVBNM"
rll="qwertyuiopasdfghjklzxcvbnm"
rsc="!@#$%^&*()_+-={}|:<>?/.,';][`~"
rnu="1234567890"
pas=""
for i in range(2):
    lu=rand.choice(rlu)
    ll=rand.choice(rll)
    sc=rand.choice(rsc)
    nu=rand.choice(rnu)
    pas=pas+lu+ll+sc+nu
print("i have thought of a password and the password is ",pas)