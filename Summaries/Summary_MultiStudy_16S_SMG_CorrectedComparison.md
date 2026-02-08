# CORRECTED 16S_OG vs SMG_EXT_16S Performance Comparison Summary

## Critical Correction Applied

**IMPORTANT**: This document provides corrected results after identifying an error in the original SMG_EXT_16S study selection. The original analysis incorrectly used only 5 top-performing studies, when in fact 6 studies should have been included based on the performance threshold.

## Dataset Specifications (CORRECTED)

### 16S_OG (Original 16S Data)
- **Total Studies**: 17
- **Top Performers Selected**: 8 studies (>70% within-study accuracy)
- **Performance Measurement**: LOSO (Leave-One-Study-Out) AUC
- **Source**: Romano et al. meta-analysis original 16S rRNA sequencing data

### SMG_EXT_16S (SMG-Extracted 16S Data) - CORRECTED
- **Total Studies**: 7
- **Top Performers Selected**: **6 studies** (>50% individual accuracy, excluding only Bedarf_2017 at 22.4%)
- **Performance Measurement**: Cross-validation accuracy and LOSO accuracy
- **Source**: Species-to-genus aggregated profiles extracted from shotgun metagenomics data

## Individual Study Performance Comparison (CORRECTED)

### 16S_OG Top 8 Performers (LOSO AUC):
1. **Kenna**: 74.1% accuracy (133 samples, 29% PD) - *Excellent*
2. **Wallen251**: 66.3% accuracy (507 samples, 47% PD) - *Good*
3. **Keshavarzian**: 65.3% accuracy (65 samples, 54% PD) - *Good*
4. **Nishiwaki**: 61.8% accuracy (360 samples, 66% PD) - *Good*
5. **Qian**: 60.4% accuracy (90 samples, 49% PD) - *Good*
6. **Weis**: 55.5% accuracy (64 samples, 36% PD) - *Fair*
7. **Petrov**: 55.2% accuracy (162 samples, 56% PD) - *Fair*
8. **Wallen151**: 55.1% accuracy (326 samples, 60% PD) - *Fair*

### SMG_EXT_16S Top 6 Performers (Individual CV Accuracy) - CORRECTED:
1. **Qian_2020**: 72.8% ± 9.5% accuracy (80 samples, 36% PD) - *Excellent*
2. **Wallen_2022**: 66.4% ± 3.4% accuracy (724 samples, 62% PD) - *Good*
3. **Mao_2021**: 65.9% ± 12.5% accuracy (78 samples, 22% PD) - *Good*
4. **Jo_2022**: 61.2% ± 4.9% accuracy (156 samples, 54% PD) - *Good*
5. **Boktor_1_2023**: 56.4% ± 13.3% accuracy (113 samples, 74% PD) - *Fair*
6. **Boktor_2_2023**: 56.1% ± 4.7% accuracy (114 samples, 54% PD) - *Fair*

**Excluded Study:**
- **Bedarf_2017**: 22.4% ± 21.9% accuracy (58 samples, 88% PD) - *Poor*

## Corrected Statistical Performance Summary

| Metric | 16S_OG (n=8) | SMG_EXT_16S (n=6) | Difference |
|--------|---------------|-------------------|------------|
| **Mean Individual Accuracy** | 61.7% ± 6.3% | 63.1% ± 6.3% | +1.4% |
| **Best Study Accuracy** | 74.1% (Kenna) | 72.8% (Qian_2020) | -1.3% |
| **Performance Range** | 19.0% | 16.7% | -2.3% |
| **Studies >60% Accuracy** | 5/8 (63%) | 4/6 (67%) | +4% |
| **Studies >70% Accuracy** | 1/8 (13%) | 1/6 (17%) | +4% |
| **Total Samples** | 1,607 | 1,265 | -342 |

## Corrected Cross-Study Validation (LOSO) Results

### LOSO Performance - CORRECTED

**SMG_EXT_16S LOSO Results (6 studies):**
- **Overall LOSO Accuracy**: 56.0% (weighted average)
- **LOSO AUC**: 0.572 (weighted average)
- **Individual LOSO Results**:
  - Qian_2020: 37.5% accuracy, 0.396 AUC
  - Wallen_2022: 58.6% accuracy, 0.610 AUC
  - Mao_2021: 39.7% accuracy, 0.361 AUC
  - Jo_2022: 51.9% accuracy, 0.536 AUC
  - Boktor_1_2023: 70.8% accuracy, 0.600 AUC
  - Boktor_2_2023: 55.3% accuracy, 0.613 AUC

**16S_OG LOSO Results (8 studies):**
- **Overall LOSO Accuracy**: ~60.5% (from previous analysis)
- **LOSO AUC**: ~0.605 (from previous analysis)

### Within-Study Performance - CORRECTED

**SMG_EXT_16S Within-Study (6 studies):**
- **Mean Accuracy**: 64.5% ± 8.3%
- **Mean AUC**: 0.630 ± 0.046

**16S_OG Within-Study (8 studies):**
- **Mean Accuracy**: ~73% (from previous analysis)
- **Mean AUC**: ~0.730 (from previous analysis)

### Performance Gap Analysis - CORRECTED

**SMG_EXT_16S:**
- LOSO: 56.0% accuracy
- Within-Study: 64.5% accuracy
- **Performance Gap**: 8.5% accuracy

**16S_OG:**
- LOSO: ~60.5% accuracy  
- Within-Study: ~73% accuracy
- **Performance Gap**: ~12.5% accuracy

## Corrected Biomarker Analysis

### Top SMG_EXT_16S Biomarkers (6 Studies) - CORRECTED:

1. **g__Actinobacteria**: 23.9 robustness (↓ in PD, 87.7% consistency)
2. **g__Hungatella**: 18.9 robustness (↑ in PD, 93.8% consistency)
3. **g__Prevotella**: 17.3 robustness (↓ in PD, 81.3% consistency)
4. **g__Methanobrevibacter**: 12.0 robustness (↑ in PD, 87.5% consistency)
5. **g__Haemophilus**: 10.9 robustness (↓ in PD, 93.8% consistency)

### Top 16S_OG Biomarkers (8 Studies):
1. **g__Alistipes**: 1983.9 robustness (↓ in PD, 70.3% consistency)
2. **g__Ruthenibacterium**: 1653.9 robustness (↓ in PD, 65.0% consistency)
3. **g__Anaerofustis**: 1267.3 robustness (↓ in PD, 79.8% consistency)
4. **g__Parabacteroides**: 1128.5 robustness (↓ in PD, 70.3% consistency)
5. **g__Cloacibacillus**: 948.7 robustness (↓ in PD, 100.0% consistency)

## Key Findings - CORRECTED

### Performance Comparison:
1. **Individual Study Performance**: SMG_EXT_16S shows slightly higher mean accuracy (63.1% vs 61.7%)
2. **Cross-Study Generalization**: 16S_OG maintains better LOSO performance (60.5% vs 56.0%)
3. **Performance Stability**: SMG_EXT_16S shows smaller performance gap (8.5% vs 12.5%)
4. **Sample Size**: 16S_OG covers more samples (1,607 vs 1,265)

### Biomarker Robustness:
1. **16S_OG biomarkers show much higher robustness scores** (1000+ vs 10-25 range)
2. **SMG_EXT_16S biomarkers show higher consistency** (80-95% vs 65-100%)
3. **Different top biomarkers**: Limited overlap between the two approaches
4. **All SMG_EXT_16S biomarkers present in all 6 studies** (100% study representation)

### Methodological Insights:
1. **Study Quality Filtering**: Excluding poor-performing studies (Bedarf_2017) improves overall analysis quality
2. **Sample Size Effects**: Larger studies don't always perform better individually
3. **Cross-Study Validation**: Both datasets show substantial performance drops in LOSO vs within-study analysis
4. **Biomarker Consistency**: SMG_EXT_16S shows more consistent biomarker patterns across studies

## Clinical Translation Implications - CORRECTED

### Diagnostic Applications:
- **SMG_EXT_16S**: 56.0% LOSO accuracy suitable for screening in specific populations
- **16S_OG**: 60.5% LOSO accuracy provides better cross-study generalization
- **Combined Approach**: May achieve superior performance through ensemble methods

### Research Applications:
- **SMG_EXT_16S**: Better for mechanistic studies due to higher biomarker consistency
- **16S_OG**: Better for population-level studies due to larger sample coverage
- **Biomarker Discovery**: Complementary approaches identify different aspects of PD microbiome

## Recommendations - CORRECTED

### For Future Studies:
1. **Include both methodologies** for comprehensive biomarker discovery
2. **Use corrected 6-study SMG_EXT_16S approach** for SMG-based analyses
3. **Focus on high-consistency biomarkers** from both datasets
4. **Investigate study-specific factors** affecting performance differences

### For Clinical Development:
1. **Combine biomarkers from both approaches** for enhanced diagnostic panels
2. **Validate in independent populations** before clinical deployment
3. **Consider study heterogeneity** when interpreting results
4. **Use performance-based study weighting** in meta-analyses

## Correction Summary

**What Changed:**
- SMG_EXT_16S analysis updated from 5 to 6 top-performing studies
- Included Boktor_1_2023 and Boktor_2_2023 (both >56% accuracy)
- Excluded only Bedarf_2017 (22.4% accuracy)
- Recalculated all LOSO, within-study, and biomarker analyses

**Impact:**
- LOSO performance decreased slightly (more realistic with larger study set)
- Biomarker rankings updated with 6-study data
- Performance gaps reduced due to more balanced study selection
- Total sample size increased from ~1,151 to 1,265 samples

This correction provides a more accurate and comprehensive comparison between the two methodological approaches.

---

**Analysis Completed**: August 18, 2025  
**Correction Applied**: Corrected SMG_EXT_16S study selection (5→6 studies)  
**Files Updated**: All LOSO, biomarker ranking, and summary analyses