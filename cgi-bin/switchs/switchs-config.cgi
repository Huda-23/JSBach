#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Switchs configuracio"

echo "<h2>Switchs configuracio</h2>"

echo "<p><button onclick=\"location.href='/jsbach/switchs/switchs-crear.cgi'\">Guardar nou switch</button></p>"

# Estat de cada switch (nom|ip|estat), per afegir-lo a la taula
estats=$(echo "switchs estat" | nc 127.0.0.1 1234)

echo "<table>"
echo "  <tr><th>Nom</th><th>IP</th><th>Community</th><th>Usuari</th><th>Estat</th><th>Accions</th></tr>"

echo "switchs configurar mostrar" | nc 127.0.0.1 1234 | while IFS='|' read -r nom ip community usuari; do
    [[ -z "$nom" ]] && continue
    val_nom "$nom" || continue
    echo "  <tr>"
    echo "    <td>$(html_esc "$nom")</td>"
    echo "    <td>$(html_esc "$ip")</td>"
    echo "    <td>$(html_esc "$community")</td>"
    echo "    <td>$(html_esc "$usuari")</td>"
    estat=$(echo "$estats" | awk -F'|' -v n="$nom" '$1==n {print $3}')
    echo "    <td>$(html_esc "${estat:-?}")</td>"
    echo "    <td>"
    echo "      <button onclick=\"if(confirm('Esborrar el switch $nom?')) location.href='/jsbach/switchs/switchs-accio.cgi?accio=esborrar&nom=$nom'\">Esborrar</button>"
    # Pendent: enviar conf (formulari del company)
    echo "      <button onclick=\"location.href='/jsbach/switchs/switchs-accio.cgi?accio=mostrar_run&nom=$nom'\">Mostrar run</button>"
    echo "      <button onclick=\"if(confirm('Salvar la configuracio del switch $nom?')) location.href='/jsbach/switchs/switchs-accio.cgi?accio=salvar_conf&nom=$nom'\">Salvar conf</button>"
    echo "      <button disabled title='Pendent'>Enviar conf</button>"
    echo "    </td>"
    echo "  </tr>"
done

echo "</table>"

pagina_fi
