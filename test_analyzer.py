#!/usr/bin/env python3
"""
Test script for the Hemoglobin Analyzer
"""

from hemoglobin_analyzer import HemoglobinAnalyzer

def test_normal_values():
    """Test normal hemoglobin values"""
    analyzer = HemoglobinAnalyzer()
    
    # Normal adult values
    normal_values = {
        'A': 96.5,
        'A2': 2.8,
        'F': 0.7,
        'S': 0.0,
        'C': 0.0,
        'E': 0.0,
        'D': 0.0
    }
    
    results = analyzer.analyze_hemoglobin(normal_values)
    print("=== Normal Values Test ===")
    print(f"Interpretations: {len(results['interpretations'])}")
    print(f"Abnormal values: {len(results['abnormal_values'])}")
    print(f"Recommendations: {results['recommendations']}")
    print()

def test_sickle_cell_trait():
    """Test sickle cell trait pattern"""
    analyzer = HemoglobinAnalyzer()
    
    # Sickle cell trait values
    sct_values = {
        'A': 62.0,
        'A2': 3.2,
        'F': 1.8,
        'S': 33.0,
        'C': 0.0,
        'E': 0.0,
        'D': 0.0
    }
    
    results = analyzer.analyze_hemoglobin(sct_values)
    print("=== Sickle Cell Trait Test ===")
    print("Interpretations:")
    for interp in results['interpretations']:
        print(f"  - {interp['condition']} (Confidence: {interp['confidence']:.1f}%)")
    print(f"Abnormal values: {len(results['abnormal_values'])}")
    print()

def test_beta_thalassemia_minor():
    """Test beta thalassemia minor pattern"""
    analyzer = HemoglobinAnalyzer()
    
    # Beta thalassemia minor values
    btm_values = {
        'A': 92.5,
        'A2': 5.2,
        'F': 2.3,
        'S': 0.0,
        'C': 0.0,
        'E': 0.0,
        'D': 0.0
    }
    
    results = analyzer.analyze_hemoglobin(btm_values)
    print("=== Beta Thalassemia Minor Test ===")
    print("Interpretations:")
    for interp in results['interpretations']:
        print(f"  - {interp['condition']} (Confidence: {interp['confidence']:.1f}%)")
    print("Abnormal values:")
    for abnormal in results['abnormal_values']:
        print(f"  - {abnormal['type']}: {abnormal['value']}% ({abnormal['status']}, Normal: {abnormal['normal_range']})")
    print()

def test_sickle_cell_disease():
    """Test sickle cell disease pattern"""
    analyzer = HemoglobinAnalyzer()
    
    # Sickle cell disease values
    scd_values = {
        'A': 0.0,
        'A2': 3.8,
        'F': 8.2,
        'S': 88.0,
        'C': 0.0,
        'E': 0.0,
        'D': 0.0
    }
    
    results = analyzer.analyze_hemoglobin(scd_values)
    print("=== Sickle Cell Disease Test ===")
    print("Interpretations:")
    for interp in results['interpretations']:
        print(f"  - {interp['condition']} (Confidence: {interp['confidence']:.1f}%)")
        print(f"    Description: {interp['description']}")
    print("Recommendations:")
    for rec in results['recommendations']:
        print(f"  - {rec}")
    print()

if __name__ == "__main__":
    print("Testing Hemoglobin Analyzer\n")
    
    test_normal_values()
    test_sickle_cell_trait()
    test_beta_thalassemia_minor()
    test_sickle_cell_disease()
    
    print("All tests completed!")