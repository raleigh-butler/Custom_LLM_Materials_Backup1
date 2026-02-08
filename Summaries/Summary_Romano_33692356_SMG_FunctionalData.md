# Romano Functional Data Summary

## Overview
The Romano dataset contains comprehensive functional annotation data from shotgun metagenomics.

## Functional Databases Included

### 1. KEGG Ortholog Groups (KOs)
- **Function**: Specific enzyme/protein functions
- **Format**: K00001, K00002, etc.
- **Use**: Gene-level functional analysis
- **Example**: K00001 = alcohol dehydrogenase [EC:1.1.1.1]

### 2. KEGG Modules
- **Function**: Functional pathway modules
- **Format**: M00001, M00002, etc.
- **Use**: Pathway-level functional analysis
- **Example**: M00001 = Glycolysis (Embden-Meyerhof pathway)

### 3. KEGG Pathways
- **Function**: High-level metabolic pathways
- **Format**: ko00010, ko00020, etc.
- **Use**: System-level metabolic analysis
- **Example**: ko00010 = Glycolysis / Gluconeogenesis

### 4. Gut-Brain Modules (GBM)
- **Function**: Gut-brain axis specific functions
- **Format**: MGB001, MGB002, etc.
- **Use**: Neurological relevance analysis
- **Example**: MGB001 = GABA production pathway

### 5. Gut Metabolic Modules (GMM)
- **Function**: Gut-specific metabolic functions
- **Format**: MF0020, MF0021, etc.
- **Use**: Gut microbiome metabolic analysis
- **Example**: MF0020 = Complex carbohydrate degradation

## Parkinson's Disease Relevance

### High-Priority Functional Categories:
1. **Short-Chain Fatty Acid (SCFA) Production**
   - Butyrate, acetate, propionate synthesis
   - Neuroprotective effects
   - Anti-inflammatory properties

2. **Neurotransmitter Metabolism**
   - GABA, serotonin, dopamine pathways
   - Direct gut-brain signaling
   - Mood and motor function regulation

3. **Inflammation Modulation**
   - Immune system regulation
   - Neuroinflammation control
   - Gut barrier function

4. **Bile Acid Metabolism**
   - Secondary bile acid production
   - Gut-liver-brain axis
   - Metabolic signaling

## Usage Instructions

1. **Load the human-readable annotations**: `functional_annotations_human_readable.csv`
2. **Filter by relevance**: Focus on 'High' or 'Very High' PD_Relevance entries
3. **Cross-reference with abundance data**: Link functional IDs to abundance values
4. **Pathway analysis**: Group related functions for systems-level analysis

## Files Generated
- `functional_annotations_human_readable.csv`: Main annotation database
- `functional_data_summary.md`: This summary document
- `create_human_readable_functional_annotations.py`: Processing script

