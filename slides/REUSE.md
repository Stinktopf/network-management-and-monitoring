# Preparing another course offering

Update dates in the opening schedule, day dividers and their footers together.
Keep deadlines, rooms and the semester label in the opening schedule. Keep project expectations and workshop
conduct in the introduction, before topic selection.

The English deck is the original. Update German text, dates and figure labels in the same revision. Keep slide numbers aligned so the lecturer can switch languages during class.

## Course structure

- Keep the complete course within 300 slides. Merge repeated frames and true
  duplicates. Preserve definitions, formulas, worked examples and references.
- Open each day with its own dated title slide. On the following slide, introduce the problem students will work on and what they will learn. Workshops begin with
  a methods lecture, followed by project work and consultations. Explain this
  frame once in the introduction. Close each workshop with its own next step.
- Allow setup time in Networking and at least 60 minutes for independent topic exploration in the first workshop.
- Consult groups that are blocked first. Do not assume everyone has results.
- Retain forecasting, intent-based networking, network agents and feedback control.
  Connect sensitivity, ablation and transfer tests to these methods.
- Use primary incident reports. State the full incident date, observed evidence
  and supported explanation. Do not introduce an unsourced outage.
- Put further reading in [reading.md](reading.md). Core explanations belong on
  the lecture slides. Do not rely on speaker notes or an appendix.
- Read each task and its worked answer together. Put the evidence needed to answer in the task. Reveal the diagnosis after students have investigated.
- In a worked example, keep the same names, measurement and success criterion in the question, figure and answer. Keep commands together
  with the terminal or device where they run.

## Terms

| Term | Use |
|---|---|
| Workshop | The six project meetings |
| Work time | Group project work during a workshop |
| Recovery | Restored service |
| Safe recovery | Recovery without unintended change |
| ReefNet | The teaching network |
| BOB1 | Its site identifier, also used in device and dashboard names |
| Lagoon Transit | One upstream provider, not the whole network |

## Before publishing

Check the applicable module description and assessment rules for the next offering.
Do not silently change grading, bonus conditions, the AI policy or project scope.
Update the Moodle course page to agree with the opening schedule.

Check every number against the configuration, data or cited source. Label synthetic
teaching data on each slide that uses it. Keep its generators and inputs available.
Commands must remain executable in their stated terminal or device context.

Edit CSS in `theme/ai5049.css`, then run `tools/sync-theme.mjs`. The generated
inline style is intentional and supports the VS Code preview.

Build with `make slides`, inspect the HTML for overflow and read revised slides
aloud. See [the build instructions](README.md).

- No progress bars. Titles state the point as a full sentence.
- Use short, plain sentences. A slide must make sense without spoken additions.
- No assumed project stage. Use the Before results / With results pair at most once per workshop.
- Keep clock times in the opening schedule. Set the day footer once on its divider.
- Use weekday, day and abbreviated month for the course schedule, such as Fri 30 Oct.
  Put the semester in the schedule heading, with no years in the tables. Historical
  incidents use a full date with year and no weekday, such as 8 June 2021.
- State once per technical day that values come from ReefNet unless marked.
  Keep synthetic labels and references for external measurements.
- No semicolons in prose or middle-dot separators.
- Inspect every rendered slide for overflow, one- or two-word final lines, list alignment,
  mixed list styles and inconsistent number formats.
