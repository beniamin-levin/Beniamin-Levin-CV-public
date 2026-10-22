"""Path to a LibreOffice soffice that converts without a Dock icon.

`soffice --headless` still registers with macOS as a Foreground app, so every
conversion flashes a LibreOffice icon in the Dock -- a dozen per CV, because
find_best_layout() converts once per trial (Ben, 2026-10-14). The fix is a
shim bundle under ~/Library/Application Support/cv-pipeline: a copy of the
4 MB Contents/MacOS folder plus an Info.plist with LSUIElement=true, and
symlinks to the real Frameworks/Resources. macOS then registers the process
as a UIElement (no Dock icon). The copied soffice is re-signed ad hoc because
the vendor signature is bound to the original Info.plist and the kernel kills
it (SIGKILL) once that file changes.

The shim is rebuilt whenever the installed LibreOffice version changes, and
any failure falls back to the real soffice, which still works (with icons).
"""
import os
import plistlib
import shutil
import subprocess

LIBREOFFICE_APP = '/Applications/LibreOffice.app'
REAL_SOFFICE = os.path.join(LIBREOFFICE_APP, 'Contents/MacOS/soffice')
SHIM_APP = os.path.expanduser(
    '~/Library/Application Support/cv-pipeline/LibreOfficeHeadless.app'
)
LINKED = ('Frameworks', 'Library', 'PlugIns', 'Resources', 'PkgInfo')


def _version(app):
    try:
        with open(os.path.join(app, 'Contents/Info.plist'), 'rb') as f:
            return plistlib.load(f).get('CFBundleVersion')
    except (OSError, plistlib.InvalidFileException):
        return None


def _build_shim():
    src = os.path.join(LIBREOFFICE_APP, 'Contents')
    # Packs build in parallel, so each builder works in its own temp dir and
    # the first to finish wins the rename.
    tmp = '%s.tmp%d' % (SHIM_APP, os.getpid())
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(os.path.join(tmp, 'Contents'))
    for name in LINKED:
        os.symlink(os.path.join(src, name), os.path.join(tmp, 'Contents', name))
    shutil.copytree(os.path.join(src, 'MacOS'), os.path.join(tmp, 'Contents/MacOS'),
                    symlinks=True)
    with open(os.path.join(src, 'Info.plist'), 'rb') as f:
        info = plistlib.load(f)
    info['LSUIElement'] = True
    info['CFBundleIdentifier'] = info.get('CFBundleIdentifier', 'org.libreoffice') + '.cvheadless'
    with open(os.path.join(tmp, 'Contents/Info.plist'), 'wb') as f:
        plistlib.dump(info, f)
    subprocess.run(['codesign', '--force', '--sign', '-',
                    os.path.join(tmp, 'Contents/MacOS/soffice')],
                   check=True, capture_output=True)
    if os.path.exists(SHIM_APP) and _version(SHIM_APP) != _version(LIBREOFFICE_APP):
        shutil.rmtree(SHIM_APP, ignore_errors=True)
    try:
        os.rename(tmp, SHIM_APP)
    except OSError:
        shutil.rmtree(tmp, ignore_errors=True)  # another build got there first
        if _version(SHIM_APP) != _version(LIBREOFFICE_APP):
            raise


def soffice_path():
    """The Dock-hidden shim's soffice, building it if needed; else the real one."""
    shim_soffice = os.path.join(SHIM_APP, 'Contents/MacOS/soffice')
    try:
        if not os.path.exists(shim_soffice) or _version(SHIM_APP) != _version(LIBREOFFICE_APP):
            _build_shim()
        return shim_soffice
    except (OSError, subprocess.CalledProcessError):
        return REAL_SOFFICE
