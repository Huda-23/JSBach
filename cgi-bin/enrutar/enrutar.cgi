#!/bin/bash

echo "Content-type: text/html; charset=utf-8"
echo ""

echo "<html>"
echo "<head>"
echo "    <meta charset='utf-8'>"
echo "    <title>ENRUTAR</title>"

cat ../utils/styles.css

echo "</head>"
echo "<body>"

# Torna el valor d'un parametre GET (ex: get_param comand)
get_param() {
    echo "$QUERY_STRING" | tr '&' '\n' | sed -n "s/^$1=//p" | head -n1
}

comand=$(get_param comand)

case "$comand" in
    iniciar|aturar|estat)
        echo "<h2>ENRUTAR $comand </h2>"
        echo "<pre>$(echo "enrutar $comand" | nc 127.0.0.1 1234)</pre>"
        ;;
    *)
        echo "<pre>Error: comand desconegut</pre>"
        ;;
esac

echo "</body>"
echo "</html>"
