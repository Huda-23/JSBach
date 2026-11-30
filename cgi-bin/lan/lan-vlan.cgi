#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "VLANs"

echo "<h2>VLANs</h2>"

echo "<p><button onclick=\"location.href='/jsbach/lan/lan-vlan-crear.cgi'\">Crear VLAN</button></p>"

echo "<table>"
echo "  <tr><th>VID</th><th>Nom</th><th>Xarxa</th><th>Gateway</th><th>Interficie</th><th>Accions</th></tr>"

echo "lan configurar vlan mostrar" | nc 127.0.0.1 1234 | while IFS='|' read -r vid nom xarxa gateway interficie; do
    [[ -z "$vid" ]] && continue
    val_vid "$vid" || continue
    echo "  <tr>"
    echo "    <td>$(html_esc "$vid")</td>"
    echo "    <td>$(html_esc "$nom")</td>"
    echo "    <td>$(html_esc "$xarxa")</td>"
    echo "    <td>$(html_esc "$gateway")</td>"
    echo "    <td>$(html_esc "$interficie")</td>"
    echo "    <td>"
    echo "      <button onclick=\"location.href='/jsbach/lan/lan-vlan-modificar.cgi?vid=$vid'\">Modificar</button>"
    # Les VLAN 1 i 2 no es poden esborrar
    if [[ "$vid" != "1" && "$vid" != "2" ]]; then
        echo "      <button onclick=\"if(confirm('Esborrar la VLAN $vid?')) location.href='/jsbach/lan/lan-vlan-accio.cgi?accio=esborrar&vid=$vid'\">Esborrar</button>"
    fi
    echo "    </td>"
    echo "  </tr>"
done

echo "</table>"

pagina_fi
