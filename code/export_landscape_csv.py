import sys, csv, openpyxl
src, dst = sys.argv[1], sys.argv[2]
ws = openpyxl.load_workbook(src).active
groups = {}
for rng in ws.merged_cells.ranges:
    if rng.min_row == 1:
        for col in range(rng.min_col, rng.max_col + 1):
            groups[col] = ws.cell(1, rng.min_col).value
def clean(v):
    if v is None:
        return ''
    return ' '.join(str(v).split())
headers = [clean(ws.cell(2, c).value) for c in range(1, ws.max_column + 1)]
# forward-fill the merged "Line" column so every row carries its line section
rows, line = [], ''
for r in range(3, ws.max_row + 1):
    vals = [clean(ws.cell(r, c).value) for c in range(1, ws.max_column + 1)]
    if not any(vals):
        continue
    if vals[3]:
        line = vals[3]
    else:
        vals[3] = line
    rows.append(vals)
with open(dst, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(headers)
    w.writerows(rows)
print(len(rows), 'rows ->', dst)
