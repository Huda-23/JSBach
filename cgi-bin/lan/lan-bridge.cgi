#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Bridge"

echo "<h2>Bridge</h2>"

echo "<p><button onclick=\"location.href='/jsbach/lan/lan-bridge-crear.cgi'\">Afegir interficie</button></p>"

echo "<table>"
echo "  <tr><th>Interficie</th><th>VLAN untag</th><th>VLANs tag</th><th>Accions</th></tr>"

echo "lan configurar bridge mostrar" | nc 127.0.0.1 1234 | while IFS='|' read -r interficie untag tag; do
    [[ -z "$interficie" ]] && continue
    val_int "$interficie" || continue
    if [[ "$untag" == "0" ]]; then untag_txt="-"; else untag_txt="$untag"; fi
    if [[ "$tag" == "0" ]]; then tag_txt="-"; else tag_txt="${tag//-/, }"; fi
    echo "  <tr>"
    echo "    <td>$(html_esc "$interficie")</td>"
    echo "    <td>$(html_esc "$untag_txt")</td>"
    echo "    <td>$(html_esc "$tag_txt")</td>"
    echo "    <td>"
    echo "      <button onclick=\"location.href='/jsbach/lan/lan-bridge-modificar.cgi?int=$interficie'\">Modificar</button>"
    echo "      <button onclick=\"if(confirm('Treure $interficie del bridge?')) location.href='/jsbach/lan/lan-bridge-accio.cgi?accio=esborrar&int=$interficie'\">Esborrar</button>"
    echo "    </td>"
    echo "  </tr>"
done

echo "</table>"

pagina_fi
