import urllib.request
import zipfile
import os
import subprocess
import time

print("📥 Downloading Redis for Windows...")
url = "https://github.com/microsoftarchive/redis/releases/download/win-3.0.504/Redis-x64-3.0.504.zip"
zip_path = "redis-windows.zip"
extract_path = "redis-server"

try:
    # Download Redis
    urllib.request.urlretrieve(url, zip_path)
    print("✅ Downloaded Redis")
    
    # Extract
    print("📦 Extracting Redis...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_path)
    print("✅ Extracted Redis")
    
    # Clean up zip
    os.remove(zip_path)
    
    # Start Redis server
    print("🚀 Starting Redis server...")
    redis_exe = os.path.join(extract_path, "redis-server.exe")
    
    # Start Redis in background
    subprocess.Popen([redis_exe], 
                     creationflags=subprocess.CREATE_NEW_CONSOLE,
                     cwd=extract_path)
    
    print("✅ Redis server started!")
    print("📍 Redis is running on localhost:6379")
    print("⚠️  Keep the Redis console window open")
    print("\nTo stop Redis later, close the Redis console window")
    
    time.sleep(2)
    
    # Test connection
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('localhost', 6379))
    sock.close()
    
    if result == 0:
        print("\n🎉 Redis is responding on port 6379!")
    else:
        print("\n⚠️  Redis might still be starting up...")
        
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nPlease download Redis manually from:")
    print("https://github.com/microsoftarchive/redis/releases/download/win-3.0.504/Redis-x64-3.0.504.zip")
