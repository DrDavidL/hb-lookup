# Hemoglobin Electrophoresis Analysis Tool

A Streamlit-based web application for analyzing hemoglobin electrophoresis results and providing clinical interpretations based on established medical criteria.

## Features

- **Interactive Input Interface**: Easy-to-use form for entering hemoglobin percentages
- **Automated Analysis**: Pre-programmed rules for interpreting hemoglobin patterns
- **Clinical Interpretations**: Detailed explanations of possible conditions
- **Reference Ranges**: Normal values for comparison
- **Educational Content**: Comprehensive information about hemoglobinopathies
- **Recommendations**: Clinical guidance based on results

## Supported Hemoglobin Types

- HbA (Normal adult hemoglobin)
- HbA2 (Minor adult hemoglobin)
- HbF (Fetal hemoglobin)
- HbS (Sickle hemoglobin)
- HbC (Hemoglobin C variant)
- HbE (Hemoglobin E variant)
- HbD (Hemoglobin D variant)

## Conditions Analyzed

- Sickle Cell Trait and Disease
- β-Thalassemia Minor and Major
- Hemoglobin C Trait and Disease
- Hemoglobin E Trait and Disease
- Hereditary Persistence of Fetal Hemoglobin

## Installation

1. Clone this repository or download the files
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Streamlit application:
   ```bash
   streamlit run hemoglobin_analyzer.py
   ```

2. Open your web browser and navigate to the provided local URL (typically `http://localhost:8501`)

3. Enter the hemoglobin percentages in the input fields

4. Click "Analyze Hemoglobin" to get interpretations and recommendations

## Important Disclaimer

⚠️ **This tool is for educational and research purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for clinical decision-making.**

## Features Overview

### Input Validation
- Ensures total percentages don't exceed 100%
- Warns when total is significantly less than 100%
- Accepts decimal values for precision

### Analysis Engine
- Compares values against normal reference ranges
- Applies clinical interpretation rules
- Calculates confidence levels for diagnoses
- Generates appropriate recommendations

### Educational Content
- Detailed information about hemoglobin types
- Common hemoglobinopathies and their characteristics
- Clinical significance and management approaches

## Technical Details

- Built with Streamlit for the web interface
- Uses pandas for data handling
- Implements object-oriented design for the analysis engine
- Responsive layout with sidebar information

## Contributing

Feel free to contribute by:
- Adding new hemoglobin variants
- Improving interpretation rules
- Enhancing the user interface
- Adding more educational content

## License

This project is open source and available under the MIT License.