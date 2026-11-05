# Review packet: figshare_12383639

- cid: figshare:12383639 | family: table | census format: generic:h5 | device: unknown | licence: MIT | census hours unknown | census participants 14
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_12383639/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/6c6895473c/scripts/fnirs_bids (commit 6c6895473c)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/6c6895473c/scripts/fnirs_bids/configs/figshare_12383639.json

## Gate report
```json
{
 "id": "figshare_12383639",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 393,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 266,
   "warning:JSON_KEY_RECOMMENDED": 127
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 14,
  "ok": 14,
  "data_exact": 14,
  "n_times_ok": 14,
  "time_equal": 14,
  "mne_ok": 14
 },
 "events": {
  "expected": 370,
  "tsv": 370,
  "src_stim_rows": 370,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 90,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 90,
 "bytes": 95514533,
 "subjects": 14,
 "hours": 5.298,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 1, 'duplicates_by_fingerprint': 0}; selected 14; ok 14; fail 0; subjects 14 (census measured unknown); hours 5.298; subject rules {'regex': 14}
- errors: 0
- first and last recordings (of 14):
  - {"bids": "sub-p001/nirs/sub-p001_task-handgrip_nirs.snirf", "n_times_src": 16760, "n_times_out": 16760, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 23, "events_tsv": 23, "events_from": "reader_stim", "fs": 12.5, "duration_s": 1340.8, "pos_dim": 0, "mne_ok": true, "notes": ["fs 12.5 Hz from @oi1_sfreq", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor", "stimulus names mapped to one spelling per trigger code
  - {"bids": "sub-p002/nirs/sub-p002_task-handgrip_nirs.snirf", "n_times_src": 14600, "n_times_out": 14600, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 23, "events_tsv": 23, "events_from": "reader_stim", "fs": 12.5, "duration_s": 1168.0, "pos_dim": 0, "mne_ok": true, "notes": ["fs 12.5 Hz from @oi1_sfreq", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor", "stimulus names mapped to one spelling per trigger code
  - {"bids": "sub-p003/nirs/sub-p003_task-handgrip_nirs.snirf", "n_times_src": 15670, "n_times_out": 15670, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 23, "events_tsv": 23, "events_from": "reader_stim", "fs": 12.5, "duration_s": 1253.6, "pos_dim": 0, "mne_ok": true, "notes": ["fs 12.5 Hz from @oi1_sfreq", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor", "stimulus names mapped to one spelling per trigger code
  - {"bids": "sub-p013/nirs/sub-p013_task-handgrip_nirs.snirf", "n_times_src": 18410, "n_times_out": 18410, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 29, "events_tsv": 29, "events_from": "reader_stim", "fs": 12.5, "duration_s": 1472.8, "pos_dim": 0, "mne_ok": true, "notes": ["fs 12.5 Hz from @oi1_sfreq", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor", "stimulus names mapped to one spelling per trigger code
  - {"bids": "sub-p014/nirs/sub-p014_task-handgrip_nirs.snirf", "n_times_src": 18505, "n_times_out": 18505, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 29, "events_tsv": 29, "events_from": "reader_stim", "fs": 12.5, "duration_s": 1480.4, "pos_dim": 0, "mne_ok": true, "notes": ["fs 12.5 Hz from @oi1_sfreq", "signal arrays without a probe layout: source/detector indices are the channel numbers", "channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor", "stimulus names mapped to one spelling per trigger code
- aggregates over recordings: {'data_exact': 14, 'time_equal': 14, 'mne_ok': 14, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 14, 'events_from_reader_stim': 14}

## Tree (top level + first subject; tree total 90 files)
- .bidsignore
- .git
- .gitignore
- .nemar
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-p001
- sub-p002
- sub-p003
- sub-p004
- sub-p005
- sub-p006
- sub-p007
- sub-p008
- sub-p009
- sub-p010
- sub-p011
- sub-p012
- sub-p013
- sub-p014
- task-handgrip_events.json
- sub-p001/nirs/sub-p001_task-handgrip_channels.tsv

## dataset_description.json
```
{
  "Name": "hygrip.h5 (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "MIT",
  "Authors": [
    "Ortega, Pablo",
    "Zhao, Tong",
    "Faisal, Aldo A"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.12383639.v3",
    "https://figshare.com/articles/dataset/hygrip_h5/12383639",
    "https://doi.org/10.3389/fnins.2020.00919"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "6c6895473c",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.12383639.v3",
      "URL": "https://figshare.com/articles/dataset/hygrip_h5/12383639"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.3389/fnins.2020.00919)."
}

```
## participants.tsv
```
participant_id
sub-p001
sub-p002
sub-p003
sub-p004
sub-p005
sub-p006
sub-p007
sub-p008
sub-p009
sub-p010
sub-p011
sub-p012
sub-p013
sub-p014

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# hygrip.h5 (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Complete data-set, that comprises the task signal (a dynamically varying force signal that is displayed visually), co-located brain signals in form of electroencephalography (EEG) and near-infrared spectroscopy (NIRS) that captures a higher spatial resolution oxygenation cortical response, the [...]

## Source

- Repository: figshare (figshare:12383639)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.12383639.v3
- URL: https://figshare.com/articles/dataset/hygrip_h5/12383639
- Creators (repository metadata): Ortega, Pablo; Zhao, Tong; Faisal, Aldo A
- Publication year: 2021
- Licence stated by the source: MIT (https://opensource.org/licenses/MIT)
- Associated paper: doi:10.3389/fnins.2020.00919 (HYGRIP: Full-Stack Characterization of Neurobehavioral Signals (fNIRS, EEG, EMG, Force, and Breathing) During a Bimanual Grip Force Control Task) [paper link (confirmed, reverse;title)]

## Contents of this copy

- Recordings converted: 14 of 14 selected (table files in the release); subjects: 14; total duration: 5.298 h.
- fNIRS recording files found by the census, by format: {'table': 1}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'py': 4, 'png': 2, 'ipynb': 2, 'gitignore': 1, '': 1, 'yml': 1, 'h5': 1}. They stay available from the source repository.
- Tasks (BIDS task labels): handgrip.
- Signal type (census): Hb concentration (table names/headers).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 672}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 14 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.
- Paper text on participants (scope as stated in the paper, which may cover a subgroup or a larger sample than this release): "Fourteen (N = 14, anonymized IDs from A to N) healthy, right-handed volunteers participated in the production of this data set."

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a). Event codes from the marker (or Task) column became stim groups.
- single HDF5 file hygrip.h5 with one group per participant (A..N, 14 groups); per group oi1 / oi2 (24 x n raw light intensity) and oxy / dxy (24 x n, mol); root attributes oi1_sfreq = oi2_sfreq = 12.5, oi1_units / oi2_units '1', nirs_wl 'wl1[nm]=760,wl2[nm]=850', nirs_SD 'd[cm]=3', scalp_chan_name (24 channel names) (lane 7 tables inspect/figshare_12383639.txt). Paper (Front Neurosci 2020, PMC7649364): "fNIRS was recorded using a NIRScout system (NIRx". The raw oi1/oi2 are converted; oxy/dxy are derived.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 14 of 14 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: channel labels in the source (@scalp_chan_name, channel order): C3 sup-antcor, C3 sup-poscor, C3 suphor-ant, C3 suphor-cor, C3 suphor-pos, C3 hor-antcor, C3 hor-poscor, C3 infhor-ant, C3 infhor-cor, C3 infhor-pos, C3 inf-antcor, C3 inf-poscor, C4 sup-antcor, C4 sup-poscor, C4 suphor-ant, C4 suphor-cor, C4 suphor-pos, C4 hor-antcor, C4 hor-poscor, C4 infhor-ant, C4 infhor-cor, C4 infhor-pos, C4 inf-antcor, C4 inf-poscor; fs 12.5 Hz from @oi1_sfreq; signal arrays without a probe layout: source/detector indices are the channel numbers; stimulus names mapped to one spelling per trigger code (dataset config trial_type_map).

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (e) none.

## Events

- 370 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.

## Known gaps

- 24 channels named by scalp position (scalp_chan_name, kept in the notes) without source/detector pairs: source/detector indices are the channel numbers; polar channel positions (scalp_chan_locs) not converted.
- oxy/dxy (HbO/HbR in mol, derived with DPF 5.98/7.54) and EEG/EMG/EOG/force/breathing not converted.
- group letters A..N are the participant labels of the release.
- event code -1 marks the session begin/end time-stamps; a separate 'relax' code is not used in the oi1 events (codes -1/0/1 only).


```
## sample sub-p001/nirs/sub-p001_task-handgrip_nirs.json
```
{
  "TaskName": "handgrip",
  "SamplingFrequency": 12.5,
  "NIRSChannelCount": 48,
  "NIRSSourceOptodeCount": 24,
  "NIRSDetectorOptodeCount": 24,
  "RecordingDuration": 1340.8,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx",
  "ManufacturersModelName": "NIRScout"
}

```
## sample sub-p001/nirs/sub-p001_task-handgrip_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWAMPLITUDE	S1	D1	760.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good
S2_D2 760	NIRSCWAMPLITUDE	S2	D2	760.0	n/a	good
S2_D2 850	NIRSCWAMPLITUDE	S2	D2	850.0	n/a	good
S3_D3 760	NIRSCWAMPLITUDE	S3	D3	760.0	n/a	good
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	n/a	good
S4_D4 760	NIRSCWAMPLITUDE	S4	D4	760.0	n/a	good
S4_D4 850	NIRSCWAMPLITUDE	S4	D4	850.0	n/a	good
S5_D5 760	NIRSCWAMPLITUDE	S5	D5	760.0	n/a	good
S5_D5 850	NIRSCWAMPLITUDE	S5	D5	850.0	n/a	good
S6_D6 760	NIRSCWAMPLITUDE	S6	D6	760.0	n/a	good
S6_D6 850	NIRSCWAMPLITUDE	S6	D6	850.0	n/a	good
S7_D7 760	NIRSCWAMPLITUDE	S7	D7	760.0	n/a	good
S7_D7 850	NIRSCWAMPLITUDE	S7	D7	850.0	n/a	good
S8_D8 760	NIRSCWAMPLITUDE	S8	D8	760.0	n/a	good
S8_D8 850	NIRSCWAMPLITUDE	S8	D8	850.0	n/a	good
S9_D9 760	NIRSCWAMPLITUDE	S9	D9	760.0	n/a	good
S9_D9 850	NIRSCWAMPLITUDE	S9	D9	850.0	n/a	good
S10_D10 760	NIRSCWAMPLITUDE	S10	D10	760.0	n/a	good
S10_D10 850	NIRSCWAMPLITUDE	S10	D10	850.0	n/a	good
S11_D11 760	NIRSCWAMPLITUDE	S11	D11	760.0	n/a	good
S11_D11 850	NIRSCWAMPLITUDE	S11	D11	850.0	n/a	good
S12_D12 760	NIRSCWAMPLITUDE	S12	D12	760.0	n/a	good
S12_D12 850	NIRSCWAMPLITUDE	S12	D12	850.0	n/a	good
S13_D13 760	NIRSCWAMPLITUDE	S13	D13	760.0	n/a	good
S13_D13 850	NIRSCWAMPLITUDE	S13	D13	850.0	n/a	good
S14_D14 760	NIRSCWAMPLITUDE	S14	D14	760.0	n/a	good
S14_D14 850	NIRSCWAMPLITUDE	S14	D14	850.0	n/a	good
S15_D15 760	NIRSCWAMPLITUDE	S15	D15	760.0	n/a	good
S15_D15 850	NIRSCWAMPLITUDE	S15	D15
```
## sample sub-p001/nirs/sub-p001_task-handgrip_events.tsv
```
onset	duration	trial_type	value
34.4	n/a	session_begin_end	1.0
101.04	n/a	left_hand	1.0
143.6	n/a	left_hand	1.0
188.96	n/a	right_hand	1.0
231.76	n/a	left_hand	1.0
273.84	n/a	left_hand	1.0
400.88	n/a	left_hand	1.0
444.4	n/a	left_hand	1.0
486.16	n/a	left_hand	1.0
528.4	n/a	right_hand	1.0
571.44	n/a	right_hand	1.0
746.08	n/a	left_hand	1.0
790.72	n/a	left_hand	1.0
836.4	n/a	right_hand	1.0
879.76	n/a	right_hand	1.0
922.08	n/a	right_hand	1.0
1063.92	n/a	right_hand	1.0
1107.44	n/a	right_hand	1.0
1150.64	n/a	left_hand	1.0
1195.04	n/a	right_hand	1.0
1237.76	n/a	right_hand	1.0
1275.84	n/a	session_begin_end	1.0
1335.84	n/a	session_begin_end	1.0

```
## sample sub-p001/nirs/sub-p001_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
S9	source	n/a	n/a	n/a	n/a	n/a	n/a
S10	source	n/a	n/a	n/a	n/a	n/a	n/a
S11	source	n/a	n/a	n/a	n/a	n/a	n/a
S12	source	n/a	n/a	n/a	n/a	n/a	n/a
S13	source	n/a	n/a	n/a	n/a	n/a	n/a
S14	source	n/a	n/a	n/a	n/a	n/a	n/a
S15	source	n/a	n/a	n/a	n/a	n/a	n/a
S16	source	n/a	n/a	n/a	n/a	n/a	n/a
S17	source	n/a	n/a	n/a	n/a	n/a	n/a
S18	source	n/a	n/a	n/a	n/a	n/a	n/a
S19	source	n/a	n/a	n/a	n/a	n/a	n/a
S20	source	n/a	n/a	n/a	n/a	n/a	n/a
S21	source	n/a	n/a	n/a	n/a	n/a	n/a
S22	source	n/a	n/a	n/a	n/a	n/a	n/a
S23	source	n/a	n/a	n/a	n/a	n/a	n/a
S24	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a
D9	detector	n/a	n/a	n/a	n/a	n/a	n/a
D10	detector	n/a	n/a	n/a	n/a	n/a	n/a
D11	detector	n/a	n/a	n/a	n/a	n/a	n/a
D12	detector	n/a	n/a	n/a	n/a	n/a	n/a
D13	detector	n/a	n/a	n/a	n/a	n/a	n/a
D14	detector	n/a	n/a	n/a	n/a	n/a	n/a
D15	detector	n/a	n/a	n/a	n/a	n/a	n/a
D16	detector	n/a	n/a	n/a	n/a	n/a	n/a
D17	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-p001/nirs/sub-p001_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
