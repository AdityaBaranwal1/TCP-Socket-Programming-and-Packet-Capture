#!/usr/bin/env python3
"""
Test script to verify the string processing logic
"""

def process_message(message):
    """Process message: swapcase then reverse"""
    swapped = message.swapcase()
    reversed_message = swapped[::-1]
    return reversed_message


def test_processing():
    """Test with the provided examples"""
    
    print("=" * 70)
    print("Testing String Processing Logic")
    print("=" * 70)
    
    # Test cases from in-proj.txt and out-proj.txt
    test_cases = [
        ("Eva, This Prof is amazing", "GNIZAMA SI FORp SIHt ,AVe"),
        ("Jets hardly win in any given year", "RAEY NEVIG YNA NI NIW YLDRAH STEj"),
        ("Madam In Eden, I'm Adam", "MADa M'i ,NEDe Ni MADAm"),
        ("a socket needs IP address and port", "TROP DNA SSERDDA pi SDEEN TEKCOS A"),
    ]
    
    all_passed = True
    
    for i, (input_str, expected_output) in enumerate(test_cases, 1):
        result = process_message(input_str)
        passed = result == expected_output
        all_passed = all_passed and passed
        
        status = "✓ PASS" if passed else "✗ FAIL"
        
        print(f"\nTest {i}: {status}")
        print(f"  Input:    '{input_str}'")
        print(f"  Expected: '{expected_output}'")
        print(f"  Got:      '{result}'")
        
        if not passed:
            print(f"  ERROR: Mismatch!")
            # Show character-by-character comparison
            print(f"  Expected length: {len(expected_output)}")
            print(f"  Got length:      {len(result)}")
    
    print("\n" + "=" * 70)
    if all_passed:
        print("✓ ALL TESTS PASSED - Logic is correct!")
    else:
        print("✗ SOME TESTS FAILED - Logic needs fixing")
    print("=" * 70)
    
    return all_passed


if __name__ == "__main__":
    test_processing()
