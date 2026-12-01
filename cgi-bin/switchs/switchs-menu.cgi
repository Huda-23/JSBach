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
<h2>SWITCHS</h2>

<h4><a href="/jsbach/switchs/switchs.cgi" target="body">estat</a></h4>
<h4><a href="/jsbach/switchs/switchs-config.cgi" target="body">configuracio</a></h4>
</body>
</html>

EOM
