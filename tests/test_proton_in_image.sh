#!/bin/bash
# slate-gaming depends on slate-proton, which is built apart (GE-Proton):
# the image build has to take it in, like slate-wine.
#   tests/test_proton_in_image.sh
here=$(cd "$(dirname "$0")/.." && pwd)
bad=0
fail() { echo "FAIL: $*"; bad=1; }
deps=$(awk '/^Package: slate-gaming/{p=1} p&&/^$/{exit} p' "$here/packages/slate-base/debian/control")
if grep -q 'slate-proton' <<<"$deps"; then
    grep -q '^ *add_proton_debs "\$debs"' "$here/build.sh" || fail "slate-gaming needs slate-proton, build.sh never adds it"
    grep -q 'PROTON_DEBS' "$here/build.sh" || fail "build.sh has no PROTON_DEBS"
fi
[ "$bad" = 0 ] && echo "ok: slate-proton goes into the image"
exit "$bad"
