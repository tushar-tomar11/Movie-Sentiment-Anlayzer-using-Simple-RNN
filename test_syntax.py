#!/usr/bin/env python3
"""
Syntax test script for the Movie Sentiment Analyzer files
"""

import ast
import os

def test_file_syntax(file_path):
    """Test if a Python file has valid syntax"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            source = file.read()
        
        # Try to parse the AST
        ast.parse(source)
        print(f"✅ {file_path} - Syntax OK")
        return True
    except SyntaxError as e:
        print(f"❌ {file_path} - Syntax Error: {e}")
        return False
    except Exception as e:
        print(f"❌ {file_path} - Error: {e}")
        return False

def main():
    """Test all Python files for syntax errors"""
    print("🧪 Testing Movie Sentiment Analyzer Files for Syntax Errors")
    print("=" * 60)
    
    # Files to test (current working files)
    files_to_test = [
        "main_demo.py",
        "main.py",
        "run_app.py",
        "test_model.py",
        "batch_analysis.py"
    ]
    
    # Test each file
    results = []
    for file_path in files_to_test:
        if os.path.exists(file_path):
            result = test_file_syntax(file_path)
            results.append((file_path, result))
        else:
            print(f"⚠️  {file_path} - File not found")
            results.append((file_path, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SYNTAX TEST RESULTS")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"Total files tested: {total}")
    print(f"Files with valid syntax: {passed}")
    print(f"Files with syntax errors: {total - passed}")
    
    if passed == total:
        print("\n🎉 All files passed syntax validation!")
        print("✅ The application should run without syntax errors.")
    else:
        print(f"\n⚠️  {total - passed} file(s) have syntax errors.")
        print("Please fix the errors before running the application.")
    
    return passed == total

if __name__ == "__main__":
    main()
