#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "VLANs"

accio=$(get_param accio)
vid=$(get_param vid)
nom=$(get_param nom)
xarxa=$(get_param xarxa)
gateway=$(get_param gateway)

echo "<h2>VLAN $accio</h2>"

# Es valida aqui (el que s'envia al servei no pot dur espais ni caracters
# estranys) i el backend torna a validar-ho tot.
ordre=""
error=""

case "$accio" in
    crear|modificar)
        if ! val_vid "$vid"; then
            error="el vid ha de ser un numero entre 1 i 4094"
        elif ! val_nom "$nom"; then
            error="el nom nomes pot tenir lletres, numeros, - i _ (maxim 32, sense espais)"
        elif ! val_cidr "$xarxa"; then
            error="la xarxa no es valida (format 10.0.3.0/24)"
        elif ! val_cidr "$gateway"; then
            error="el gateway no es valid (format 10.0.3.1/24)"
        elif [[ "$accio" == "crear" ]]; then
            ordre="lan configurar vlan guardar $vid $nom $xarxa $gateway"
        else
            ordre="lan configurar vlan modificar $vid $nom $xarxa $gateway"
        fi
        ;;
    esborrar)
        if ! val_vid "$vid"; then
            error="el vid ha de ser un numero entre 1 i 4094"
        elif [[ "$vid" == "1" || "$vid" == "2" ]]; then
            error="la VLAN $vid no es pot esborrar"
        else
            ordre="lan configurar vlan esborrar $vid"
        fi
        ;;
    *)
        error="accio desconeguda"
        ;;
esac

if [[ -n "$error" ]]; then
    resultat="Error: $error"
else
    resultat=$(echo "$ordre" | nc 127.0.0.1 1234)
fi

echo "<pre>$(html_esc "$resultat")</pre>"
echo "<button onclick=\"location.href='/jsbach/lan/lan-vlan.cgi'\">Tornar a les VLANs</button>"

pagina_fi
