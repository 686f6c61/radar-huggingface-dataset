# WeyAr/avenox-press

## Resumen

Avenox Press no es un modelo de lenguaje, sino una aplicacion de escritorio portable para Windows desarrollada por WeyAr (bajo la marca Avenox Studio) que convierte Markdown a HTML y HTML a Markdown. El repositorio de Hugging Face `WeyAr/avenox-press` actua como punto de distribucion del binario `avenox-press.exe` (aproximadamente 8 MB, Windows x64), junto con iconos y capturas de pantalla. Esta escrita en Rust con la libreria de interfaz grafica egui.

El problema que resuelve es la conversion rapida de marcado sin depender de servicios en linea ni de instalacion: el ejecutable funciona sin conexion a internet y sin instalador. La interfaz divide la ventana en dos paneles con un separador arrastrable, con vista formateada por defecto y un conmutador para ver el codigo fuente HTML. Incluye copia enriquecida al portapapeles (CF_HTML mas texto plano), lo que permite pegar en Word, correo o Telegram conservando negritas, tablas y notas al pie.

Es relevante como utilidad de escritorio ligera para desarrolladores y redactores que trabajan con documentacion Markdown, y ofrece modos de linea de comandos (`--copy-rich`, `--copy-code`, `--copy-md`) para automatizar la conversion en flujos de trabajo. No dispone de parametros, pesos, contexto ni capacidades de inferencia: no es un modelo entrenado y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (aplicacion de escritorio en Rust con egui, no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Interfaz en ruso e ingles |
| Licencia | No disponible |
| Formato de pesos | No aplica (binario `avenox-press.exe`, Windows x64, aproximadamente 8 MB) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. Avenox Press es una aplicacion nativa de escritorio implementada en Rust sobre egui, empaquetada como un unico ejecutable `.exe` para Windows x64 sin instalador y sin dependencia de red. El repositorio tambien incluye los recursos graficos `icon_light.ico` y `icon_dark.ico`, y capturas de la interfaz en tema oscuro, tema claro, disposicion vertical, modo inverso y interfaz en ingles.

La funcionalidad se apoya en conversores de marcado Markdown a HTML y HTML a Markdown, con soporte de encabezados h1-h6, negrita, cursiva, tachado, codigo en linea, bloques de codigo con lenguaje, listas anidadas y ordenadas, casillas de verificacion, citas, tablas con alineacion (`:---:`), separadores, enlaces, imagenes y notas al pie con numeracion automatica por primera mencion. La copia al portapapeles genera CF_HTML mas una alternativa en texto plano.

## Capacidades

- Conversion Markdown a HTML y HTML a Markdown con un boton de alternancia junto al logotipo.
- Interfaz de doble panel con separador arrastrable y disposicion horizontal o vertical.
- Vista formateada por defecto y conmutador para mostrar el codigo HTML fuente (desactivado por defecto).
- Copia enriquecida al portapapeles compatible con Word, correo y Telegram, conservando negritas, tablas y notas al pie.
- Tema oscuro y claro, e interfaz en ruso e ingles con boton Ru/En.
- Entrada flexible: escritura directa, Ctrl+V, arrastrar y soltar archivos `.md`/`.html` y apertura por argumento de linea de comandos.
- Modos de automatizacion: `--copy-rich`, `--copy-code`, `--copy-md`, y flags de arranque `--vertical`, `--light`, `--en`, `--h2m`, `--frac=0.3..0.8`.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Redaccion de documentacion tecnica: el usuario escribe Markdown en el panel izquierdo y ve el HTML formateado en el derecho, con opcion de inspeccionar el codigo fuente antes de publicarlo.
- Conversion masiva en scripts: los modos `--copy-rich`, `--copy-code` y `--copy-md` permiten integrar la herramienta en archivos por lotes o tareas programadas que conviertan `.md` a `.html` sin abrir la interfaz.
- Publicacion en gestores de contenido: se copia el HTML generado con `--copy-code` y se pega directamente en el editor fuente de un CMS, evitando reescribir el marcado manualmente.
- Preparacion de correos y documentos en Word: la copia enriquecida (CF_HTML) traslada negritas, tablas y notas al pie a Word o a un cliente de correo sin perder el formato.
- Trabajo sin conexion en entornos restringidos: al ser un ejecutable portable sin instalacion ni acceso a red, encaja en equipos con politicas de bloqueo de software o sin internet.
- Conversion inversa de paginas HTML a Markdown: el modo HTML a Markdown permite recuperar contenido de paginas o fragmentos HTML para llevarlo a un repositorio de documentacion o a un wiki.
- Revision de tablas y notas al pie: la vista formateada y la numeracion automatica de notas por primera mencion facilitan comprobar el resultado antes de exportar.
- Distribucion interna: el binario de aproximadamente 8 MB se puede compartir por red corporativa y ejecutar sin instalador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una aplicacion de escritorio y no de un modelo, no existen metricas de rendimiento de inferencia aplicables.

## Requisitos de hardware

- VRAM: no aplica; la aplicacion no realiza inferencia sobre GPU.
- GPU recomendadas: no disponible; no requiere GPU.
- Portabilidad: funciona en Windows x64 con CPU y memoria suficiente para la interfaz egui y el tamaño del documento procesado; no se especifica un minimo de RAM en la informacion proporcionada.
- Despliegue: ejecutable portable `avenox-press.exe` (aproximadamente 8 MB) descargado desde la pestana Files and versions; requiere Windows x64.
- Alternativas de despliegue: no disponible (no existe version web, contenedor ni paquete para Linux o macOS en la informacion disponible).
- Latencia y throughput: no disponibles; la conversion es local y depende del tamaño del documento.

## Comparativa con modelos similares

| Herramienta | Tipo | Interfaz | Modos automaticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avenox Press | Conversion Markdown a HTML y HTML a Markdown | Escritorio, portable Windows | Si (`--copy-rich`, `--copy-code`, `--copy-md`) | No disponible | Windows x64, aproximadamente 8 MB |
| Pandoc | Conversion de documentos con multiples formatos | Linea de comandos | Si (formato de entrada y salida) | No disponible en la informacion dada | Multiplataforma |
| Herramientas de conversion Markdown a HTML en linea | Conversion en navegador | Web | No disponible | No disponible | Dependen de conexion |

No hay disponibles datos de benchmarks ni comparativas de rendimiento para Avenox Press en la informacion proporcionada. La comparativa se limita a caracteristicas funcionales observadas en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts ni dispone de razonamiento, codigo o vision.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial requiere contactar previamente con el autor para conocer las condiciones.
- El repositorio muestra 0 descargas y 0 likes, y el tamano reportado es de 0.0 GB, aunque la model card indica que el ejecutable pesa aproximadamente 8 MB; conviene verificar la pestana Files and versions antes de confiar en el contenido.
- Solo se distribuye para Windows x64; no hay versiones para Linux, macOS ni contenedores.
- La interfaz solo esta disponible en ruso e ingles; no hay interfaz en castellano.
- No se documenta la cobertura exacta de especificaciones de Markdown o HTML soportadas, por lo que es posible que existan diferencias de formato en tablas complejas, extensiones o HTML no estandar.
- Al ser un ejecutable sin instalador y sin firma mencionada en la informacion disponible, puede activar avisos de seguridad de Windows; no se aportan hashes de verificacion.
- No se describen pruebas de seguridad ni auditorias del binario distribuido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WeyAr/avenox-press
