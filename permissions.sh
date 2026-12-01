#!/bin/bash

mkdir -p ShieldNet_Data

touch ShieldNet_Data/public.txt
touch ShieldNet_Data/private.txt

echo "Public information" > ShieldNet_Data/public.txt
echo "Private information" > ShieldNet_Data/private.txt

chmod 644 ShieldNet_Data/public.txt
chmod 600 ShieldNet_Data/private.txt

echo "File permissions configured successfully!"
ls -l ShieldNet_Data