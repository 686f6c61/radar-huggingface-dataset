# RintaroMatsumoto/systemone-pathfinder-paper

## Resumen

System 1 Pathfinder (`v0.3.1`) es una libreria Python de dependencia cero, una CLI (`sys1-find`, `sys1-sort`, `sys1-triage`, `sys1-curate`), un conjunto de Agent Skills y un servidor MCP de 8 herramientas, publicada por RintaroMatsumoto bajo licencia MIT. No es un modelo de lenguaje generativo: es una capa de orquestacion que sustituye la generacion de texto de un LLM lento (que el autor denomina "System 2") por las probabilidades calibradas de modelos de decision "System 1" (Strands Decider v2, Jev, Laya y el servicio `gemini-decision-1` de Google), con cero tokens de salida. El repositorio de Hugging Face aloja el material del paper y el codigo asociado, no pesos de un modelo neuronal.

El problema que aborda es el coste y la latencia de usar LLMs generativos para tareas de recuperacion, ordenacion, clasificacion y curacion documental. La propuesta es incrustar esas probabilidades de decision dentro de algoritmos clasicos: busqueda en arbol sin indices vectoriales, biseccion sobre historial git, ordenacion por causalidad de contenido (Multi-Pivot + HodgeRank), triaje de ficheros en conjunto abierto y curacion previa a la ingesta en bases de datos vectoriales (pre-RAG).

La relevancia actual reside en que ofrece alternativas medibles a la recuperacion aumentada clasica: elimina la construccion de indices (0 ms), reduce llamadas de API negativas mediante SPRT bayesiano y recorta el envenenamiento de RAG con revisiones obsoletas. No se dispone de informacion sobre parametros, contexto ni arquitectura de red, porque el artefacto no es un modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: libreria Python (stdlib) que orquesta modelos de decision System 1 externos (Strands Decider v2, Jev, Laya, `gemini-decision-1`) |
| Parametros totales | no disponible (no es un modelo de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del proveedor de decision subyacente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta en ingles y japones; el soporte linguistico depende del backend) |
| Licencia | MIT |
| Formato de pesos | no aplica; distribucion como paquete Python (`pip install -e .`), CLI y servidor MCP stdio |

## Arquitectura y entrenamiento

El proyecto no entrena ningun modelo. Es una capa de software que consume las probabilidades calibradas de decisores System 1 y las inserta en algoritmos deterministas implementados en la libreria `src/systemone_pathfinder/`: `tree_search.py`, `binary_bayes.py`, `sprt.py`, `akinator.py`, `decision_sort.py`, `decision_filing.py`, `criterion_elicitor.py`, `prerag_curator.py`, `ux_ops.py`, `cli.py` y `mcp_server.py`. La unica dependencia es la biblioteca estandar de Python 3.10 o superior.

Las innovaciones tecnicas declaradas son: busqueda en arbol sin indices vectoriales con SPRT bayesiano (Beta-SPRT) para cortar llamadas negativas; biseccion sobre historial git en modo `transition`; ordenacion por causalidad de contenido combinando Multi-Pivot con HodgeRank; triaje en conjunto abierto con enrutado en dos capas y criterio absoluto `noul`/SPRT; y curacion pre-RAG no destructiva que agrupa revisiones sin metadatos y aisla la version canonica mas reciente. El proyecto incluye dos papers en LaTeX y una suite de 35 tests sin dependencias. No se detalla la composicion de datos de entrenamiento porque no hay entrenamiento implicado.

## Capacidades

- Busqueda en arbol sin indices vectoriales (`sys1-find tree`, herramienta MCP `search_tree`).
- Biseccion en lenguaje natural sobre historial git (`sys1-find bisect`, `bisect_history`), con modo `transition`.
- Ordenacion de documentos por causalidad de contenido (`sys1-sort`), con asistente interactivo A-vs-B (`--wizard`) y `suggest_criterion_questions`.
- Triaje de ficheros en conjunto abierto (`sys1-triage`, `triage_files`) con previsualizacion dry-run por defecto y deshacer en un comando (`undo_triage`, `.sys1_undo_log.json`).
- Curacion previa a la ingesta en bases vectoriales (`sys1-curate`, `curate_for_rag`) con manifiesto no destructivo.
- Comprobacion de conectividad y salud del backend (`health_check`).
- Integracion como servidor MCP stdio con 8 herramientas para Claude Code, Cursor, OpenCode y Antigravity.
- Multi-proveedor: `systemone` (local Strands Decider v2 / Laya, cloud Jev), `gemini` (`gemini-decision-1`) y `mock` offline para CI.
- Agent Skills incluidas: `ragless-tree-search` y `decision-organizer`.

## Casos de uso

- Busqueda en repositorios documentales sin infraestructura vectorial: `sys1-find tree` recorre un arbol de ficheros con 0 ms de construccion de indice y devuelve el resultado mas probable; adecuado para equipos que no quieren mantener una base vectorial.
- Localizacion del commit que introdujo un cambio: `sys1-find bisect --git-log --mode transition` reduce el numero de consultas al decisor mediante Beta-SPRT, lo que abarata la investigacion de regresiones en repos grandes.
- Ordenacion de documentacion sin fechas ni titulos fiables: `sys1-sort` ordena por causalidad del cuerpo del texto con HodgeRank, util para reconstruir manuales o expedientes desordenados.
- Clasificacion de bandejas de entrada de ficheros: `sys1-triage` enruta descargas a carpetas destino con previsualizacion dry-run y rollback, apropiado para automatizar la organizacion sin riesgo de movimientos erroneos.
- Limpieza previa a la ingesta en RAG: `sys1-curate` genera un manifiesto que filtra basura y confidenciales, agrupa revisiones y aisla la version canonica, reduciendo el envenenamiento por documentos obsoletos y el tamano de la base vectorial.
- Asistente de criterios implicitos: `sys1-sort --wizard` formula preguntas A-vs-B para elicitar el criterio de ordenacion cuando el usuario no lo verbaliza, util en herramientas de organizacion personal.
- Integracion en agentes de codigo: el servidor MCP expone las 8 herramientas a asistentes como Claude Code o Cursor para que resuelvan busquedas y triajes sin generar texto adicional.

## Benchmarks y rendimiento

Los datos proceden de los benchmarks revalidados que declara el autor en la model card.

| Tarea | Metrica | Resultado | Comparativa declarada |
|---|---|---|---|
| Busqueda en arbol (505 ficheros) | R@1 | 97,1% (100% semantico) | 0 ms de construccion de indice |
| Busqueda en arbol | Reduccion de llamadas API negativas | 90,8% | Beta-SPRT |
| Biseccion git (`transition`) | Coincidencia exacta | 100% | no disponible |
| Ordenacion por contenido | Kendall tau | 0,612 | Extract-then-Sort 0,241; LLM pairwise 0,445 |
| Asistente de criterios A-vs-B | Acierto en <= 3 preguntas | 20/20 (100%) | no disponible |
| Triaje en conjunto abierto | Precision ID / misfiling OOD | 95,0% / 0,0% | TF-IDF 55%; Embedding 90%; p = 7,63e-6 |
| Curacion pre-RAG | Envenenamiento por obsoletos | 65% -> 5% | p = 2,84e-10 |
| Curacion pre-RAG | R@1 de la ultima version | 35% -> 95% | no disponible |
| Curacion pre-RAG | Reduccion de tamano de BD | 71,4% | no disponible |
| Curacion pre-RAG | Reduccion neta de tiempo de embedding | 74,8% | no disponible |

## Requisitos de hardware

- No requiere GPU: la libreria usa solo la biblioteca estandar de Python 3.10+ y las llamadas al decisor se delegan al backend elegido.
- VRAM: no aplica en local; el consumo depende del proveedor (Strands Decider v2 / Laya en local, Jev o `gemini-decision-1` en cloud).
- CPU y RAM: minimas, proporcionales al tamano de los ficheros procesados y al historial git analizado.
- Despliegue: instalacion como paquete (`pip install -e .`), CLI (`sys1-find`, `sys1-sort`, `sys1-triage`, `sys1-curate`) o servidor MCP stdio (`sys1-find mcp`).
- Modo offline: `--provider mock` permite ejecutar toda la suite de 35 tests y los flujos en CI sin credenciales.
- Latencia y throughput: no disponibles mas alla de las metricas de reduccion de llamadas y tiempo de embedding indicadas en la seccion anterior.

## Comparativa con modelos similares

| Herramienta | Enfoque | Indice | Coste por consulta | Licencia |
|---|---|---|---|---|
| System 1 Pathfinder v0.3.1 | Decisiones System 1 + algoritmos clasicos | Sin indice (0 ms) | 0 tokens de salida; llamadas al decisor con SPRT | MIT |
| Extract-then-Sort (linea base del paper) | Extraccion y ordenacion con LLM | No aplica | Generacion de texto | no disponible |
| Ordenacion pairwise con LLM | Comparaciones por pares generadas | No aplica | Una generacion por par | no disponible |
| TF-IDF / embeddings para triaje | Similitud vectorial | Requiere indice | Embedding por documento | no disponible |

No se dispone de comparativas con otros frameworks de recuperacion o triaje mas alla de las lineas base citadas en los papers del autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas abiertas; solo produce decisiones y ordenaciones.
- La calidad depende del decisor subyacente (`Strands Decider v2`, `Jev`, `Laya`, `gemini-decision-1`); no se documentan sus sesgos ni su calibracion.
- El repositorio de Hugging Face no incluye pesos ni pipeline; el autor lo publica como material de paper. La licencia del artefacto en Hugging Face figura como no disponible, aunque el repositorio de GitHub declara MIT.
- Los benchmarks son autodeclarados por el autor y no se han replicado de forma independiente en la informacion disponible.
- La documentacion y los papers estan en ingles y japones; el soporte de otros idiomas depende del backend de decision.
- El triaje mueve ficheros: aunque el dry-run es el modo por defecto y existe rollback via `.sys1_undo_log.json`, conviene revisar la previsualizacion antes de usar `--apply`.
- La curacion pre-RAG es no destructiva (genera manifiesto), pero la calidad del filtrado de confidenciales no se detalla.
- El proyecto esta en version `v0.3.1`; la API, la CLI y las herramientas MCP pueden cambiar entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/RintaroMatsumoto/systemone-pathfinder-paper
- Repositorio GitHub: https://github.com/RintaroMatsumoto/systemone-pathfinder
- CI: https://github.com/RintaroMatsumoto/systemone-pathfinder/actions/workflows/ci.yml
- DOI Paper 1: https://doi.org/10.5281/zenodo.24972909
- DOI Paper 2: https://doi.org/10.5281/zenodo.25001971
- Manual de usuario (EN): docs/USER_MANUAL_en.md
- Manual de usuario (JA): docs/USER_MANUAL_ja.md
- Paper 1 (LaTeX): paper/main.tex
- Paper 2 (LaTeX): paper/paper2_sort_filing_prerag.tex
- Informe de benchmark: docs/04_benchmark_report.md
- Informe revalidado: docs/11_phase5_6_benchmark_report.md
- Articulo de blog (EN): articles-en/decision-sort-filing-prerag-en.md
