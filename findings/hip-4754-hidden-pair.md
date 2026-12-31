---
id: hip-4754-hidden-pair
name: "A possible fourth star in HIP 4754"
short_description: "Two faint stars appear to share the path of one known companion."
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
  fov_arcsec: 180
  survey: dss2
  crosshair: true
  figure: "findings/assets/hip-4754-hidden-pair/profiles.webp"
  figure_caption: "Two bright bands flank the predicted center on five nights. Below, the Keck points follow curves predicted from 60 other measurements."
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
      label: "Plot six nights of Keck data and the 347-day orbit"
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

Every 347 days, the bright star in HIP 4754 completes an orbit around a surprisingly heavy companion. In archived Keck spectra, I see two faint stars moving together along the companion’s predicted path. If the wider neighbor is bound to them, that makes four stars.

## Introduction

[Latham et al.](https://doi.org/10.1086/341384) measured the orbit from the bright star’s spectrum. [Schaeuble and King](https://doi.org/10.1086/664618) later saw a second set of lines, and [Horch et al.](https://doi.org/10.3847/1538-3881/aaf87e) imaged a neighbor far outside that orbit. The question here is whether the close companion, called Ab, has two spectra of its own.

## Methods

I extracted 32 infrared exposures taken on six nights, subtracted a model of the bright star and searched all pairs of Doppler shifts of a cool dwarf’s spectrum. I repeated the search on separate exposures and a narrower slice of the detector, then tested a single rotating star and a reversed template. I predicted Ab’s velocity separately using 39 historical and 21 Gaia measurements of the bright star.

## Results

On five nights, two peaks straddle the predicted velocity of Ab. Their separation ranges from 28 to 69 km/s. If the stars have similar masses, their midpoint traces the motion of the pair. It matches the prediction to 1.1 km/s RMS. Even choosing the closer peak each night gives a 26 km/s RMS error.

| Night (UT) | Cool signals (km/s) | Midpoint (km/s) | Prediction (km/s) |
| --- | ---: | ---: | ---: |
| 17 Jul 2002 | −113, −45 | −79 | −78 |
| 14 Dec 2002 | −115, −87 | −101 | −101 |
| 14 Jun 2003 | −103, −44 | −74 | −75 |
| 8 Sep 2003 | −123, −57 | −90 | −89 |
| 28 Jan 2004 | −96 blended | — | −98 |
| 22 Jul 2004 | −101, −65 | −83 | −85 |

The table rounds each measurement independently. In January the signals blend into one feature. Calibration and template choice can shift velocities by several km/s.

## Discussion

The two peaks persist when the wide neighbor should be well outside the slit. One June peak overlaps the bright star, and September is sensitive to which wavelengths are used. The evidence favors a close pair inside Ab. Further infrared observations that trace both stars exchanging velocities around the predicted center would establish their inner orbit.

*Atlearia used AI assistance for the data reduction, literature search and checks. The reductions share the same Keck exposures.*
