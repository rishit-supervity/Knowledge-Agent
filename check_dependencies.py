import subprocess
import sys

print(f"\n{'='*80}")
print(f"🔍 [CHECK_DEPENDENCIES] Dependency Verification Script")
print(f"{'='*80}")

venv_pip = "knowledge-agent\\backend\\venv\\Scripts\\pip.exe"
print(f"📍 [CONFIG] Virtual environment pip path:")
print(f"    └─ {venv_pip}")

print(f"\n🔎 [DEPENDENCY_1] Checking llama-index-vector-stores-pinecone")
print("=" * 60)

print(f"🚀 [SUBPROCESS] Running: pip show llama-index-vector-stores-pinecone")
result = subprocess.run([venv_pip, "show", "llama-index-vector-stores-pinecone"], 
                       capture_output=True, text=True)
print(f"✅ [SUBPROCESS] Command completed with return code: {result.returncode}")
print(result.stdout)
if result.stderr:
    print(f"⚠️ [STDERR] Errors detected:")
    print("Errors:", result.stderr)

print(f"\n{'='*60}")
print(f"🔎 [DEPENDENCY_2] Checking pinecone-client")
print("=" * 60)

print(f"🚀 [SUBPROCESS] Running: pip show pinecone-client")
result2 = subprocess.run([venv_pip, "show", "pinecone-client"], 
                        capture_output=True, text=True)
print(f"✅ [SUBPROCESS] Command completed with return code: {result2.returncode}")
print(result2.stdout)
if result2.stderr:
    print(f"⚠️ [STDERR] Errors detected:")
    print("Errors:", result2.stderr)

print(f"\n{'='*60}")
print(f"🔎 [DEPENDENCY_3] Checking pinecone (main package)")
print("=" * 60)

print(f"🚀 [SUBPROCESS] Running: pip show pinecone")
result3 = subprocess.run([venv_pip, "show", "pinecone"], 
                        capture_output=True, text=True)
print(f"📊 [RESULT] Command return code: {result3.returncode}")

if result3.returncode == 0:
    print(f"✅ [SUCCESS] Pinecone package is installed")
    print(result3.stdout)
else:
    print(f"❌ [NOT_FOUND] 'pinecone' package is NOT installed")
    print(result3.stdout)

print(f"\n{'='*80}")
print(f"✅ [CHECK_DEPENDENCIES] Dependency check completed")
print(f"{'='*80}\n")

