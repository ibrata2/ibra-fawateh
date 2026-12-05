# يصنع الملف المضغوط لنسخة الحاسبة: ملف التنصيب + ملفات الترحيب والتعليمات
import sys, zipfile, glob, os
ver, files_dir, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
here = os.path.dirname(os.path.abspath(__file__))
setup = glob.glob(os.path.join(files_dir, '*Setup.exe'))[0]
setup_name = os.path.basename(setup)
folder = f'فواتح ومناسبات IBRA {ver}'
out = os.path.join(out_dir, f'IBRA-Fawateh-{ver}-Windows.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.write(setup, f'{folder}/{setup_name}')
    for t in sorted(glob.glob(os.path.join(here, '*.txt'))):
        txt = open(t, encoding='utf-8').read().replace('{VERSION}', ver).replace('{SETUP}', setup_name)
        z.writestr(f'{folder}/{os.path.basename(t)}', ('﻿' + txt.replace('\n', '\r\n')).encode('utf-8'))
print(out, os.path.getsize(out))
