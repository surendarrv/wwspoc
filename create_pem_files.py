#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Create PEM files from PFX with correct password handling
"""

from OpenSSL import crypto
import os

def create_pem_files():
    """Create PEM files from PFX"""
    
    # PFX file details
    pfx_file = 'api-client-internaluse.betasys.com.pfx'
    password = 'R3f1n1t1v$123'
    
    print('Converting PFX to PEM files...')
    print('PFX file:', pfx_file)
    print('Password:', password)
    print('-' * 50)
    
    try:
        # Read PFX file
        with open(pfx_file, 'rb') as f:
            pfx_data = f.read()
        
        print('✓ PFX file read successfully')
        print('File size:', len(pfx_data), 'bytes')
        
        # Load PFX with password
        p12 = crypto.load_pkcs12(pfx_data, password)
        
        # Get certificate and private key
        cert = p12.get_certificate()
        private_key = p12.get_privatekey()
        
        print('✓ PFX file loaded successfully')
        
        # Extract certificate (PEM)
        print('Step 1: Extracting certificate...')
        cert_pem = crypto.dump_certificate(crypto.FILETYPE_PEM, cert)
        with open('certificate_new.pem', 'wb') as f:
            f.write(cert_pem)
        print('✓ Certificate saved to certificate_new.pem')
        print('  Size:', len(cert_pem), 'bytes')
        
        # Extract private key (PEM)
        print('Step 2: Extracting private key...')
        key_pem = crypto.dump_privatekey(crypto.FILETYPE_PEM, private_key)
        with open('private_key_new.pem', 'wb') as f:
            f.write(key_pem)
        print('✓ Private key saved to private_key_new.pem')
        print('  Size:', len(key_pem), 'bytes')
        
        # Create password-free private key
        print('Step 3: Creating password-free private key...')
        try:
            # Load the private key
            private_key_obj = crypto.load_privatekey(crypto.FILETYPE_PEM, key_pem)
            # Export without password
            key_no_pass = crypto.dump_privatekey(crypto.FILETYPE_PEM, private_key_obj)
            with open('private_key_no_password_new.pem', 'wb') as f:
                f.write(key_no_pass)
            print('✓ Password-free private key saved to private_key_no_password_new.pem')
            print('  Size:', len(key_no_pass), 'bytes')
        except Exception as e:
            print('⚠️  Could not create password-free key:', str(e))
        
        # Display certificate info
        print('\nCertificate Information:')
        print('  Subject:', cert.get_subject())
        print('  Issuer:', cert.get_issuer())
        print('  Serial:', cert.get_serial_number())
        print('  Valid From:', cert.get_notBefore())
        print('  Valid Until:', cert.get_notAfter())
        
        print('\n✓ Conversion completed successfully!')
        print('Files created:')
        print('- certificate_new.pem')
        print('- private_key_new.pem')
        print('- private_key_no_password_new.pem')
        
        return True
        
    except Exception as e:
        print('✗ Error during conversion:', str(e))
        print('Error type:', type(e).__name__)
        
        # Try with different password variations
        print('\nTrying alternative password formats...')
        passwords_to_try = [
            'R3f1n1t1v$123',
            'R3f1n1t1v123',
            'R3f1n1t1v',
            'R3f1n1t1v$',
            'R3f1n1t1v#123'
        ]
        
        for pwd in passwords_to_try:
            try:
                print('Trying password:', pwd)
                p12 = crypto.load_pkcs12(pfx_data, pwd)
                print('✓ Success with password:', pwd)
                
                # Extract with this password
                cert = p12.get_certificate()
                private_key = p12.get_privatekey()
                
                # Save certificate
                cert_pem = crypto.dump_certificate(crypto.FILETYPE_PEM, cert)
                with open('certificate_new.pem', 'wb') as f:
                    f.write(cert_pem)
                
                # Save private key
                key_pem = crypto.dump_privatekey(crypto.FILETYPE_PEM, private_key)
                with open('private_key_new.pem', 'wb') as f:
                    f.write(key_pem)
                
                # Save password-free key
                key_no_pass = crypto.dump_privatekey(crypto.FILETYPE_PEM, private_key)
                with open('private_key_no_password_new.pem', 'wb') as f:
                    f.write(key_no_pass)
                
                print('✓ Files created successfully with password:', pwd)
                return True
                
            except Exception as e2:
                print('✗ Failed with password:', pwd, '-', str(e2))
                continue
        
        return False

if __name__ == "__main__":
    create_pem_files()
