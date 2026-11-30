#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Modificar bridge"

echo "<h2>Modificar</h2>"

interficie=$(get_param int)

if ! val_int "$interficie"; then
    echo "<pre>Error: nom d'interficie no valid</pre>"
    pagina_fi
    exit 0
fi

# Dades actuals (interface|untag|tag)
linia=$(echo "lan configurar bridge mostrar" | nc 127.0.0.1 1234 | awk -F'|' -v i="$interficie" '$1 == i { print; exit }')

if [[ -z "$linia" ]]; then
    echo "<pre>Error: la interficie $(html_esc "$interficie") no esta al bridge</pre>"
    echo "<button onclick=\"location.href='/jsbach/lan/lan-bridge.cgi'\">Tornar</button>"
    pagina_fi
    exit 0
fi

IFS='|' read -r _ untag_actual tag_actual <<< "$linia"
tags=" ${tag_actual//-/ } "

vlans=$(echo "lan configurar vlan mostrar" | nc 127.0.0.1 1234)

echo "<form action='/jsbach/lan/lan-bridge-accio.cgi' method='get'>"
echo "<input type='hidden' name='accio' value='modificar'>"
echo "<input type='hidden' name='int' value='$interficie'>"
echo "<table>"
echo "  <tr><th>Interficie</th><th>VLAN untag</th><th>VLANs tag</th></tr>"
echo "  <tr>"
echo "    <td>$(html_esc "$interficie")</td>"

echo "    <td><select name='untag'>"
if [[ "$untag_actual" == "0" ]]; then sel="selected"; else sel=""; fi
echo "      <option value='0' $sel>Cap</option>"
while IFS='|' read -r vid nom _; do
    val_vid "$vid" || continue
    if [[ "$vid" == "$untag_actual" ]]; then sel="selected"; else sel=""; fi
    echo "      <option value='$vid' $sel>$vid ($(html_esc "$nom"))</option>"
done <<< "$vlans"
echo "    </select></td>"

echo "    <td>"
while IFS='|' read -r vid nom _; do
    val_vid "$vid" || continue
    if [[ "$tags" == *" $vid "* ]]; then chk="checked"; else chk=""; fi
    echo "      <label><input type='checkbox' name='tag' value='$vid' $chk> $vid ($(html_esc "$nom"))</label><br>"
done <<< "$vlans"
echo "    </td>"

echo "  </tr>"
echo "</table>"
echo "<input type='submit' value='Modificar'>"
echo "<button type='button' onclick=\"location.href='/jsbach/lan/lan-bridge.cgi'\">Tornar</button>"
echo "</form>"

pagina_fi
