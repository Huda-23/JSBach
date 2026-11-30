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
<h2>ENRUTAR</h2>

<h4><a href="/jsbach/enrutar/enrutar.cgi?comand=iniciar&" target="body">iniciar</a></h4>
<h4><a href="/jsbach/enrutar/enrutar.cgi?comand=aturar&" target="body">aturar</a></h4>
<h4><a href="/jsbach/enrutar/enrutar.cgi?comand=estat&" target="body">estat</a></h4>
</body>
</html>

EOM
