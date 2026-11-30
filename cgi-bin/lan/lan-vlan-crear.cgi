#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Crear VLAN"

echo "<h2>Crear VLAN</h2>"

cat << 'EOM'
<form action="/jsbach/lan/lan-vlan-accio.cgi" method="get">
<input type="hidden" name="accio" value="crear">
<table>
  <tr><th>VID</th><th>Nom</th><th>Xarxa</th><th>Gateway</th></tr>
  <tr>
    <td><input type="text" name="vid" size="5" placeholder="3" required></td>
    <td><input type="text" name="nom" size="15" placeholder="Invitats" required></td>
    <td><input type="text" name="xarxa" size="18" placeholder="10.0.3.0/24" required></td>
    <td><input type="text" name="gateway" size="18" placeholder="10.0.3.1/24" required></td>
  </tr>
</table>
<input type="submit" value="Crear">
<button type="button" onclick="location.href='/jsbach/lan/lan-vlan.cgi'">Tornar</button>
</form>
EOM

pagina_fi
