import streamlit as st
import pandas as pd
import numpy as np

# Hemoglobin analysis rules and interpretations
class HemoglobinAnalyzer:
    def __init__(self):
        # Normal reference ranges for adults
        self.normal_ranges = {
            'A': (95.0, 98.0),
            'A2': (2.0, 3.5),
            'F': (0.0, 2.0),
            'S': (0.0, 0.0),
            'C': (0.0, 0.0),
            'E': (0.0, 0.0),
            'D': (0.0, 0.0)
        }
        
        # Interpretation rules
        self.interpretation_rules = {
            'sickle_cell_trait': {'S': (8.0, 45.0), 'A': (55.0, 92.0)},
            'sickle_cell_disease': {'S': (80.0, 100.0), 'F': (2.0, 20.0)},
            'beta_thalassemia_minor': {'A2': (3.5, 8.0), 'F': (1.0, 5.0)},
            'beta_thalassemia_major': {'F': (70.0, 95.0), 'A2': (4.0, 10.0)},
            'hb_c_trait': {'C': (25.0, 45.0), 'A': (55.0, 75.0)},
            'hb_c_disease': {'C': (90.0, 100.0)},
            'hb_e_trait': {'E': (25.0, 35.0), 'A': (65.0, 75.0)},
            'hb_e_disease': {'E': (90.0, 100.0)},
            'hereditary_persistence_hbf': {'F': (15.0, 35.0), 'A': (65.0, 85.0)}
        }
    
    def analyze_hemoglobin(self, hb_values):
        """Analyze hemoglobin values and provide interpretation"""
        results = {
            'interpretations': [],
            'abnormal_values': [],
            'recommendations': []
        }
        
        # Check for abnormal values
        for hb_type, value in hb_values.items():
            if value > 0:  # Only check types that are present
                normal_min, normal_max = self.normal_ranges.get(hb_type, (0, 100))
                if value < normal_min or value > normal_max:
                    results['abnormal_values'].append({
                        'type': hb_type,
                        'value': value,
                        'normal_range': f"{normal_min}-{normal_max}%",
                        'status': 'High' if value > normal_max else 'Low'
                    })
        
        # Check interpretation rules
        for condition, criteria in self.interpretation_rules.items():
            matches = 0
            total_criteria = len(criteria)
            
            for hb_type, (min_val, max_val) in criteria.items():
                if hb_type in hb_values:
                    if min_val <= hb_values[hb_type] <= max_val:
                        matches += 1
            
            # If most criteria match, suggest the condition
            if matches >= total_criteria * 0.8:  # 80% match threshold
                confidence = (matches / total_criteria) * 100
                results['interpretations'].append({
                    'condition': condition.replace('_', ' ').title(),
                    'confidence': confidence,
                    'description': self.get_condition_description(condition)
                })
        
        # Generate recommendations
        results['recommendations'] = self.generate_recommendations(hb_values, results)
        
        return results
    
    def get_condition_description(self, condition):
        """Get detailed description for each condition"""
        descriptions = {
            'sickle_cell_trait': "A genetic condition where a person carries one copy of the sickle cell gene. Usually asymptomatic but may cause complications under extreme conditions.",
            'sickle_cell_disease': "A serious inherited blood disorder where red blood cells become misshapen and break down, causing pain, anemia, and organ damage.",
            'beta_thalassemia_minor': "A mild form of thalassemia causing slight anemia. Carriers usually have no symptoms but may pass the gene to children.",
            'beta_thalassemia_major': "A severe form of thalassemia requiring regular blood transfusions and iron chelation therapy.",
            'hb_c_trait': "Carrying one copy of the hemoglobin C gene. Usually causes no symptoms but may cause mild anemia.",
            'hb_c_disease': "Having two copies of the hemoglobin C gene, causing mild to moderate anemia and possible spleen enlargement.",
            'hb_e_trait': "Carrying one copy of the hemoglobin E gene. Common in Southeast Asian populations, usually asymptomatic.",
            'hb_e_disease': "Having two copies of the hemoglobin E gene, causing mild anemia.",
            'hereditary_persistence_hbf': "A benign condition where fetal hemoglobin persists into adulthood, often protective against sickle cell disease."
        }
        return descriptions.get(condition, "Condition requires further evaluation by a healthcare professional.")
    
    def generate_recommendations(self, hb_values, results):
        """Generate clinical recommendations based on results"""
        recommendations = []
        
        if results['abnormal_values']:
            recommendations.append("Consult with a hematologist for detailed evaluation")
            recommendations.append("Consider family screening if genetic condition is suspected")
        
        if any('sickle' in interp['condition'].lower() for interp in results['interpretations']):
            recommendations.append("Genetic counseling recommended")
            recommendations.append("Avoid situations that may trigger sickling (dehydration, extreme temperatures)")
        
        if any('thalassemia' in interp['condition'].lower() for interp in results['interpretations']):
            recommendations.append("Monitor iron levels regularly")
            recommendations.append("Consider prenatal counseling for family planning")
        
        if not results['interpretations'] and not results['abnormal_values']:
            recommendations.append("Results appear within normal limits")
            recommendations.append("Continue routine healthcare monitoring")
        
        return recommendations

def main():
    st.set_page_config(
        page_title="Hemoglobin Analysis Tool",
        page_icon="🩸",
        layout="wide"
    )
    
    st.title("🩸 Hemoglobin Electrophoresis Analysis Tool")
    st.markdown("---")
    
    # Sidebar with information
    with st.sidebar:
        st.header("📋 About This Tool")
        st.markdown("""
        This tool analyzes hemoglobin electrophoresis results and provides interpretations based on established clinical criteria.
        
        **Common Hemoglobin Types:**
        - **HbA**: Normal adult hemoglobin
        - **HbA2**: Minor adult hemoglobin
        - **HbF**: Fetal hemoglobin
        - **HbS**: Sickle hemoglobin
        - **HbC**: Hemoglobin C variant
        - **HbE**: Hemoglobin E variant
        - **HbD**: Hemoglobin D variant
        
        **⚠️ Disclaimer:**
        This tool is for educational purposes only and should not replace professional medical advice.
        """)
    
    # Main content
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📊 Enter Hemoglobin Values")
        st.markdown("Enter the percentage values for each hemoglobin type:")
        
        # Input fields for hemoglobin types
        hb_values = {}
        
        hb_a = st.number_input("HbA (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_a")
        hb_values['A'] = hb_a
        
        hb_a2 = st.number_input("HbA2 (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_a2")
        hb_values['A2'] = hb_a2
        
        hb_f = st.number_input("HbF (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_f")
        hb_values['F'] = hb_f
        
        hb_s = st.number_input("HbS (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_s")
        hb_values['S'] = hb_s
        
        hb_c = st.number_input("HbC (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_c")
        hb_values['C'] = hb_c
        
        hb_e = st.number_input("HbE (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_e")
        hb_values['E'] = hb_e
        
        hb_d = st.number_input("HbD (%)", min_value=0.0, max_value=100.0, value=0.0, step=0.1, key="hb_d")
        hb_values['D'] = hb_d
        
        # Calculate total percentage
        total_percentage = sum(hb_values.values())
        
        st.markdown(f"**Total Percentage: {total_percentage:.1f}%**")
        
        if total_percentage > 100:
            st.error("⚠️ Total percentage cannot exceed 100%")
        elif total_percentage < 95 and total_percentage > 0:
            st.warning("⚠️ Total percentage is less than 95%. Please verify your values.")
    
    with col2:
        st.header("🔬 Analysis Results")
        
        if st.button("🔍 Analyze Hemoglobin", type="primary"):
            if total_percentage <= 100 and total_percentage > 0:
                analyzer = HemoglobinAnalyzer()
                results = analyzer.analyze_hemoglobin(hb_values)
                
                # Display interpretations
                if results['interpretations']:
                    st.subheader("🎯 Possible Interpretations")
                    for interp in results['interpretations']:
                        with st.expander(f"{interp['condition']} (Confidence: {interp['confidence']:.0f}%)"):
                            st.write(interp['description'])
                else:
                    st.success("✅ No specific hemoglobinopathy patterns detected")
                
                # Display abnormal values
                if results['abnormal_values']:
                    st.subheader("⚠️ Abnormal Values")
                    abnormal_df = pd.DataFrame(results['abnormal_values'])
                    st.dataframe(abnormal_df, use_container_width=True)
                
                # Display recommendations
                if results['recommendations']:
                    st.subheader("💡 Recommendations")
                    for rec in results['recommendations']:
                        st.write(f"• {rec}")
                
                # Display reference ranges
                st.subheader("📋 Normal Reference Ranges")
                ref_data = []
                for hb_type, (min_val, max_val) in analyzer.normal_ranges.items():
                    ref_data.append({
                        'Hemoglobin Type': f"Hb{hb_type}",
                        'Normal Range (%)': f"{min_val} - {max_val}",
                        'Your Value (%)': hb_values.get(hb_type, 0.0)
                    })
                
                ref_df = pd.DataFrame(ref_data)
                st.dataframe(ref_df, use_container_width=True)
                
            else:
                st.error("Please enter valid hemoglobin values before analyzing.")
    
    # Educational content
    st.markdown("---")
    st.header("📚 Educational Information")
    
    tab1, tab2, tab3 = st.tabs(["Hemoglobin Types", "Common Conditions", "Clinical Significance"])
    
    with tab1:
        st.markdown("""
        ### Hemoglobin Types and Their Significance
        
        **Normal Hemoglobins:**
        - **HbA (α2β2)**: The predominant hemoglobin in healthy adults (95-98%)
        - **HbA2 (α2δ2)**: Minor component in adults (2-3.5%)
        - **HbF (α2γ2)**: Fetal hemoglobin, normally <2% in adults
        
        **Variant Hemoglobins:**
        - **HbS**: Results from β-globin mutation causing sickling
        - **HbC**: Common in West African populations
        - **HbE**: Prevalent in Southeast Asian populations
        - **HbD**: Found in various populations worldwide
        """)
    
    with tab2:
        st.markdown("""
        ### Common Hemoglobinopathies
        
        **Sickle Cell Disorders:**
        - **Sickle Cell Trait (AS)**: 8-45% HbS, usually asymptomatic
        - **Sickle Cell Disease (SS)**: >80% HbS, severe symptoms
        
        **Thalassemias:**
        - **β-Thalassemia Minor**: Elevated HbA2 (3.5-8%), mild anemia
        - **β-Thalassemia Major**: High HbF (70-95%), severe anemia
        
        **Other Variants:**
        - **HbC Trait/Disease**: Mild anemia, possible splenomegaly
        - **HbE Trait/Disease**: Common in Southeast Asia, mild symptoms
        """)
    
    with tab3:
        st.markdown("""
        ### Clinical Significance and Management
        
        **Screening Importance:**
        - Newborn screening programs detect early hemoglobinopathies
        - Carrier screening important for family planning
        - Prenatal diagnosis available for at-risk couples
        
        **Management Considerations:**
        - **Sickle Cell Disease**: Hydroxyurea, blood transfusions, bone marrow transplant
        - **Thalassemia Major**: Regular transfusions, iron chelation
        - **Trait Carriers**: Usually no treatment needed, genetic counseling important
        
        **Complications to Monitor:**
        - Vaso-occlusive crises in sickle cell disease
        - Iron overload in transfusion-dependent patients
        - Organ damage from chronic anemia
        """)

if __name__ == "__main__":
    main()