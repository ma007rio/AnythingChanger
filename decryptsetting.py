def decrypt_wii_setting(input_file, output_file):
    key = 0x73B5DBFA
    
    with open(input_file, 'rb') as f:
        buf = bytearray(f.read())

    length = min(len(buf), 256)
    
    for i in range(length):
        buf[i] ^= (key & 0xff)
        
        key = ((key << 1) & 0xFFFFFFFF) | (key >> 31)

    with open(output_file, 'wb') as f:
        f.write(buf)

decrypt_wii_setting('setting.txt', 'decrypted.txt')
