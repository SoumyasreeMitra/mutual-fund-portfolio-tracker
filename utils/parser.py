def parse_nav_file(filepath):
    rows = []

    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(';')

            # correct AMFI structure
            if len(parts) >= 6:
                scheme_code = parts[0]
                scheme_name = parts[3]
                nav = parts[4]
                date = parts[5]

                try:
                    nav_val = float(nav)
                    rows.append([scheme_code, scheme_name, nav_val, date])
                except:
                    continue

    return rows