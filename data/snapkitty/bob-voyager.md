# Snapkitty/bob-voyager

## Resumen

BOB VOYAGER es un sistema de telemetria aeroespacial en tiempo real que rastrea la Estacion Espacial Internacional (NORAD 25544, modulo ZARYA) mediante una maquina de pila Forth. Lo desarrolla el colectivo SnapKitty Collective y se distribuye a traves del repositorio de Hugging Face Snapkitty/bob-voyager. No es un modelo de lenguaje: es una aplicacion Node.js sin dependencias que expone una API HTTP con datos orbitales calculados en vivo y un interprete Forth en el navegador para ejecutar calculos fisicos sobre la pila.

El sistema consulta la API de wheretheiss.at cada 4,5 segundos, calcula elementos keplerianos (velocidad vis-viva, delta-v de reboost, periodo orbital, huella terrestre, angulos de elevacion a seis estaciones de seguimiento) y sella cada actualizacion con una cadena de hashes SHA-256 append-only (WORM, write once read many). La capa educativa SEIT (Saint Errant Digital Institute) lo emplea como curriculo aeroespacial en vivo.

Su relevancia actual es acotada: no compite en la categoria de modelos generativos ni publica pesos, benchmarks ni capacidades de inferencia. Es una herramienta de visualizacion y auditoria de telemetria orbital con licencia propietaria (Sovereign Source License), lo que limita su reutilizacion comercial. La etiqueta `agents` del repositorio no se corresponde con ningun componente de agente autonomo descrito en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion Node.js (backend) + interprete Forth en cliente (JavaScript) + API HTTP; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Sovereign Source License (propietaria, definida como `other`) |
| Formato de pesos | no disponible (no hay pesos; codigo fuente `.mjs` y `.html`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres capas: un backend Node.js 18+ sin dependencias (`src/server.mjs`) que sondea la API de wheretheiss.at cada 4,5 segundos; un conjunto de seis endpoints HTTP (`/api/telemetry`, `/api/worm`, `/api/track`, `/api/orbital`, `/api/groundstations`, `/api/health`); y un frontend (`public/index.html`) con un interprete Forth y un globo Canvas. Los datos se persisten en dos ficheros JSONL append-only: `data/worm_chain.jsonl` (cadena de sellos criptograficos) y `data/telemetry.jsonl` (historial completo).

No existe entrenamiento, ajuste fino ni proceso de alineacion (RLHF/DPO) porque no hay modelo de aprendizaje automatico. La "inteligencia" del sistema reside en formulas de mecanica orbital clasica con constantes estandar: parametro gravitacional terrestre mu = 398.600,4418 km³/s², ecuacion vis-viva v² = mu(2/r - 1/a), periodo T = 2*pi*sqrt(a³/mu), inclinacion 51,6 grados y excentricidad 0,0001698. La innovacion tecnica destacable es la cadena WORM: cada evento se sella como hash_n = SHA-256(hash_{n-1} | evento | timestamp), lo que aporta evidencia a prueba de manipulacion sobre la telemetria registrada.

## Capacidades

- Consulta en vivo de posicion, altitud y velocidad de la ISS mediante el endpoint `/api/telemetry`.
- Calculo de elementos keplerianos puros sin llamada externa (`/api/orbital`): semieje mayor, apogeo, perigeo, movimiento medio y periodo.
- Calculo de delta-v necesario para reboost a orbita nominal de 420 km.
- Estimacion de huella terrestre (radio de visibilidad en superficie) y deteccion de eclipse (ISS en sombra terrestre).
- Calculo de distancias y angulos de elevacion a seis estaciones: San Francisco, JSC, TsUP, JAXA, ESA y Baikonur.
- Interprete Forth en cliente con palabras dedicadas (`ISS.LAT`, `VIS.VIVA`, `ORBITAL.PERIOD`, `WORM.SEAL`, entre otras).
- Auditoria criptografica append-only con verificacion de integridad de la cadena de hashes.
- Historial de las ultimas 200 posiciones para reconstruccion de la traza orbital.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Seguimiento orbital en tiempo real: el endpoint `/api/telemetry` entrega posicion y elementos orbitales cada 4,5 segundos, adecuado para paneles de monitorizacion de misiones o visualizaciones de la ISS en una web.
- Docencia de mecanica orbital: el estudiante ejecuta `VIS.VIVA .` o `DELTA.V .` en el interprete Forth y obtiene la velocidad real de la ISS o el coste de combustible de un reboost, sin simulaciones ni textos intermedios; es el uso declarado por la capa SEIT.
- Auditoria de telemetria: la cadena WORM permite demostrar que un registro de posicion no se ha alterado, util en contextos de verificacion de datos de mision o peritaje.
- Planificacion de contactos con estaciones terrestres: `/api/groundstations` calcula distancias y elevaciones a SF, JSC, TsUP, JAXA, ESA y Baikonur, lo que sirve para estimar ventanas de comunicacion.
- Integracion en paneles educativos o divulgativos: el globo Canvas y el historial de 200 puntos permiten renderizar la traza orbital en un sitio web sin backend adicional.
- Prototipado de APIs aeroespaciales: al no tener dependencias y arrancar con `node src/server.mjs` en el puerto 4299, sirve como esqueleto para servicios de telemetria con sellado criptografico.
- Visualizacion de reboost y mantenimiento de orbita: el calculo de delta-v a 420 km ayuda a explicar el coste energetico de las maniobras de la ISS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una aplicacion Node.js que consume CPU y memoria del proceso Node.
- Requisito de runtime: Node.js 18 o superior; cero dependencias npm.
- Memoria estimada: no disponible; el sistema mantiene en memoria el historial de 200 posiciones y la cadena WORM de los ultimos 50 sellos en las respuestas.
- Almacenamiento: dos ficheros JSONL append-only que crecen con cada actualizacion (una cada 4,5 segundos), por lo que requiere politica de rotacion o archivo a largo plazo.
- Despliegue: ejecucion directa con `node src/server.mjs` en el puerto 4299; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no hay modelo que servir.
- Latencia y throughput: no disponibles; la frecuencia de actualizacion de telemetria es de 4,5 segundos por diseno.
- Conectividad: requiere acceso a la API externa wheretheiss.at para el endpoint de telemetria en vivo; `/api/orbital` funciona sin llamada externa.

## Comparativa con modelos similares

| Sistema | Tipo | Datos en vivo | Auditoria criptografica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOB VOYAGER (Snapkitty) | Telemetria orbital + interprete Forth | Si (wheretheiss.at, cada 4,5 s) | Si (cadena SHA-256 WORM) | Sovereign Source License (propietaria) | Hugging Face + GitHub |
| Spot the Station (NASA) | Web/app de seguimiento de la ISS | Si | No documentada | Gubernamental, uso publico | Web publica |
| N2YO / Heavens-Above | Servicios de seguimiento satelital | Si | No documentada | Comercial / freemium | Web publica |
| Librerias SGP4 (p. ej. satellite.js) | Calculo orbital en JS | Depende del integrador | No | MIT / open source | npm |

No se dispone de datos de rendimiento comparables entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas y no soporta agentes pese a la etiqueta `agents` del repositorio.
- Dependencia critica de un tercero: la telemetria en vivo depende de la disponibilidad y precision de la API wheretheiss.at; una caida o cambio de formato degrada el servicio.
- Precision orbital limitada: los elementos keplerianos publicados (inclinacion 51,6 grados, excentricidad 0,0001698) son aproximaciones; no se documenta el propagador utilizado (SGP4 u otro), lo que impide evaluar la precision frente a efemerides oficiales.
- Licencia restrictiva: la Sovereign Source License es propietaria y no se especifican en la model card los permisos de uso comercial, modificacion o redistribucion; debe revisarse el texto completo en el enlace LICENSE antes de cualquier uso en produccion.
- Riesgo de manipulacion del lado del cliente: el interprete Forth y el globo se ejecutan en el navegador; la integridad de la cadena WORM solo es verificable si el backend es de confianza y el fichero JSONL no se reescribe fuera del proceso.
- Crecimiento no acotado de datos: los ficheros append-only crecen indefinidamente a razon de una entrada cada 4,5 segundos (unas 19.200 entradas diarias), sin politica de rotacion documentada.
- Idiomas no declarados: la interfaz y la documentacion estan en ingles; no hay soporte multilingue.
- Sin benchmarks ni validacion independiente: no hay resultados publicados que permitan comparar la exactitud de los calculos con herramientas de referencia.
- Proyecto sin traccion: cero descargas y cero likes en el momento de la consulta, por lo que no existe comunidad ni soporte externo documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/bob-voyager
- Codigo fuente en GitHub: https://github.com/SNAPKITTYWEST/bob-voyager
- Texto de la licencia: https://huggingface.co/Snapkitty/bob-voyager/blob/main/LICENSE
- Sitio del colectivo: https://snapkittywest.github.io
- API de telemetria de origen: https://wheretheiss.at
