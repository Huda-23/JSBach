#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Modificar VLAN"

echo "<h2>Modificar</h2>"

vid=$(get_param vid)

if ! val_vid "$vid"; then
    echo "<pre>Error: vid no valid</pre>"
    pagina_fi
    exit 0
fi

# Dades actuals de la VLAN (vid|nom|xarxa|gateway|interficie)
linia=$(echo "lan configurar vlan mostrar" | nc 127.0.0.1 1234 | awk -F'|' -v v="$vid" '$1 == v { print; exit }')

if [[ -z "$linia" ]]; then
    echo "<pre>Error: no existeix la VLAN $(html_esc "$vid")</pre>"
    echo "<button onclick=\"location.href='/jsbach/lan/lan-vlan.cgi'\">Tornar</button>"
    pagina_fi
    exit 0
fi

IFS='|' read -r _ nom xarxa gateway _ <<< "$linia"

echo "<form action='/jsbach/lan/lan-vlan-accio.cgi' method='get'>"
echo "<input type='hidden' name='accio' value='modificar'>"
echo "<input type='hidden' name='vid' value='$vid'>"
echo "<table>"
echo "  <tr><th>VID</th><th>Nom</th><th>Xarxa</th><th>Gateway</th></tr>"
echo "  <tr>"
echo "    <td>$vid</td>"
echo "    <td><input type='text' name='nom' size='15' value='$(html_esc "$nom")' required></td>"
echo "    <td><input type='text' name='xarxa' size='18' value='$(html_esc "$xarxa")' required></td>"
echo "    <td><input type='text' name='gateway' size='18' value='$(html_esc "$gateway")' required></td>"
echo "  </tr>"
echo "</table>"
echo "<input type='submit' value='Modificar'>"
echo "<button type='button' onclick=\"location.href='/jsbach/lan/lan-vlan.cgi'\">Tornar</button>"
echo "</form>"

pagina_fi
