"""Swap the web app inside an existing X-Lunar APK.

The native code (MainActivity, AdBlocker, Capacitor plugins) lives in classes.dex and is kept
as-is. This replaces assets/public/* and assets/adblock-*.txt with the files in web/, drops the
old signature, and writes an unsigned APK. Signing and zipalign happen in the workflow.

usage: repack_apk.py BASE_APK WEB_DIR OUT_APK
"""
import sys, zipfile, os, re

base, webdir, out = sys.argv[1:4]
ADBLOCK_DIR = os.path.join(webdir, "adblock")
PUBLIC_DIR = os.path.join(webdir, "public")

# Entries that must stay uncompressed for Android (resources table and native libs).
STORED = re.compile(r"^(resources\.arsc$|lib/)")
# Old signature files; the signer writes new ones.
OLD_SIG = re.compile(r"^META-INF/(MANIFEST\.MF|.*\.(SF|RSA|DSA|EC))$")

def skip(name):
    if name.startswith("assets/public/") or re.match(r"^assets/adblock-.*\.txt$", name):
        return True
    return bool(OLD_SIG.match(name))

with zipfile.ZipFile(base) as zin, zipfile.ZipFile(out, "w") as zout:
    for info in zin.infolist():
        if skip(info.filename):
            continue
        ctype = zipfile.ZIP_STORED if STORED.match(info.filename) else zipfile.ZIP_DEFLATED
        zout.writestr(zipfile.ZipInfo(info.filename, info.date_time), zin.read(info.filename), compress_type=ctype)
    for root, _, files in os.walk(PUBLIC_DIR):
        for f in files:
            full = os.path.join(root, f)
            arc = "assets/public/" + os.path.relpath(full, PUBLIC_DIR).replace(os.sep, "/")
            zout.write(full, arc, compress_type=zipfile.ZIP_DEFLATED)
    for f in sorted(os.listdir(ADBLOCK_DIR)):
        zout.write(os.path.join(ADBLOCK_DIR, f), "assets/" + f, compress_type=zipfile.ZIP_DEFLATED)
print("wrote", out)
