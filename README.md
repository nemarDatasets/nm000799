[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000799-blue)](https://doi.org/10.82901/nemar.nm000799)

# HYGRIP: Full-Stack Characterization of Neurobehavioral Signals (fNIRS, EEG, EMG, Force, and Breathing) During a Bimanual Grip Force Control Task

The original source files are not part of this copy. They remain available from the figshare record (see Source).

In short: fNIRS, EEG, EMG, EOG, grip force and respiration during a grip force control task in healthy adults (Ortega et al. 2020).

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.3389%2Ffnins.2020.00919-blue)](https://doi.org/10.3389/fnins.2020.00919)

This is a derivative dataset: a BIDS 1.10 conversion of the public HYGRIP release (fNIRS as SNIRF, EEG/EMG/EOG as BrainVision, breathing as BIDS physiology). The authors low-pass filtered and downsampled the EEG, EMG, EOG (4 kHz to 1 kHz) and breathing (1 kHz to 50 Hz) signals before release; the fNIRS light intensity is at its acquisition rate of 12.5 Hz. The conversion itself applied no filter or resampling. Please cite the original release.

## Original description (repository metadata)

Complete data-set, that comprises the task signal (a dynamically varying force signal that is displayed visually), co-located brain signals in form of electroencephalography (EEG) and near-infrared spectroscopy (NIRS) that captures a higher spatial resolution oxygenation cortical response, the muscle activity of the grip muscles, the force generated at the grip sensor, as well as confounding sources, such as breathing and eye movement activity during a motor task. In total, 14 right-handed subjects performed a uni-manual dynamic grip force task within 25-50% of each hand's maximum voluntary contraction.

The grip force and the displayed task signal are described there but are not converted in this copy.

## Citation and contact

Ortega, Pablo, Zhao, Tong, Faisal, Aldo A. "hygrip.h5". https://figshare.com/articles/dataset/hygrip_h5/12383639. This deposit is a BIDS conversion of that release.

## Source

- Repository: figshare (figshare:12383639)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.12383639.v3
- URL: https://figshare.com/articles/dataset/hygrip_h5/12383639
- Creators (repository metadata): Ortega, Pablo; Zhao, Tong; Faisal, Aldo A
- Publication year: 2021
- Licence stated by the source: MIT (https://opensource.org/licenses/MIT)
- Associated paper: doi:10.3389/fnins.2020.00919 (HYGRIP: Full-Stack Characterization of Neurobehavioral Signals (fNIRS, EEG, EMG, Force, and Breathing) During a Bimanual Grip Force Control Task) [paper link (confirmed, reverse;title)]


## Licence and ethics status (2026-12-02)

- Licence recorded for this deposit: MIT, matching the MIT licence stated by the source record and recorded in dataset_description.json.
- Ethics approvals recorded in dataset_description.json: The studies involving human participants were reviewed and approved by Imperial College London Research Ethics Committee.


## At a glance

- 14 participants (`sub-p001` to `sub-p014`); 42 BIDS recordings in total across 3 synchronized streams per participant (14 fNIRS `.snirf` recordings at 12.5 Hz with 48 channels per recording [24 source-detector pairs x 2 wavelengths, 760 and 850 nm]; 14 BrainVision `.vhdr` EEG/EMG/EOG recordings at 1000 Hz with 29 channels per recording in 13 participants [24 EEG + 4 EMG + 1 EOG] and 28 channels in 1 participant without EOG [24 EEG + 4 EMG]; and 14 chest-strap breathing `*_recording-breathing_physio.tsv.gz` recordings at 50 Hz with 1 channel); task: `handgrip`; fNIRS device: NIRx NIRScout; EEG amplifier: Brain Products actiCHamp.

## Contents of this copy

- Recordings converted: 42 BIDS recordings across 14 subjects (14 fNIRS SNIRF runs, 5.298 h at 12.5 Hz, 48 channels/run; 14 BrainVision EEG/EMG/EOG runs, 5.313 h at 1000 Hz, 29 channels/run in 13 runs and 28 channels/run in 1 run; and 14 breathing physio runs, 5.442 h at 50 Hz).
- Source of all converted signals: the single HDF5 file hygrip.h5 of the release (one group per participant).
- Other files in the release, not converted (file type: count, from the census inventory): {'py': 4, 'png': 2, 'ipynb': 2, 'gitignore': 1, '': 1, 'yml': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): handgrip.
- Signal type: raw light intensity at 760 and 850 nm (release arrays oi1 and oi2); the derived oxy/dxy concentrations are not converted.
- BIDS channel types in the fNIRS files (channel count over all 14 fNIRS runs): {'NIRSCWAMPLITUDE': 672}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 14 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.
- Paper text on participants (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "Fourteen (N = 14, anonymized IDs from A to N) healthy, right-handed volunteers participated in the production of this data set."

## Conversion

- The fNIRS arrays of hygrip.h5 were written to SNIRF 1.1. The raw light-intensity arrays (oi1, oi2) became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The arrays carry no probe pair list, so source/detector indices are the channel numbers of the release (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). The codes of the oi1 events attribute became stim groups.
- single HDF5 file hygrip.h5 with one group per participant (A..N, 14 groups); per group oi1 / oi2 (24 x n raw light intensity) and oxy / dxy (24 x n, mol); root attributes oi1_sfreq = oi2_sfreq = 12.5, oi1_units / oi2_units '1', nirs_wl 'wl1[nm]=760,wl2[nm]=850', nirs_SD 'd[cm]=3', scalp_chan_name (24 channel names). Paper (Front Neurosci 2020, PMC7649364): "fNIRS was recorded using a NIRScout system (NIRx". The raw oi1/oi2 are converted; oxy/dxy are derived.
- Subject labels: the participants are labelled sub-p001 to sub-p014 in this copy. No source-code to BIDS-label mapping is included.
- The conversion did not filter, resample, crop or rescale the fNIRS signals. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- Notes from the readers: channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor; fs 12.5 Hz from @oi1_sfreq; signal arrays without a probe layout: source/detector indices are the channel numbers; stimulus names mapped to one spelling per trigger code (dataset config trial_type_map).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 370 events over the 14 fNIRS runs, one events.tsv per run: 164 left_hand, 164 right_hand and 42 session_begin_end (three per run). The EEG events.tsv files hold the same 370 events in the EEG time base.
- trial_type is assigned from the numeric release code: 0 = left_hand, 1 = right_hand, -1 = session_begin_end. Durations are not stored in the release.

## Known gaps

- 24 channels named by scalp position (scalp_chan_name, kept in the notes) without source/detector pairs: source/detector indices are the channel numbers; polar channel positions (scalp_chan_locs) not converted.
- oxy/dxy (HbO/HbR in mol, derived with DPF 5.98/7.54) and the grip force are not converted. The EEG with EMG and EOG, and the breathing belt, are included (sections 'EEG (added to this copy)' and 'Physiology (added to this copy)').
- group letters A..N are the participant labels of the release.
- event code -1 marks the session begin/end time-stamps; a separate 'relax' code is not used in the oi1 events (codes -1/0/1 only).

## EEG (added to this copy)

- 14 EEG recordings of 14 subjects were added under sub-*/eeg/, one per fNIRS run (task handgrip), from the release file hygrip.h5 (one group per participant). Total duration 5.313 h; sampling rate 1000.0 Hz.
- The eeg, emg and eog arrays of hygrip.h5 come from one amplifier (Brain Products actiCHamp; recorded at 4 kHz, low-pass filtered and downsampled to 1 kHz by the authors, paper Methods) and have the same sample count and the same event time stamps in every group, so each recording holds 24 EEG, 4 EMG and 1 EOG channel. The release holds arrays only (no EDF or BrainVision file), so the data were written as BrainVision (float32, microvolts).
- Channels: the EEG channels keep the release's position names (scalp_chan_name). EEG channel k sits between the source and detector of fNIRS channel S<k>_D<k> of this copy: the paper places one electrode between each fNIRS source-detector pair, and the release code puts EEG channel k and fNIRS channel k in the same cell of scalp_chan_grid. Reference Cz (paper). The EMG channels are bipolar surface EMG over the flexor digitorum superficialis, left and right forearm, anterior and posterior face (order from the release code: left anterior, left posterior, right anterior, right posterior); the EOG channel is the bipolar vertical EOG of the right eye. The paper states that the EOG of one participant is absent; that recording has no EOG channel.
- Units: the h5 attributes give 'milivolts' for eeg, emg and eog. The EMG and EOG values are millivolts and were converted to volts for writing (sample-to-sample change 0.645-8.39 and 0.856-31.2 microvolts when read as millivolts). The EEG values are volts, not millivolts: read as volts the median sample-to-sample change is 4.23-12.6 microvolts and the median absolute value 2.41-19.8 millivolts (electrode offsets of a DC-coupled amplifier; median absolute deviation from the channel median 15.5-55.9 microvolts, first 60 s); read as millivolts the EEG would change by a few nanovolts per sample, below any amplifier noise. The release code also multiplies the EEG by 1e3 to plot it in millivolts. High-pass filter the EEG before analysis.
- Events: the time stamps of the h5 eeg events attribute, one events.tsv row each; trial_type session_begin_end, left_hand and right_hand for the release codes -1, 0 and 1 (the names used by the fNIRS events of this copy). The value column is a running code written by the converter (BrainVision markers cannot hold the code -1), not the release code.
- Sync with the fNIRS runs: the task computer sent a time stamp to the three recording devices at every Go cue, and each h5 array keeps them in its own time base (sample index / sampling rate). EEG events against the fNIRS events.tsv of the same run (one constant offset per run, 0.15 s tolerance; the fNIRS events lie on the 0.08 s sample grid): 13 shared, 1 partial. Not shared: sub-p014 task-handgrip (partial: the offset between the EEG and fNIRS time stamps changes within the run (-2.50 to -2.16 s), so 16 of 29 events match one constant offset). The EEG starts 2.22 to 8.75 s before the fNIRS; offsets, matched events and drift per run are in code/modalities/eeg_report.json.
- PowerLineFrequency: 50 Hz (paper: notch filters at the 50 Hz mains). The release notebook notes leakage of the fNIRS light sources into the EEG at 12.5 Hz and its harmonics.
- Not added: the grip force (frc, PowerLab force transducer) is the behavioural task signal, not a requested modality; oxy/dxy are derived from the oi1/oi2 already converted in this copy.

## Physiology (added to this copy)

- 14 breathing recordings of 14 subjects were added under sub-*/nirs/ as *_recording-breathing_physio.tsv.gz (+ json), one per fNIRS run: chest-strap stretch sensor (variable resistor in an elastic strap at the level of the xiphoid process) recorded with a PowerLab 4/25T at 1 kHz and downsampled to 50 Hz by the authors (paper Methods). Total duration 5.442 h.
- Values are the release's numbers, written losslessly; unit volts (h5 attribute brt_units; median absolute value 0.378-1.92 mV).
- StartTime: the PowerLab ran on its own clock; its h5 events hold the same Go-cue time stamps, and the offset to the first fNIRS sample (one constant offset per run, all events matched within 0.15 s) is the json StartTime: -105.55 to -5.63 s (negative: the breathing recording starts before the fNIRS). Sync per run: 14 shared; numbers in code/modalities/physiology_report.json.

## Code and quality checks

- code/: the conversion code and inputs used for this copy, run.sh to reproduce it after downloading the release from figshare, review and gate reports.
- code/processing/: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- code/qc/: unit check OK; channel layout CONSISTENT, 1 outlier recordings.

## Paper and verification

- Paper: Pablo Ortega (first author) (2020). HYGRIP: Full-Stack Characterization of Neurobehavioral Signals (fNIRS, EEG, EMG, Force, and Breathing) During a Bimanual Grip Force Control Task. Frontiers in Neuroscience. https://doi.org/10.3389/fnins.2020.00919
- Association with this dataset: confirmed (data statement: raw data (14 subjects) at a doi footnote (figshare hygrip) / deposit ReferencesAndLinks https://doi.org/10.6084/m9.figshare.12383639.v3 (hygrip. ...; N: 14 healthy right-handed volunteers / deposit 14 sub-* folders, 14 recordings; task: unimanual dynamic grip force task (HYGRIP) / deposit TaskName handgrip; device: NIRScout (NIRx), 760/850 nm, 12.5 Hz, 12 channels per hemisphere / deposit NIRScout (NIRx), 12.5 Hz, 760/850; 24 pairs (table export, channel = column); authors: Ortega P, Zhao T, Faisal AA (Frontiers in Neuroscience) / deposit Authors: Ortega, Pablo; Zhao, Tong; Faisal, Aldo A).
- Checked against this deposit during conversion; the comparison values are summarised below.
- Agrees (6): device.make (NIRx); device.model (NIRScout); device.wavelengths_nm (760, 850); device.sampling_rate_hz (12.5); placement.n_channels (24); participants.n (14).
- Filled in from the paper (3): CapManufacturersModelName = custom in *_nirs.json (14 files) (doi:10.3389/fnins.2020.00919, page 4, paragraph 23); NIRSPlacementScheme = montage relative to the 10-20 system, with reference to C3, C4, over bilateral motor cortex (see README) in *_nirs.json (14 files) (doi:10.3389/fnins.2020.00919, page 4, paragraph 23; rule: descriptive); EthicsApprovals = The studies involving human participants were reviewed and approved by Imperial College London Research Ethics Committee ... in dataset_description.json (doi:10.3389/fnins.2020.00919, page 8, paragraph 62).
- Stated by the paper, not in the BIDS metadata of this deposit (summarised here, not written into data or participant files) (2): placement.sd_distance_mm (30); placement.regions (bilateral motor cortex).
- Disagrees (2): placement.n_sources: deposit 24, paper 10; placement.n_detectors: deposit 24, paper 8. See Known issues.
- Ethics (paper): "The studies involving human participants were reviewed and approved by Imperial College London Research Ethics Committee." (doi:10.3389/fnins.2020.00919, page 8, paragraph 62); consent: "all participants gave their written informed consent".

## Known issues

- Number of sources: the paper states 10. The SNIRF files and *_nirs.json list 24 because the release gives 24 source-detector channels without a pair list, so each channel has its own index. 24 is not the physical number of sources.
- Number of detectors: the paper states 8. The SNIRF files and *_nirs.json list 24 because the release gives 24 source-detector channels without a pair list, so each channel has its own index. 24 is not the physical number of detectors.
## SNIRF container notes
- Optode positions are stored as NaN in the SNIRF probe: the conversion kept only positions stored inside the original recording files, and these carried none (earlier versions of these files held zeros, which are not positions). Positions kept elsewhere in the original release (for example probe or layout files) may still be recovered.
- All 14 files open with `mne.io.read_raw_snirf` (MNE-Python 1.13.2) and pass the pysnirf2 validator; the data arrays are identical to the previous version.

## Directory layout

- `dataset_description.json`, `README`, `CHANGES`, `participants.tsv`, `participants.json`, `task-handgrip_events.json`, `.bidsignore`: dataset-level BIDS metadata (`License: "MIT"`), participant table (`sub-p001` to `sub-p014`), and root task event definitions.
- `sub-p001/` .. `sub-p014/` (14 participants, 42 recordings total):
  - `sub-p*/eeg/`: BrainVision EEG/EMG/EOG recordings (`*_task-handgrip_eeg.vhdr`, `.vmrk`, `.eeg`, `.json`, `*_channels.tsv`, `*_events.tsv`, `*_events.json`; 1000 Hz, 29 channels in 13 participants and 28 channels in 1 participant).
  - `sub-p*/nirs/`: fNIRS SNIRF recordings (`*_task-handgrip_nirs.snirf`, `.json`, `*_channels.tsv`, `*_events.tsv`, `*_optodes.tsv`, `*_coordsystem.json`; 12.5 Hz, 48 channels) and chest-strap breathing physiology recordings (`*_task-handgrip_recording-breathing_physio.tsv.gz`, `.json`; 50 Hz).
- `derivatives/fnirs-montage/`: fNIRS montage tables and paper placement descriptions (`dataset_description.json`, `README.md`, `montages.tsv`, `montage_recordings.tsv`, `paper_placements.tsv`, `paper_placements.json`).
- `derivatives/neuralreport/`: automated metadata, timeline and signal-integrity check of the 14 EEG recordings; it does not cover the fNIRS or breathing recordings (`dataset_description.json`, `README.md`, `report.html`, `summary.json`).
- `code/`: BIDS conversion, modality extraction, quality-control, and verification scripts/reports (`code/conversion/`, `code/modalities/`, `code/pipeline/`, `code/processing/`, `code/qc/`, `code/review/`, `code/track2/`).
