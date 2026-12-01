#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Guardar nou switch"

echo "<h2>Guardar nou switch</h2>"

cat << 'EOM'
<form action="/jsbach/switchs/switchs-accio.cgi" method="get">
<input type="hidden" name="accio" value="guardar">
<table>
  <tr><th>Nom</th><th>IP</th><th>Community</th><th>Usuari</th><th>Password</th></tr>
  <tr>
    <td><input type="text" name="nom" size="15" placeholder="sw-aula" required></td>
    <td><input type="text" name="ip" size="15" placeholder="10.0.1.20" required></td>
    <td><input type="text" name="community" size="10" value="public" required></td>
    <td><input type="text" name="usuari" size="10" placeholder="admin" required></td>
    <td><input type="password" name="password" size="10" required></td>
  </tr>
</table>
<input type="submit" value="Guardar">
<button type="button" onclick="location.href='/jsbach/switchs/switchs-config.cgi'">Tornar</button>
</form>
EOM

pagina_fi
