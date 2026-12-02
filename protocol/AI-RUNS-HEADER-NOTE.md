# Note on the last column of protocol/ai-runs.csv

Facts only. The header is kept exactly as registered:

`run_id,date,instrument_id,purpose,route,model_identifier_shown,settings,prompt_version,pack_files_sha256,output_file,repeated_or_discarded,reason`

- The last column is named `reason`. The same 12-column header appears in the first committed version of the file (commit 6f7f6fa), in the backup of 1 December 2026 and in the working file. No copy has a different name for this column.
- protocol/PROTOCOL-REGISTRATION.md and frame/REGISTRATION.md do not list the columns of this file. METHOD.md (AI disclosure) asks for "the number of runs made, repeated or discarded, with reasons".
- The name is ambiguous in use. It sits next to `repeated_or_discarded`, which suggests "reason for repeating or discarding". In the file it also holds other notes. Of 51 rows, 42 begin with a label for the group or wave ("pilot group", "wave 1", "wave 2"), 2 of these rows (the first readings of one group) say the run was repeated on a larger pack and that the reason is not on file; 20 of them record the corrections of 1 December 2026 and 10 were added that day (run folders without a row). The other 9 rows were also added on 1 December 2026 (8 blind runs, 1 pointer).
- `repeated_or_discarded` holds "kept" (40 rows), "kept, pending editor decision ..." (8), "repeated" (2), "not applicable" (1) and no "discarded".
- The header and the column were not renamed, split or reworded. Whether to rename the column, or to add a separate notes column, needs a public proposal under Appendix C of the Method (14 days for comment).
- Paths in `output_file` and `reason` (runs/, screen/, blind-fable/, blind-fable-2/, blind-packs/) name folders of the working copy that are not in this repository. The run folders are published after cleaning, some with Release 2027.1; the others are not planned for publication.
- Run ids (`run-01` and so on) and group labels (`G01` and so on, in `output_file`, `instrument_id` and `reason`) are serial numbers. They replace the group names used in the working copy; the list that links them to the groups is kept privately until Release 2027.1. Text that stated how a reading came out for a group is replaced by "[published with Release 2027.1]".
