#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Switchs estat"

echo "<h2>Switchs estat</h2>"

resultat=$(echo "switchs estat" | nc 127.0.0.1 1234)

if [[ "$resultat" == Error* ]]; then
    echo "<pre>$(html_esc "$resultat")</pre>"
elif [[ -z "$resultat" ]]; then
    echo "<p>No hi ha cap switch guardat.</p>"
else
    echo "<table>"
    echo "  <tr><th>Nom</th><th>IP</th><th>Estat</th></tr>"
    while IFS='|' read -r nom ip estat; do
        [[ -z "$nom" ]] && continue
        echo "  <tr>"
        echo "    <td>$(html_esc "$nom")</td>"
        echo "    <td>$(html_esc "$ip")</td>"
        echo "    <td>$(html_esc "$estat")</td>"
        echo "  </tr>"
    done <<< "$resultat"
    echo "</table>"
fi

pagina_fi
