/*
 * Muestra los datos de la instancia que atiende la petición.
 *
 * El navegador no puede consultar el servicio de metadatos de EC2 (169.254.169.254): esa dirección
 * solo existe dentro de la instancia. Por eso el UserData de ec2.yml y del Launch Template consulta
 * los metadatos durante el despliegue y escribe "instance.json" junto a esta página. Aquí solo se lee
 * ese archivo. Si no existe (por ejemplo, al abrir la página en local), se indica claramente que no hay
 * datos reales en lugar de inventarlos.
 */
(function () {
  "use strict";

  var CAMPOS = {
    "instance-id": "instance_id",
    "az": "availability_zone",
    "ip-privada": "private_ip",
    "ip-publica": "public_ip",
    "region": "region"
  };

  function texto(id, valor) {
    var el = document.getElementById(id);
    if (el) { el.textContent = valor; }
  }

  function vacio(valor) {
    return valor === undefined || valor === null || String(valor).trim() === "";
  }

  function fechaLegible(iso) {
    if (vacio(iso)) { return "—"; }
    var fecha = new Date(iso);
    if (isNaN(fecha.getTime())) { return iso; }
    return fecha.toLocaleString("es-CO", {
      dateStyle: "long",
      timeStyle: "medium",
      timeZone: "America/Bogota"
    }) + " (hora de Colombia)";
  }

  function estado(clase, mensaje) {
    var el = document.getElementById("estado");
    el.className = "estado estado--" + clase;
    texto("estado-texto", mensaje);
  }

  function mostrar(datos) {
    Object.keys(CAMPOS).forEach(function (id) {
      var valor = datos[CAMPOS[id]];
      texto(id, vacio(valor) ? "—" : valor);
    });

    // Las instancias del ASG están en subredes privadas y no tienen IP pública: se explica en vez de dejar un guion.
    var ipPublica = document.getElementById("ip-publica");
    if (vacio(datos.public_ip)) {
      ipPublica.className = "valor valor--nota";
      ipPublica.textContent = "Sin IP pública (subred privada, tráfico vía ALB)";
    } else {
      ipPublica.className = "valor valor--mono";
    }

    var origen = datos.role || "Instancia EC2";
    if (!vacio(datos.instance_type)) { origen += " · " + datos.instance_type; }
    texto("origen", origen);
    texto("despliegue", fechaLegible(datos.deployed_at));

    var version = vacio(datos.app_version) ? "—" : datos.app_version;
    if (!vacio(datos.launch_template_version)) {
      version += " · Launch Template v" + datos.launch_template_version;
    }
    texto("version", version);

    estado("ok", "Servidor en línea");
    document.getElementById("aviso").hidden = true;
  }

  function sinDatos(motivo) {
    Object.keys(CAMPOS).forEach(function (id) { texto(id, "—"); });
    texto("origen", "Sin datos de instancia");
    texto("despliegue", "—");
    texto("version", "—");
    var aviso = document.getElementById("aviso");
    aviso.hidden = false;
    aviso.textContent = motivo;
  }

  function consultar() {
    estado("cargando", "Consultando…");
    texto("consulta", new Date().toLocaleTimeString("es-CO", { timeZone: "America/Bogota" }));

    // "no-store" evita que el navegador muestre los datos de otra instancia guardados en caché.
    fetch("instance.json?t=" + Date.now(), { cache: "no-store" })
      .then(function (respuesta) {
        if (!respuesta.ok) { throw new Error("HTTP " + respuesta.status); }
        return respuesta.json();
      })
      .then(mostrar)
      .catch(function (error) {
        var local = location.protocol === "file:" ||
          location.hostname === "localhost" || location.hostname === "127.0.0.1";
        if (local) {
          estado("local", "Modo local");
          sinDatos("Página abierta fuera de AWS: no existe instance.json, que solo se genera en la instancia durante el despliegue.");
        } else {
          estado("error", "Sin datos de la instancia");
          sinDatos("No se pudo leer instance.json (" + error.message + "). Revisar el log de despliegue en logs/deploy/ del bucket.");
        }
      });
  }

  document.getElementById("recargar").addEventListener("click", consultar);
  consultar();
})();
