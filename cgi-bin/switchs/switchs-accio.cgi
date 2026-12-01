#!/bin/bash

source ../utils/cgi_funcions

pagina_inici "Switchs"

accio=$(get_param accio)
nom=$(get_param nom)
ip=$(get_param ip)
community=$(get_param community)
usuari=$(get_param usuari)
password=$(get_param password)

echo "<h2>Switch $(html_esc "$accio")</h2>"

# Es valida aqui (el que s'envia al servei no pot dur espais ni caracters
# estranys) i el backend torna a validar-ho tot.
ordre=""
error=""

case "$accio" in
    guardar)
        if ! val_nom "$nom"; then
            error="el nom nomes pot tenir lletres, numeros, - i _ (maxim 32, sense espais)"
        elif ! val_ip "$ip"; then
            error="la ip no es valida (format 10.0.1.20)"
        elif ! val_text "$community"; then
            error="la community no es valida (sense espais ni cometes)"
        elif ! val_text "$usuari"; then
            error="l'usuari no es valid (sense espais ni cometes)"
        elif ! val_text "$password"; then
            error="el password no es valid (sense espais ni cometes)"
        else
            ordre="switchs configurar guardar $nom $ip $community $usuari $password"
        fi
        ;;
    esborrar|mostrar_run|salvar_conf)
        if ! val_nom "$nom"; then
            error="el nom no es valid"
        else
            ordre="switchs configurar $accio $nom"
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
echo "<button onclick=\"location.href='/jsbach/switchs/switchs-config.cgi'\">Tornar als switchs</button>"

pagina_fi
