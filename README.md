# Offline Gym Tracker

A workout tracker that is one HTML file. The plan, the form videos and the whole training log live inside
that file, so it works in a basement gym with no signal, no account and no install.

<p>
<img src="media/plan.png" width="260" alt="Choosing a day">
<img src="media/sets.png" width="260" alt="Logging sets">
<img src="media/settings.png" width="260" alt="Settings and backup">
</p>

`HTML` · `CSS` · vanilla `JavaScript` · no framework, no build step, no dependencies

## In the gym

- **One row per set**: weight, reps and a tick. Ticking a set starts the rest timer prescribed for that
  exercise.
- **Last time is already filled in.** Weight and reps come from your previous session of that movement, so
  repeating it takes three taps.
- **Previous weeks** shows the last four sessions of each exercise, with a star on the best set.
- **The next exercise opens by itself** when all its sets are done.
- **− / + buttons** instead of a keyboard, and a switch that keeps the screen awake.
- **Form videos** loop only the part you marked, so one long clip can serve several exercises.

```
PREVIOUS WEEKS · LAST 4
Aug 27   27.5×8 · 27.5×9 · 27.5×10 ★
Aug 20   25×8 · 25×9 · 25×10
Aug 13   22.5×8 · 22.5×9 · 22.5×10
```

## A file that saves itself

Every tap is stored in the browser straight away, so closing the app mid-set loses nothing. **⚙ → Save app
file** then rebuilds the page with your log and videos embedded and downloads the result. That new file is
your app and your backup in one: copy it to another phone and the history goes with it.

A web page cannot overwrite its own file on disk, so saving always produces a fresh copy to put in place of
the old one. Once every week or two is enough.

## Use it

1. Download [index.html](index.html) and open it in Chrome or Edge.
2. Optional: **⚙ → Choose video files…** and pick your own exercise clips. They are matched to muscle groups
   by the first word of the file name (`chest.mp4`, `legs.mp4`, …).
3. **⚙ → Save app file**, copy the saved file to your phone, open it in Chrome and choose
   **Add to Home screen**.

No videos and no training data are included here.

| Task | How |
|---|---|
| Mark a clip per exercise | **⚙ → Open clip editor**, scrub, tap **Start** and **End** |
| Back up only the log | **⚙ → Export log as JSON** (merging it back never duplicates a session) |
| Move from an older copy | **⚙ → Bring in an older gym-plan.html**, or `python tools/merge_into.py old.html` |
| Change the plan | Edit `DAYS` and the exercise lists above it in the script section of `index.html` |
