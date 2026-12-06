# Lab On Offensive Computer Security Final Project

## Using the Testing Environment

### Creating a self-signed TLS certificate for web.server.test

Execute the following PowerShell commands inside the test-environment folder to create a self-signed TLS certificate for web.server.test inside a folder named certs: 
1. New-Item -ItemType Directory -Force certs | Out-Null
2. openssl req -x509 -newkey rsa:2048 -sha256 -noenc -days 365 -keyout certs/certificate.key -out certs/certificate.crt -subj "/CN=web.server.test" -addext "subjectAltName=DNS:web.server.test" -addext "basicConstraints=critical,CA:FALSE"

If you get an error saying PowerShell couldn't find openssl.exe, try executing the steps below:

2. $openssl = "$env:ProgramFiles\Git\usr\bin\openssl.exe"
3. & $openssl req -x509 -newkey rsa:2048 -sha256 -noenc -days 365 -keyout certs/certificate.key -out certs/certificate.crt -subj "/CN=web.server.test" -addext "subjectAltName=DNS:web.server.test" -addext "basicConstraints=critical,CA:FALSE" 

### Running the testing environment using Docker

Start Docker Desktop and open PowerShell inside test-environment folder and run:
docker compose up -d --build

To test if DNS service is working for web.server.test, run:
docker compose exec client dig web.server.test A 

Check if you can see the IP adress of web.server.test which is 172.29.80.3 in the output

To test HTTPS connection, run:
docker compose exec client curl --fail --cacert /trusted-certs/certificate.crt https://web.server.test/

The output should be "This is web server!"

