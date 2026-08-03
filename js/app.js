/* ==================================================================================
Proyecto: Heart
Version: V2
Archivo: app.js
Autor: Nelav_404
Sprint: SP-002
Nombre: Base visual del proyecto
Estado: en desarrollo
-----------------------------------------------------------
Descripcion:
    Inicializa la aplicacion y verifica que la estructura principal se haya cargado correctamente.
=================================================================================*/

/**
 * Inicializa la aplicacion.
 * Verifica que los contenedores principales existan en el DOM.
 */

function init() {

    const heartContainer = document.getElementById("heart-container");
    const messageContainer = document.getElementById("message-container");

    console.log("Heart Container: ", heartContainer);
    console.log("Message Container: ", messageContainer);
    
    console.log("Heart V2 iniciado correctamente. ❤️")
}

/*  Inicio de la aplicacion */

init()