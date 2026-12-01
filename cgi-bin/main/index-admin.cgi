#!/bin/bash

source /usr/local/JSBach/scripts/utils/variables.conf

echo "Content-Type:text/html;charset=utf-8"
echo
echo "<html>"
echo "<head>"
echo "<title>Administrant el Router</title>"
echo "<meta http-equiv=Content-Type content='text/html; charset=utf-8'>"
echo "<meta content='MSHTML 6.00.2900.3660' name=GENERATOR>"

cat ../utils/styles.css

echo "</head>"
echo "<body link='#E9AB17' vlink='#E9AB17' alink='#E9AB17'>"

PROMPT=$(echo "prompt" | nc 127.0.0.1 1234)
echo "<h2 align='center'>Administrant el Router '$HOSTNAME' amb '$DIR_PROJECTE' '$PROMPT'</h2>"

echo "<script>"

#nova funcio

#########################################################################
#Exemple nova funcio
echo "function wan(){"
echo "window.top.frames['menu'].location.href='/jsbach/wan/wan-menu.cgi';"
echo "window.top.frames['body'].location.href='/jsbach/wan/wan.cgi?comand=estat&';"
echo "}"
#########################################################################

#########################################################################
#Funcio enrutar
echo "function enrutar(){"
echo "window.top.frames['menu'].location.href='/jsbach/enrutar/enrutar-menu.cgi';"
echo "window.top.frames['body'].location.href='/jsbach/enrutar/enrutar.cgi?comand=estat&';"
echo "}"
#########################################################################

#########################################################################
#Funcio lan
echo "function lan(){"
echo "window.top.frames['menu'].location.href='/jsbach/lan/lan-menu.cgi';"
echo "window.top.frames['body'].location.href='/jsbach/lan/lan-vlan.cgi';"
echo "}"
#########################################################################

#########################################################################
#Funcio switchs
echo "function switchs(){"
echo "window.top.frames['menu'].location.href='/jsbach/switchs/switchs-menu.cgi';"
echo "window.top.frames['body'].location.href='/jsbach/switchs/switchs.cgi';"
echo "}"
#########################################################################

echo "</script>"

echo "<table width='100%'>"
echo "  <tr>"
echo "  <td>"
#nou boto
#########################################################################
#Exemple nou boto
echo "      <button onclick='wan()'>WAN</button>"
#########################################################################

#########################################################################
#Boto enrutar
echo "      <button onclick='enrutar()'>ENRUTAR</button>"
#########################################################################

#########################################################################
#Boto lan
echo "      <button onclick='lan()'>LAN</button>"
#########################################################################

#########################################################################
#Boto switchs
echo "      <button onclick='switchs()'>SWITCHS</button>"
#########################################################################
echo "  </td>"
echo "  </tr>"
echo "</table>"

echo "</body>"
echo "</html>"
