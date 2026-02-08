#!/usr/bin/env python3
"""
Test script to verify OCR installation and functionality
Run this script to check if all dependencies are properly installed.

Usage:
    python test_ocr.py
"""
import sys

def test_rapidocr():
    """Test RapidOCR installation and initialization"""
    try:
        from rapidocr_onnxruntime import RapidOCR
        print("✅ RapidOCR imported successfully")
        
        ocr = RapidOCR()
        print("✅ RapidOCR initialized successfully")
        return True
    except ImportError as e:
        print(f"❌ RapidOCR import failed: {e}")
        print("   Install with: pip install rapidocr-onnxruntime")
        return False
    except Exception as e:
        print(f"❌ RapidOCR initialization failed: {e}")
        return False

def test_easyocr():
    """Test EasyOCR installation (optional)"""
    try:
        import easyocr
        print("✅ EasyOCR imported successfully")
        return True
    except ImportError:
        print("ℹ️  EasyOCR not installed (optional)")
        return None
    except Exception as e:
        print(f"⚠️  EasyOCR error: {e}")
        return None

def test_opencv():
    """Test OpenCV installation"""
    try:
        import cv2
        print(f"✅ OpenCV imported successfully (version: {cv2.__version__})")
        return True
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        print("   Install with: pip install opencv-python")
        return False

def test_system_libs():
    """Test system library availability"""
    try:
        import ctypes
        libs = [
            'libxcb.so.1',
            'libGL.so.1',
            'libglib-2.0.so.0'
        ]
        print("\nSystem Libraries:")
        for lib in libs:
            try:
                ctypes.CDLL(lib)
                print(f"  ✅ {lib} found")
            except OSError:
                print(f"  ❌ {lib} NOT found")
                print(f"     Install via: apt-get install {lib.split('.')[0]}")
    except Exception as e:
        print(f"⚠️  Could not test system libraries: {e}")

def test_torch():
    """Test PyTorch installation"""
    try:
        import torch
        print(f"✅ PyTorch imported successfully (version: {torch.__version__})")
        print(f"   CPU available: {torch.cuda.is_available() == False}")
        return True
    except ImportError as e:
        print(f"❌ PyTorch import failed: {e}")
        return False

def test_docling():
    """Test Docling installation"""
    try:
        import docling
        print(f"✅ Docling imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Docling import failed: {e}")
        print("   Install with: pip install docling")
        return False

def main():
    """Main test runner"""
    print("=" * 60)
    print("Docling Service - Dependency Check")
    print("=" * 60)
    print()
    
    # Test system libraries
    test_system_libs()
    print()
    
    # Test Python packages
    print("Python Packages:")
    results = {
        'PyTorch': test_torch(),
        'OpenCV': test_opencv(),
        'Docling': test_docling(),
        'RapidOCR': test_rapidocr(),
        'EasyOCR': test_easyocr(),
    }
    
    print()
    print("=" * 60)
    print("Summary:")
    print("=" * 60)
    
    # Count results
    passed = sum(1 for v in results.values() if v is True)
    failed = sum(1 for v in results.values() if v is False)
    optional = sum(1 for v in results.values() if v is None)
    
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"ℹ️  Optional: {optional}")
    print()
    
    # Determine exit code
    if failed == 0:
        print("✅ All required tests passed! Ready to run Docling Service.")
        print()
        print("Next steps:")
        print("  1. Configure environment: cp .env.example .env")
        print("  2. Start service: bash run.sh")
        print("  3. Access UI: http://localhost:5001/ui")
        return 0
    else:
        print("❌ Some tests failed. Please install missing dependencies.")
        print()
        print("Quick fix:")
        print("  pip install -r requirements.txt")
        if 'libxcb' in str(results):
            print("  apt-get install libxcb1 libgl1 libglib2.0-0")
        return 1

if __name__ == "__main__":
    sys.exit(main())
