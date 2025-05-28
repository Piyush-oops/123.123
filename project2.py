import random

def otp_gen(length=6):
    numbers = '0123456789'
    otp = ''
    for i in range(length):
        otp += random.choice(numbers)
    return otp

print(otp_gen())
