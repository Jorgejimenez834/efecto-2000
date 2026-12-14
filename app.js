(function () {
  "use strict";

  const CATEGORIAS = [
    "Todas",
    "Fallo real",
    "Pánico y sociedad",
    "Trabajo técnico",
    "Lección para hoy",
  ];

  const CLASE_CATEGORIA = {
    "Fallo real": "insignia-fallo",
    "Pánico y sociedad": "insignia-panico",
    "Trabajo técnico": "insignia-trabajo",
    "Lección para hoy": "insignia-leccion",
  };

  const usaLocales = Array.isArray(window.ANECDOTAS_LOCALES);
  const anecdotas = usaLocales
    ? window.ANECDOTAS_LOCALES
    : Array.isArray(window.ANECDOTAS_INICIALES)
      ? window.ANECDOTAS_INICIALES
      : [];

  let categoriaActiva = "Todas";

  const contenedorFiltros = document.getElementById("filtros");
  const contador = document.getElementById("contador");
  const avisoModo = document.getElementById("aviso-modo");
  const lista = document.getElementById("lista-anecdotas");

  function crearElemento(etiqueta, clase, texto) {
    const el = document.createElement(etiqueta);
    if (clase) {
      el.className = clase;
    }
    if (typeof texto === "string") {
      el.textContent = texto;
    }
    return el;
  }

  function renderizarFiltros() {
    contenedorFiltros.textContent = "";
    for (const cat of CATEGORIAS) {
      const boton = crearElemento(
        "button",
        cat === categoriaActiva ? "boton-filtro activo" : "boton-filtro",
        cat
      );
      boton.type = "button";
      boton.setAttribute("aria-pressed", String(cat === categoriaActiva));
      boton.addEventListener("click", function () {
        categoriaActiva = cat;
        renderizarFiltros();
        renderizarLista();
      });
      contenedorFiltros.appendChild(boton);
    }
  }

  function crearTarjeta(item) {
    const tarjeta = crearElemento("article", "tarjeta");

    const cabecera = crearElemento("div", "tarjeta-cabecera");
    const claseExtra = CLASE_CATEGORIA[item.categoria] || "";
    const insignia = crearElemento(
      "span",
      claseExtra ? "insignia " + claseExtra : "insignia",
      item.categoria
    );
    const meta = crearElemento("span", "meta-fecha", item.fecha + " · " + item.lugar);
    cabecera.appendChild(insignia);
    cabecera.appendChild(meta);

    const titulo = crearElemento("h3", "", item.titulo);
    const relato = crearElemento("p", "tarjeta-anecdota", item.anecdota);

    const importancia = crearElemento("p", "tarjeta-importancia");
    const etiquetaImp = crearElemento("strong", "", "Por qué importa: ");
    importancia.appendChild(etiquetaImp);
    importancia.appendChild(document.createTextNode(item.importancia));

    const pie = crearElemento("div", "tarjeta-pie");
    pie.appendChild(crearElemento("span", "", "Fuente: " + item.fuente));
    pie.appendChild(crearElemento("span", "", "Aportación de @" + item.autor));

    tarjeta.appendChild(cabecera);
    tarjeta.appendChild(titulo);
    tarjeta.appendChild(relato);
    tarjeta.appendChild(importancia);
    tarjeta.appendChild(pie);
    return tarjeta;
  }

  function renderizarLista() {
    const filtradas =
      categoriaActiva === "Todas"
        ? anecdotas
        : anecdotas.filter(function (a) {
            return a.categoria === categoriaActiva;
          });

    contador.textContent =
      "Mostrando " +
      filtradas.length +
      " de " +
      anecdotas.length +
      (anecdotas.length === 1 ? " anécdota" : " anécdotas") +
      (categoriaActiva === "Todas" ? "." : " en «" + categoriaActiva + "».");

    avisoModo.textContent = usaLocales
      ? "Datos cargados desde anecdotas/*.json (construir.py)."
      : "Mostrando las anécdotas iniciales. Si añades una nueva, ejecuta python3 construir.py y recarga esta página.";

    lista.textContent = "";
    if (filtradas.length === 0) {
      lista.appendChild(
        crearElemento("p", "vacio", "Todavía no hay anécdotas en esta categoría.")
      );
      return;
    }

    for (const item of filtradas) {
      lista.appendChild(crearTarjeta(item));
    }
  }

  renderizarFiltros();
  renderizarLista();
})();
