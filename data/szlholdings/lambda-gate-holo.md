# SZLHOLDINGS/lambda-gate-holo

## Resumen

SZLHOLDINGS/lambda-gate-holo no es un modelo de lenguaje, sino un Space estatico de Hugging Face que actua como explicador visual holografico de Lambda, una supuesta "puerta de confianza" de gobernanza de caracter advisory. El repositorio se presenta como una pagina HTML autocontenida que lee en tiempo real el estado de Lambda desde un ledger de formulas verificado por maquina alojado en GitHub (szl-formula-ledger) y lo renderiza con etiquetas de honestidad. La tesis del autor es que Lambda es una conjetura no demostrada ("Conjecture 1, never a theorem"), y que su no-demostracion es deliberada.

El propio README incluye un aviso fechado el 2026-12-01 que indica que el Space referenciado ya no existe (la API de HF devuelve 404) y clasifica el estado como "repo-archived / space-down", de modo que las afirmaciones "LIVE" del documento son historicas. No hay pesos, arquitectura de red neuronal, tokenizador ni pipeline de inferencia asociados al repositorio. La licencia declarada es Apache-2.0.

Para un desarrollador o investigador que busque un modelo para evaluar, este repositorio no es relevante como modelo de IA: es un artefacto de documentacion/gobernanza estatica con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es una pagina HTML estatica) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos; el artefacto es index.html) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El repositorio describe un Space estatico de Hugging Face con `sdk: static` y `app_file: index.html`, sin paso de build, sin CDN en tiempo de ejecucion y con fuentes del sistema. La unica logica es la carga en el cliente de datos JSON (`ledger.json` y `formulas/corpus.json`) desde el repositorio GitHub `szl-holdings/szl-formula-ledger` para renderizar el estado de la entrada `TH_L1-lambda-uniqueness`.

El contenido tecnico se limita a etiquetas de honestidad (REPORTED, UNAVAILABLE) y a la clasificacion de Lambda como conjetura con techo de confianza declarado en 0.97. No hay dataset, tokens de entrenamiento, RLHF, DPO ni innovacion de inferencia que reportar.

## Capacidades

- Renderizado de una pagina HTML estatica con explicacion visual de Lambda.
- Lectura en tiempo real y sin clave (keyless) de un ledger JSON externo alojado en GitHub.
- Presentacion de etiquetas de honestidad: REPORTED para datos relayados, UNAVAILABLE cuando el ledger no es accesible.
- Visualizacion de estados de verificacion: CONJECTURE-1, FALSE verificado por maquina, Theorem U condicional y comprobacion de que Lambda es adimensional.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Documentacion de gobernanza interna: el Space puede servir como referencia visual para equipos que quieran mostrar el estado de una metrica o conjetura no demostrada con etiquetas de honestidad explicitas.
- Auditoria de afirmaciones tecnicas: la pagina distingue entre resultados verificados por maquina, conjeturas y teoremas condicionales, lo que puede usarse como plantilla de comunicacion para informes de auditoria.
- Demostracion de diseno "honest-by-design": util como ejemplo de interfaz que declara explicitamente cuando un dato no esta disponible en lugar de ocultarlo.
- Integracion en portales internos de SZL Holdings: al ser HTML autocontenido sin CDN, puede incrustarse en un intranet o servirse desde cualquier hosting estatico.
- Educacion sobre distincion entre conjetura y teorema: el contenido ilustra la diferencia entre una afirmacion no demostrada y un resultado axiom-free, aplicable en formacion de equipos de investigacion.
- Plantilla de Space estatico en Hugging Face: sirve como referencia minima de un Space con `sdk: static` y carga de datos en cliente sin build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni pipeline de inferencia evaluable.

## Requisitos de hardware

- VRAM para inferencia: no aplica, no hay modelo que cargar.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: cualquier servidor estatico o hosting de Hugging Face Spaces; el README indica 0 CDN en tiempo de ejecucion y sin paso de build.
- Latencia y throughput: no disponibles; el rendimiento depende exclusivamente de la carga del JSON del ledger desde GitHub en el cliente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| SZLHOLDINGS/lambda-gate-holo | Space estatico HTML | no aplica | no aplica | Apache-2.0 | repo-archived / space-down segun el propio README |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican modelos comparables en la informacion proporcionada, ya que el artefacto no es un modelo de lenguaje ni de vision.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no tiene pesos ni tokenizador, y no puede usarse para tareas de inferencia.
- El README declara que el Space referenciado devuelve 404 en la API de Hugging Face desde el 2026-12-01; las afirmaciones "LIVE" son historicas.
- La carga de datos depende de un ledger externo en GitHub; si no esta accesible, la pagina muestra UNAVAILABLE y Lambda permanece como Conjecture 1 por doctrina.
- El techo de confianza declarado es 0.97 y nunca 100%, segun el propio autor.
- Sin datos de idiomas soportados ni de sesgos; al no haber modelo, no aplican sesgos de entrenamiento, pero si posibles sesgos editoriales del contenido de gobernanza.
- Licencia Apache-2.0 permite uso comercial del artefacto estatico, pero el contenido hace referencia a marcas y repositorios de SZL Holdings cuya reutilizacion deberia revisarse.
- Cero descargas y cero likes en el momento de la consulta; sin comunidad ni mantenimiento verificable.
- No hay informacion sobre pruebas, CI ni validacion independiente del ledger referenciado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/lambda-gate-holo
- Space referenciado (segun el README, devuelve 404): https://huggingface.co/spaces/SZLHOLDINGS/lambda-gate-holo
- URL estatica referenciada (segun el README): https://szlholdings-lambda-gate-holo.static.hf.space
- Ledger de formulas en GitHub: https://github.com/szl-holdings/szl-formula-ledger
- Repositorio lutar-lean: https://github.com/szl-holdings/lutar-lean
- Sitio del autor: https://a-11-oy.com
