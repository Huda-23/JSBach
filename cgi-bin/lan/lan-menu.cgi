#!/bin/bash

echo "Content-Type: text/html; charset=utf-8"
echo

/bin/cat << EOM

<html>
<head>
<meta charset="utf-8">
EOM
cat ../utils/styles.css
/bin/cat << EOM

</head>
<body>
<h2>LAN</h2>

<h4><a href="/jsbach/lan/lan.cgi?comand=iniciar&" target="body">iniciar</a></h4>
<h4><a href="/jsbach/lan/lan.cgi?comand=aturar&" target="body">aturar</a></h4>
<h4><a href="/jsbach/lan/lan.cgi?comand=estat&" target="body">estat</a></h4>
<h4><a href="/jsbach/lan/lan-vlan.cgi" target="body">VLANs</a></h4>
<h4><a href="/jsbach/lan/lan-bridge.cgi" target="body">Bridge</a></h4>
</body>
</html>

EOM
