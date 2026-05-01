#dev: niki404_tg
import os

def sep_cookies():
    f = input('[>] File Path: ')
    if not os.path.exists(f): 
        print(f"[!] Error: '{f}' not found!")
        return
    
    a, b, c = [], [], []
    try:
        with open(f, 'r', encoding='utf-8') as file:
            for l in file:
                l = l.strip()
                if not l: continue
                i = l.split('|')[0]
                if i.startswith('1000'):
                    a.append(l)
                elif i.startswith('615'):
                    b.append(l)
                else:
                    c.append(l)
    except Exception as e:
        print(f"[!] Error reading file: {e}")
        return

    # Use current directory if /sdcard is not available
    base_path = '/sdcard' if os.path.exists('/sdcard') and os.access('/sdcard', os.W_OK) else os.getcwd()
    
    files_created = []
    try:
        if a:
            path = os.path.join(base_path, '1000_ids.txt')
            with open(path, 'w', encoding='utf-8') as f_out:
                f_out.write('\n'.join(a))
            files_created.append(path)
        if b:
            path = os.path.join(base_path, '615_ids.txt')
            with open(path, 'w', encoding='utf-8') as f_out:
                f_out.write('\n'.join(b))
            files_created.append(path)
        if c:
            path = os.path.join(base_path, 'other_ids.txt')
            with open(path, 'w', encoding='utf-8') as f_out:
                f_out.write('\n'.join(c))
            files_created.append(path)
    except Exception as e:
        print(f"[!] Error writing output files: {e}")
        return
    
    print("Task completed!")
    if files_created:
        for p in files_created:
            print(f"[+] Saved: {p}")

if __name__ == "__main__":
    sep_cookies()
