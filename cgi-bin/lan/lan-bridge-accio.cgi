#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Bridge"

accio=$(get_param accio)
interficie=$(get_param int)
untag=$(get_param untag)
[[ -z "$untag" ]] && untag=0
# Les VLAN tag venen com tag=2&tag=3 -> es junten amb guio (2-3); si no n'hi ha, 0
tag=$(get_params tag | paste -sd- -)
[[ -z "$tag" ]] && tag=0

echo "<h2>Bridge $accio</h2>"

# Es valida aqui (el que s'envia al servei no pot dur espais ni caracters
# estranys) i el backend torna a validar-ho tot (inclos que les VLAN existeixin).
ordre=""
error=""

if ! val_int "$interficie"; then
    error="el nom de la interficie no es valid"
else
    case "$accio" in
        crear|modificar)
            if [[ "$untag" != "0" ]] && ! val_vid "$untag"; then
                error="la VLAN untag no es valida"
            elif [[ "$tag" != "0" ]] && ! [[ "$tag" =~ ^[0-9]{1,4}(-[0-9]{1,4})*$ ]]; then
                error="les VLAN tag no son valides"
            elif [[ "$accio" == "crear" ]]; then
                ordre="lan configurar bridge guardar $interficie $untag $tag"
            else
                ordre="lan configurar bridge modificar $interficie $untag $tag"
            fi
            ;;
        esborrar)
            ordre="lan configurar bridge esborrar $interficie"
            ;;
        *)
            error="accio desconeguda"
            ;;
    esac
fi

if [[ -n "$error" ]]; then
    resultat="Error: $error"
else
    resultat=$(echo "$ordre" | nc 127.0.0.1 1234)
fi

echo "<pre>$(html_esc "$resultat")</pre>"
echo "<button onclick=\"location.href='/jsbach/lan/lan-bridge.cgi'\">Tornar al bridge</button>"

pagina_fi
