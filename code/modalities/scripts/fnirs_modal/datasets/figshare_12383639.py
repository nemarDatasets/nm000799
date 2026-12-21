"""nm000799 / figshare_12383639 (HYGRIP, Ortega et al. 2020, MIT): EEG with the EMG and EOG of the same amplifier, and the
breathing belt, of the fNIRS participants, from the single release file hygrip.h5.

Release: hygrip.h5, one group per participant (A..N), datasets eeg (24 x n), emg (4 x n), eog (1 x n) at 1000 Hz,
brt (1 x n, 50 Hz), frc (grip force, 50 Hz) and the fNIRS oi1/oi2 (12.5 Hz, converted in this copy). Every dataset has an
'events' attribute: (time in seconds of that dataset's own time base = index / sampling rate, code -1/0/1).
Evidence used here:
- paper (Front Neurosci 2020, Methods): "EEG, EMG, and EOG were recorded together with an ActiChamp amplifier", 4 kHz,
  "down-pass filtered and downsampled to 1 kHz in the data set"; EMG "on the Aux channels of the BrainVision ActiChamp";
  bipolar vertical EOG of the right eye; "the EOG of participant 'I' is absent"; force and breathing "recorded with a
  PowerLab 4/25T", downsampled to 50 Hz; EEG reference Cz; 50 Hz mains; time stamps sent by the task computer to the
  three devices at every Go cue, "stored by each device in its time reference".
- release code (hygrip_code.zip utils/plots.py): EEG channel k and fNIRS channel k share the grid cell of
  scalp_chan_grid (plot_eeg / plot_hb); EMG index 2*arm + face (arm 0 left / 1 right, face 0 anterior / 1 posterior)
  in plot_emg_power; plot_eeg multiplies the EEG by 1e3 to show millivolts.
Labels: group letter = source code of the deposit's sourcedata/participant_labels.tsv (A -> p001 ...); one fNIRS run per
participant (task handgrip, no run label).
Units: the root attributes say 'milivolts' for eeg, emg and eog. EMG and EOG values are millivolts (offset-free
fluctuation of microvolts when read as mV). The EEG values are volts: read as mV their sample-to-sample change would
be a few nanovolts, below any amplifier noise; read as V they show the DC offsets (millivolts) and microvolt EEG of a
DC-coupled amplifier, as the release's plot_eeg assumes. The check below enforces both readings per participant.
EEG is written as BrainVision (no EDF/BrainVision file exists in the release). Grip force is not added (behaviour).
"""
from __future__ import annotations

import os

from .common import eeg_item, physio_item, summarise, summarise_kind, sync_details, sync_sentence, write_deposit_report
from .. import sync as _sync

TASK = 'handgrip'
CODES = {-1: 'session_begin_end', 0: 'left_hand', 1: 'right_hand'}     # the fNIRS config trial_type_map of this copy
# BrainVision markers need non-negative codes (pybv), so the release code -1 cannot be the events.tsv value: the value
# column is the converter's running code and trial_type carries the meaning (README).
EMG = [('EMG_left_ant', 'left forearm, anterior face'), ('EMG_left_post', 'left forearm, posterior face'),
       ('EMG_right_ant', 'right forearm, anterior face'), ('EMG_right_post', 'right forearm, posterior face')]
H5 = 'hygrip.h5'
TOL = 0.15   # s; the fNIRS events are on the 12.5 Hz grid (0.08 s)


def _s(v):
    return v.decode('latin-1') if isinstance(v, bytes) else str(v)


def convert(ctx):
    import h5py
    import mne
    import numpy as np
    mne.set_log_level('ERROR')
    f = h5py.File(os.path.join(ctx.release, H5), 'r')
    A = f.attrs
    names = [_s(x) for x in A['scalp_chan_name']]
    sf = {m: float(np.ravel(A[f'{m}_sfreq'])[0]) for m in ('eeg', 'emg', 'eog', 'brt', 'frc', 'oi1')}
    uattr = {m: _s(A[f'{m}_units']) for m in ('eeg', 'emg', 'eog', 'brt', 'frc')}
    if not (sf['eeg'] == sf['emg'] == sf['eog'] == 1000.0) or len(names) != 24 or len(set(names)) != 24:
        raise ValueError(f'unexpected sampling rates or channel names: {sf} {len(names)}')
    ctx.report['h5_attrs'] = {'sfreq': sf, 'units_attr': uattr}
    groups = sorted(f.keys())
    ctx.report['source_files'] = len(groups)
    units_ev, phys = {}, []
    for g in groups:
        lab = ctx.submap.get(g)
        if lab is None:
            ctx.report['skipped'].append({'source': f'{H5}:{g}', 'reason': 'group not in the deposit subject map'})
            continue
        G = f[g]
        eeg, emg, eog = G['eeg'][()], G['emg'][()], G['eog'][()]
        n = eeg.shape[1]
        ev = np.asarray(G['eeg'].attrs['events'], float)
        if emg.shape[1] != n or eog.shape[1] != n or not (np.array_equal(ev, G['emg'].attrs['events']) and
                                                           np.array_equal(ev, G['eog'].attrs['events'])):
            raise ValueError(f'{g}: eeg/emg/eog differ in samples or events')
        # units evidence (first 60 s): sample-to-sample change and offset-free spread
        w = int(60 * sf['eeg'])
        def num(x):
            return {'median_abs': float(np.median(np.abs(x[:, :w]))),
                    'median_abs_dev': float(np.median(np.abs(x[:, :w] - np.median(x[:, :w], axis=1, keepdims=True)))),
                    'median_abs_diff': float(np.median(np.abs(np.diff(x[:, :w], axis=1))))}
        ue, um, uo = num(eeg), num(emg), num(eog)
        units_ev[lab] = {'eeg_native': ue, 'emg_native': um, 'eog_native': uo}
        # EEG read as volts: sample-to-sample change 0.1-100 uV; read as mV it would be < 0.1 uV (impossible)
        if not (1e-7 <= ue['median_abs_diff'] <= 1e-4):
            raise ValueError(f'{g}: EEG units check failed {ue}')
        # EMG/EOG read as mV: sample-to-sample change 0.1-500 uV
        for nm_, u in (('emg', um), ('eog', uo)):
            if not (1e-4 <= u['median_abs_diff'] <= 0.5):
                raise ValueError(f'{g}: {nm_} units check failed {u}')
        data = [eeg, emg * 1e-3]
        chn = list(names) + [e[0] for e in EMG]
        types = ['eeg'] * 24 + ['emg'] * 4
        eog_note = None
        if g == 'I':   # paper: "We note that the EOG of participant 'I' is absent."
            eog_note = 'eog array not written: the paper states that the EOG of this participant is absent'
            ctx.report['skipped'].append({'source': f'{H5}:{g}/eog', 'reason': 'the paper states that the EOG of this '
                                          'participant is absent; the array in the release is not an EOG recording'})
        else:
            data.append(eog * 1e-3)
            chn.append('EOG')
            types.append('eog')
        raw = mne.io.RawArray(np.vstack(data), mne.create_info(chn, sf['eeg'], types), verbose=False)
        raw.set_meas_date(None)
        raw.set_annotations(mne.Annotations(onset=ev[:, 0], duration=np.zeros(len(ev)),
                                            description=[CODES[int(c)] for c in ev[:, 1]]))
        extra = {nm: {'description': f"EEG electrode at hybrid site '{nm}' (release scalp_chan_name {k + 1}), between "
                                     f"the source and detector of fNIRS channel S{k + 1}_D{k + 1} of this copy; "
                                     f"reference Cz"} for k, nm in enumerate(names)}
        for nm, where in EMG:
            extra[nm] = {'description': f'bipolar surface EMG over the flexor digitorum superficialis, {where} (release '
                                        f'emg row {EMG.index((nm, where)) + 1}; actiCHamp aux input)'}
        if 'EOG' in chn:
            extra['EOG'] = {'description': 'bipolar vertical EOG of the right eye (release eog array)'}
        item = eeg_item(ctx, raw, lab, TASK, source=f'{H5}:{g}/eeg+emg+eog', fmt='BrainVision', tol=TOL,
                        channels_extra=extra,
                        sidecar={'PowerLineFrequency': 50, 'EEGReference': 'Cz', 'Manufacturer': 'Brain Products',
                                 'ManufacturersModelName': 'actiCHamp', 'EEGGround': 'n/a',
                                 'EEGPlacementScheme': 'custom grid: 12 sites per hemisphere around C3 and C4, each '
                                                       'between an fNIRS source-detector pair (channels.tsv description)',
                                 'SoftwareFilters': {'anti-aliasing low-pass and downsampling': {
                                     'Description': 'recorded at 4 kHz, low-pass filtered and downsampled to 1 kHz by the '
                                                    'authors before release (paper Methods)'}},
                                 'RecordingType': 'continuous'})
        item['note'] = eog_note
        if item['sync'].get('verdict') != 'shared':
            oev = np.asarray(G['oi1'].attrs['events'], float)
            if oev.shape == ev.shape:
                dt = oev[:, 0] - ev[:, 0]
                item['sync']['reason'] = (f"the offset between the EEG and fNIRS time stamps changes within the run "
                                          f"({dt.min():.2f} to {dt.max():.2f} s), so {item['sync'].get('matched')} of "
                                          f"{len(dt)} events match one constant offset")
        # breathing (PowerLab, own clock): StartTime from the shared Go-cue time stamps
        brt = G['brt'][()][0]
        bev = np.asarray(G['brt'].attrs['events'], float)
        s = _sync.align(list(bev[:, 0]), ctx.nirs_onsets(ctx.run_of(lab, None, None, TASK)), tol=TOL)
        if s['verdict'] != 'shared':
            ctx.report['skipped'].append({'source': f'{H5}:{g}/brt', 'reason': f"breathing time stamps do not match the "
                                          f"fNIRS events ({s['verdict']}); StartTime not established"})
        else:
            s = dict(s, method='Go-cue time stamps of the release (h5 brt events vs fNIRS events.tsv of the run)')
            st = round(float(s['offset_s']), 3)
            phys.append(physio_item(
                ctx, lab, TASK, 'nirs', 'breathing', ((repr(float(v)),) for v in brt), ['respiratory'], sf['brt'],
                start_time=st, column_meta={'respiratory': {
                    'Units': 'V', 'Description': 'chest-strap breathing sensor (variable resistor in an elastic strap at '
                    'the level of the xiphoid process), PowerLab 4/25T, recorded at 1 kHz and low-pass filtered and '
                    'downsampled to 50 Hz by the authors (paper Methods); release attribute brt_units volts'}},
                extra={'Manufacturer': 'ADInstruments', 'ManufacturersModelName': 'PowerLab 4/25T'},
                source=f'{H5}:{g}/brt', sync_result=s,
                note='StartTime = offset of the breathing recording to the first fNIRS sample, from the Go-cue time stamps'))
            phys[-1]['units'] = {'respiratory_V': {'median_abs': float(np.median(np.abs(brt))),
                                                   'p5': float(np.percentile(brt, 5)), 'p95': float(np.percentile(brt, 95)),
                                                   'median_abs_dev': float(np.median(np.abs(brt - np.median(brt))))}}
    ctx.report['skipped'].append({'source': f'{H5}: frc of every group', 'reason': 'grip force (PowerLab force transducer, '
                                  'volts) is the behavioural task signal (paper: "Motor behavior was captured by the force '
                                  'sensor"), not a requested modality'})
    ctx.report['units_evidence'] = units_ev
    s = summarise(ctx)
    ctx.report['summary'] = s
    sp = summarise_kind(ctx, 'Physiology')
    ue = [v['eeg_native'] for v in units_ev.values()]
    um = [v['emg_native'] for v in units_ev.values()]
    uo = [v['eog_native'] for k, v in units_ev.items() if k != ctx.submap.get('I')]
    rng = lambda xs, k, sc: f"{min(x[k] for x in xs) * sc:.3g}-{max(x[k] for x in xs) * sc:.3g}"   # noqa: E731
    write_deposit_report(ctx, 'EEG', {'units_evidence': units_ev, 'h5_units_attributes': uattr})
    write_deposit_report(ctx, 'Physiology')
    eeg_items = [i for i in ctx.report['items'] if i['kind'] == 'EEG']
    offs = sorted(i['sync'].get('offset_s') for i in eeg_items if i['sync'].get('offset_s') is not None)
    poffs = sorted(i['sync'].get('offset_s') for i in phys)
    section = f"""## EEG (added to this copy)

- {s['n']} EEG recordings of {s['subjects']} subjects were added under sub-*/eeg/, one per fNIRS run (task handgrip), from the release file hygrip.h5 (group <letter> = the subject's source code in sourcedata/participant_labels.tsv). Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz.
- The eeg, emg and eog arrays of hygrip.h5 come from one amplifier (Brain Products actiCHamp; recorded at 4 kHz, low-pass filtered and downsampled to 1 kHz by the authors, paper Methods) and have the same sample count and the same event time stamps in every group, so each recording holds 24 EEG, 4 EMG and 1 EOG channel. The release holds arrays only (no EDF or BrainVision file), so the data were written as BrainVision (float32, microvolts).
- Channels: the EEG channels keep the release's position names (scalp_chan_name). EEG channel k sits between the source and detector of fNIRS channel S<k>_D<k> of this copy: the paper places one electrode between each fNIRS source-detector pair, and the release code puts EEG channel k and fNIRS channel k in the same cell of scalp_chan_grid. Reference Cz (paper). The EMG channels are bipolar surface EMG over the flexor digitorum superficialis, left and right forearm, anterior and posterior face (order from the release code: left anterior, left posterior, right anterior, right posterior); the EOG channel is the bipolar vertical EOG of the right eye. The paper states that the EOG of one participant (group I) is absent; that recording has no EOG channel.
- Units: the h5 attributes give 'milivolts' for eeg, emg and eog. The EMG and EOG values are millivolts and were converted to volts for writing (sample-to-sample change {rng(um, 'median_abs_diff', 1e3)} and {rng(uo, 'median_abs_diff', 1e3)} microvolts when read as millivolts). The EEG values are volts, not millivolts: read as volts the median sample-to-sample change is {rng(ue, 'median_abs_diff', 1e6)} microvolts and the median absolute value {rng(ue, 'median_abs', 1e3)} millivolts (electrode offsets of a DC-coupled amplifier; median absolute deviation from the channel median {rng(ue, 'median_abs_dev', 1e6)} microvolts, first 60 s); read as millivolts the EEG would change by a few nanovolts per sample, below any amplifier noise. The release code also multiplies the EEG by 1e3 to plot it in millivolts. High-pass filter the EEG before analysis.
- Events: the time stamps of the h5 eeg events attribute, one events.tsv row each; trial_type session_begin_end, left_hand and right_hand for the release codes -1, 0 and 1 (the names used by the fNIRS events of this copy). The value column is a running code written by the converter (BrainVision markers cannot hold the code -1), not the release code.
- Sync with the fNIRS runs: the task computer sent a time stamp to the three recording devices at every Go cue, and each h5 array keeps them in its own time base (sample index / sampling rate). EEG events against the fNIRS events.tsv of the same run (one constant offset per run, {TOL} s tolerance; the fNIRS events lie on the 0.08 s sample grid): {sync_sentence(s)}. {sync_details(ctx)} The EEG starts {abs(offs[-1]):.2f} to {abs(offs[0]):.2f} s before the fNIRS; offsets, matched events and drift per run are in code/modalities/eeg_report.json.
- PowerLineFrequency: 50 Hz (paper: notch filters at the 50 Hz mains). The release notebook notes leakage of the fNIRS light sources into the EEG at 12.5 Hz and its harmonics.
- Not added: the grip force (frc, PowerLab force transducer) is the behavioural task signal, not a requested modality; oxy/dxy are derived from the oi1/oi2 already converted in this copy.

## Physiology (added to this copy)

- {sp['n']} breathing recordings of {sp['subjects']} subjects were added under sub-*/nirs/ as *_recording-breathing_physio.tsv.gz (+ json), one per fNIRS run: chest-strap stretch sensor (variable resistor in an elastic strap at the level of the xiphoid process) recorded with a PowerLab 4/25T at 1 kHz and downsampled to 50 Hz by the authors (paper Methods). Total duration {sp['hours']} h.
- Values are the release's numbers, written losslessly; unit volts (h5 attribute brt_units; median absolute value {min(p['units']['respiratory_V']['median_abs'] for p in phys) * 1e3:.3g}-{max(p['units']['respiratory_V']['median_abs'] for p in phys) * 1e3:.3g} mV).
- StartTime: the PowerLab ran on its own clock; its h5 events hold the same Go-cue time stamps, and the offset to the first fNIRS sample (one constant offset per run, all events matched within {TOL} s) is the json StartTime: {poffs[0]:.2f} to {poffs[-1]:.2f} s (negative: the breathing recording starts before the fNIRS). Sync per run: {', '.join(f"{v} {k}" for k, v in sp['sync'].items())}; numbers in code/modalities/physiology_report.json.
"""
    replace = [('- oxy/dxy (HbO/HbR in mol, derived with DPF 5.98/7.54) and EEG/EMG/EOG/force/breathing not converted.',
                '- oxy/dxy (HbO/HbR in mol, derived with DPF 5.98/7.54) and the grip force are not converted. The EEG with '
                "EMG and EOG, and the breathing belt, are included (sections 'EEG (added to this copy)' and 'Physiology "
                "(added to this copy)').")]
    changes = (f"- Added EEG and physiology: {s['n']} BrainVision recordings ({s['subjects']} subjects, one per fNIRS run; "
               "24 EEG, 4 EMG and 1 EOG channel of the same amplifier, from hygrip.h5) under sub-*/eeg/ with events from "
               f"the release time stamps, and {sp['n']} breathing recordings as *_recording-breathing_physio.tsv.gz "
               "under sub-*/nirs/ (StartTime from the shared time stamps); code/modalities/ (converter and reports); "
               "README sections 'EEG (added to this copy)' and 'Physiology (added to this copy)'; dataset_description "
               "GeneratedBy entry for the conversion.")
    return {'modalities': ['EEG', 'Physiology'], 'readme_section': section, 'readme_replace': replace,
            'changes': changes, 'proposed_name': None}   # the deposit name already says fNIRS, EEG, EMG
