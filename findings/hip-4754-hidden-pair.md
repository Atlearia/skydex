---
id: hip-4754-hidden-pair
name: "Two stars inside the unseen companion of HIP 4754"
short_description: "Keck spectra reveal two faint stars moving around the companion’s predicted center."
claim: "I identify two moving cool-star spectra in the 347-day companion of HIP 4754, evidence for one additional stellar component in the known hierarchy."
claim_type: new discovery
kind: multiple-star
uat: ["Spectroscopic binary stars", "Multiple stars", "Radial velocity"]
moving: false
discoverer: "Atlearia (@Atlearia)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 48
  survey: dss2
  crosshair: true
  figure: "findings/assets/hip-4754-hidden-pair/profiles.webp"
  figure_caption: "Each blue curve measures how well a cool-star spectrum matches at different speeds after subtracting the bright star. Triangles mark the fitted velocities. The dashed line predicts the center of the pair from independent data."
coords:
  ra_deg: 15.27709689
  dec_deg: 16.37265459
  epoch_mjd: null
identifiers:
  - "HIP 4754"
  - "G 33-30"
  - "BD+15 150"
  - "TIC 414924245"
  - "Gaia DR3 2784436540766645760"
  - "Gaia DR4 2784436545062394112"
  - "WDS 01011+1622"
  - "SB9 1671"
  - "2MASS J01010652+1622214"
summary_rows:
  - label: "Two faint spectra"
    value: "5 of 6 nights"
    dim: "Keck, 2002–2004"
  - label: "Velocity separation"
    value: "28–69 km/s"
  - label: "Midpoint prediction error"
    value: "1.1 km/s RMS"
    dim: "5 split nights"
reproduce:
  command: "python3 findings/code/hip-4754-hidden-pair/orbit.py"
  files:
    - path: findings/code/hip-4754-hidden-pair/README.md
      label: "How to reproduce the measurements and read the tables"
    - path: findings/code/hip-4754-hidden-pair/PRIOR.md
      label: "Earlier detections, source checks and limits on priority"
    - path: findings/code/hip-4754-hidden-pair/ads.csv
      label: "NASA ADS searches with result counts and rerun links"
    - path: findings/code/hip-4754-hidden-pair/frames.csv
      label: "100 public Keck archive identifiers and observing metadata"
    - path: findings/code/hip-4754-hidden-pair/extract.py
      label: "Fetch the original images and extract the spectra in two apertures"
    - path: findings/code/hip-4754-hidden-pair/measure.py
      label: "Find both velocities and repeat the control tests"
    - path: findings/code/hip-4754-hidden-pair/orbit.py
      label: "Predict the companion velocity without using the Keck data"
    - path: findings/code/hip-4754-hidden-pair/figure.py
      label: "Draw the figure from the measured profiles"
    - path: findings/code/hip-4754-hidden-pair/measurements.csv
      label: "Six nights of Keck velocity measurements"
    - path: findings/code/hip-4754-hidden-pair/profiles.csv
      label: "Measured correlation versus velocity"
    - path: findings/code/hip-4754-hidden-pair/grid.csv
      label: "Split exposures, wavelength checks, reverse template and rotation tests"
    - path: findings/code/hip-4754-hidden-pair/primary.csv
      label: "39 historical and 21 Gaia DR4 primary velocities"
  data_inputs: "Public KOA NIRSPEC level 0 files listed in frames.csv, Gaia DR4 source 2784436545062394112 and Latham et al. (2002), VizieR J/AJ/124/1144. The README gives the raw-image command."
credit:
  observed_by: "Keck/NIRSPEC programs of Heasley and Prato, ESA Gaia/DPAC and Latham et al."
  measured_by: "Atlearia"
  found_by: "Atlearia"
data:
  survey: "Keck/NIRSPEC, Gaia RVS and historical radial velocities"
  release: "Keck Observatory Archive 2002–2004, Gaia DR4 and Latham et al. 2002"
  usage_rules: "Public archival data. Credit the original observers, W. M. Keck Observatory, NExScI, NASA, ESA Gaia/DPAC and CDS."
known_check:
  date: "2026-12-30"
  sources: ["NASA ADS/SciX", "SIMBAD", "VizieR", "SB9", "WDS", "Multiple Star Catalog", "Gaia DR4", "GAMS", "Skydex"]
  result: "An earlier double-line report and a separate wide neighbor are known. I found no previous identification of two cool spectra within Ab. See PRIOR.md for limits."
reported_to: "not yet"
---

## Plain-language summary

Astronomers knew the bright star in HIP 4754 takes about 347 days to orbit a surprisingly heavy companion. In archived Keck spectra, I find two faint stars sharing that companion’s motion. Counting the much wider neighbor would bring the system to four stars if all are bound.

## Introduction

[Latham et al.](https://doi.org/10.1086/341384) measured the orbit from the bright star’s spectrum. [Schaeuble and King](https://doi.org/10.1086/664618) later saw a second set of lines, and [Horch et al.](https://doi.org/10.3847/1538-3881/aaf87e) imaged a neighbor far outside that orbit. The question here is whether the close companion, called Ab, has two spectra of its own.

## Methods

I extracted 32 infrared exposures taken on six nights, subtracted a model of the bright star and searched all pairs of Doppler shifts of a cool dwarf’s spectrum. I repeated the search on separate exposures and a narrower slice of the detector, then tested a single rotating star and a reversed template. I predicted Ab’s velocity separately using 39 historical and 21 Gaia measurements of the bright star.

## Results

Two peaks recur on five nights, separated by 28–69 km/s. Assuming similar masses, their midpoint tracks Ab’s predicted speed to 1.1 km/s RMS. Even picking the closer individual peak each night misses by 26 km/s RMS.

| Night (UT) | Cool velocities (km/s) | Predicted center (km/s) |
| --- | ---: | ---: |
| 17 Jul 2002 | −113, −45 | −78 |
| 14 Dec 2002 | −115, −87 | −101 |
| 14 Jun 2003 | −103, −44 | −75 |
| 8 Sep 2003 | −123, −57 | −89 |
| 28 Jan 2004 | −96 blended | −98 |
| 22 Jul 2004 | −101, −65 | −85 |

The January data support one blended feature. Calibration and template choice can shift velocities by several km/s.

## Discussion

The two peaks persist when the wide neighbor should be well outside the slit. One June peak overlaps the bright star, and September is sensitive to which wavelengths are used. The evidence favors a close pair inside Ab. Further infrared observations that trace both stars exchanging velocities around the predicted center would establish their inner orbit.

*Atlearia used AI assistance for the data reduction, literature search and checks. The reductions share the same Keck exposures.*
