import sys
import os

print(f"\n{'='*80}")
print(f"🧪 [TEST_PINECONE] Pinecone Installation Test Script")
print(f"{'='*80}")

print(f"\n🔎 [TEST_1] Testing Pinecone module import")
print("=" * 60)

try:
    print(f"🔄 [IMPORT] Attempting to import pinecone module")
    import pinecone
    
    print(f"✅ [SUCCESS] pinecone module imported successfully")
    print(f"📍 [MODULE_INFO] Module details:")
    print(f"   ├─ Location: {pinecone.__file__}")
    print(f"   └─ Version: {pinecone.__version__ if hasattr(pinecone, '__version__') else 'N/A'}")
    
    # List all modules in pinecone
    print(f"\n📁 [PACKAGE_CONTENTS] Inspecting pinecone package contents")
    pinecone_dir = os.path.dirname(pinecone.__file__)
    print(f"   Package directory: {pinecone_dir}")
    contents = sorted(os.listdir(pinecone_dir))
    print(f"   Total items: {len(contents)}")
    print(f"\n   Contents of pinecone package:")
    for item in contents:
        print(f"   - {item}")
    
except Exception as e:
    print(f"❌ [IMPORT_FAILED] Failed to import pinecone module")
    print(f"   ├─ error_type: {type(e).__name__}")
    print(f"   └─ error_message: {e}")
    sys.exit(1)

print(f"\n{'='*60}")
print(f"🔎 [TEST_2] Testing pinecone.db_data submodule")
print("=" * 60)

try:
    print(f"🔄 [IMPORT] Attempting to import pinecone.db_data")
    import pinecone.db_data
    print(f"✅ [SUCCESS] pinecone.db_data module found and imported!")
except ModuleNotFoundError as e:
    print(f"❌ [NOT_FOUND] pinecone.db_data module NOT found!")
    print(f"\n🔍 [ANALYSIS] This version of pinecone-client doesn't have db_data module")
    print(f"   ├─ current_version: {getattr(pinecone, '__version__', 'unknown')}")
    print(f"   ├─ recommendation: Need to use a different approach or version")
    print(f"   └─ error: {e}")
    sys.exit(1)

print(f"\n{'='*80}")
print(f"🎉 [TEST_COMPLETE] All checks passed successfully!")
print(f"{'='*80}\n")

