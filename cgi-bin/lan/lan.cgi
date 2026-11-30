#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "LAN"

comand=$(get_param comand)

case "$comand" in
    iniciar|aturar|estat)
        echo "<h2>LAN $comand </h2>"
        echo "<pre>$(echo "lan $comand" | nc 127.0.0.1 1234)</pre>"
        ;;
    *)
        echo "<pre>Error: comand desconegut</pre>"
        ;;
esac

pagina_fi
