# Paper/report match of this deposit

- Paper: Pablo Ortega (first author) (2020). HYGRIP: Full-Stack Characterization of Neurobehavioral Signals (fNIRS, EEG, EMG, Force, and Breathing) During a Bimanual Grip Force Control Task. Frontiers in Neuroscience. https://doi.org/10.3389/fnins.2020.00919
- Association: confirmed (data statement: raw data (14 subjects) at a doi footnote (figshare hygrip) / deposit ReferencesAndLinks https://doi.org/10.6084/m9.figshare.12383639.v3 (hygrip. [...]; N: 14 healthy right-handed volunteers / deposit 14 sub-* folders, 14 recordings; task: unimanual dynamic grip force task (HYGRIP) / deposit TaskName handgrip; device: NIRScout (NIRx), 760/850 nm, 12.5 Hz, 12 channels per hemisphere / deposit NIRScout (NIRx), 12.5 Hz, 760/850; 24 pairs (table export, channel = column); authors: Ortega P, Zhao T, Faisal AA (Frontiers in Neuroscience) / deposit Authors: Ortega, Pablo; Zhao, Tong; Faisal, Aldo A).
- Match made by the facts lane against commit e629b1754d19972f15204052bfc76c398005e6d0; written into the deposit by the paperenrich writer lane (subagent 9150a19c).
- Licence of the copy used: CC-BY.
- Quotes are verbatim from the paper/report; quotes that the privacy screen flags are withheld (source/page kept).
- Verdicts: agree = same value; fill = stated by the paper/report, missing in the deposit; disagree = different value (the data are kept; see README Known issues).

| fact | deposit value | paper value | verdict | quote | source/page |
| --- | --- | --- | --- | --- | --- |
| device.make | NIRx | NIRx | agree | "fNIRS signals were recorded using a NIRScout system (NIRx Medizintechnik GmbH, Berlin, Germany)." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| device.model | NIRScout | NIRScout | agree | "fNIRS signals were recorded using a NIRScout system (NIRx Medizintechnik GmbH, Berlin, Germany)." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| device.wavelengths_nm | 760, 850 | 760, 850 | agree | "Two wavelengths ( wl1 = 760 nm, wl2 = 850 nm) continuous functional near-infrared spectroscopy (fNIRS) was used" | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| device.sampling_rate_hz | 12.5 | 12.5 | agree | "We used a total of 12 optodes per hemisphere (10 sources and eight detectors in total) sampling at 12.5 Hz." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.n_sources | 24 | 10 | disagree | "We used a total of 12 optodes per hemisphere (10 sources and eight detectors in total) sampling at 12.5 Hz." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.n_detectors | 24 | 8 | disagree | "We used a total of 12 optodes per hemisphere (10 sources and eight detectors in total) sampling at 12.5 Hz." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.n_channels | 24 | 24 | agree (note: the paper calls a source-detector pair an 'optode': 12 per hemisphere = 24 channels) | "An optode is a source-detector pair 3 cm apart from each other \|\| We used a total of 12 optodes per hemisphere (10 sources and eight detectors in total)" | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.sd_distance_mm | not stated | 30 | fill | "An optode is a source-detector pair 3 cm apart from each other" | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.system | Other (n/a) | 10-20 | fill | "Each hemispherical grid was centered around the corresponding 10-20 system C3 and C4 location." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.anchors_10_20 | not stated | C3, C4 | fill (note: C3/C4 located per subject at 20% of the pre-auricular distance from the midline; EEG reference Cz) | "Each hemispherical grid was centered around the corresponding 10-20 system C3 and C4 location." | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.holder | not stated | custom 3D-printed flexible-resin holder (5 x 5 grid per hemisphere, shared with EEG sensors) | fill | "A custom 3D printed (formlabs Form2, Formlabs Inc., Somerville, MA 02143 , USA) holder made of \|\| Each holder consisted of a 5 × 5 grid of circular holes whose centers were 1.5 cm apart" | doi:10.3389/fnins.2020.00919, page 4, paragraph 23 |
| placement.regions | not stated | bilateral motor cortex | fill | "arrangement covering the bilateral motor cortex" | doi:10.3389/fnins.2020.00919, page 4, paragraph 25 |
| participants.n | 14 | 14 | agree (note: Fourteen (N = 14) volunteers) | "healthy, right-handed volunteers participated in the production of thi s data set" | doi:10.3389/fnins.2020.00919, page 2, paragraph 6 |
| ethics (committee; protocol) | n/a | Imperial College London Research Ethics Committee | stated | "The studies involving human participants were reviewed and approved by Imperial College London Research Ethics Committee." | doi:10.3389/fnins.2020.00919, page 8, paragraph 62 |
| ethics (consent) | n/a | written informed consent from all participants | stated | "all participants gave their written informed consent" | doi:10.3389/fnins.2020.00919, page 8, paragraph 62 |
