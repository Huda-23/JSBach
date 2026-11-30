#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Afegir interficie al bridge"

echo "<h2>Afegir interficie al bridge</h2>"

# Interficies que es poden afegir, menys les que ja hi son
usades=$(echo "lan configurar bridge mostrar" | nc 127.0.0.1 1234 | cut -d'|' -f1)
disponibles=$(echo "lan configurar bridge mostrar interfaces" | nc 127.0.0.1 1234 | grep -vxF -f <(echo "${usades:-__cap__}"))

# VLANs que hi ha (vid|nom|...)
vlans=$(echo "lan configurar vlan mostrar" | nc 127.0.0.1 1234)

if [[ -z "$disponibles" ]]; then
    echo "<pre>No hi ha cap interficie disponible per afegir.</pre>"
    echo "<button onclick=\"location.href='/jsbach/lan/lan-bridge.cgi'\">Tornar</button>"
    pagina_fi
    exit 0
fi

echo "<form action='/jsbach/lan/lan-bridge-accio.cgi' method='get'>"
echo "<input type='hidden' name='accio' value='crear'>"
echo "<table>"
echo "  <tr><th>Interficie</th><th>VLAN untag</th><th>VLANs tag</th></tr>"
echo "  <tr>"

echo "    <td><select name='int'>"
while read -r i; do
    [[ -z "$i" ]] && continue
    val_int "$i" || continue
    echo "      <option value='$i'>$(html_esc "$i")</option>"
done <<< "$disponibles"
echo "    </select></td>"

echo "    <td><select name='untag'>"
echo "      <option value='0'>Cap</option>"
while IFS='|' read -r vid nom _; do
    val_vid "$vid" || continue
    echo "      <option value='$vid'>$vid ($(html_esc "$nom"))</option>"
done <<< "$vlans"
echo "    </select></td>"

echo "    <td>"
while IFS='|' read -r vid nom _; do
    val_vid "$vid" || continue
    echo "      <label><input type='checkbox' name='tag' value='$vid'> $vid ($(html_esc "$nom"))</label><br>"
done <<< "$vlans"
echo "    </td>"

echo "  </tr>"
echo "</table>"
echo "<input type='submit' value='Afegir'>"
echo "<button type='button' onclick=\"location.href='/jsbach/lan/lan-bridge.cgi'\">Tornar</button>"
echo "</form>"

pagina_fi
