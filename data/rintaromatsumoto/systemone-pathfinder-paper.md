# RintaroMatsumoto/systemone-pathfinder-paper

## Resumen

`RintaroMatsumoto/systemone-pathfinder-paper` no es un modelo de lenguaje en sentido estricto, sino un repositorio de Hugging Face que aloja la documentación y los artefactos de investigación del proyecto System 1 Pathfinder v0.4.0, una librería Python sin dependencias externas (solo stdlib) publicada bajo licencia MIT. El proyecto implementa un conjunto de algoritmos clásicos (búsqueda en árbol sin índice, SPRT bayesiano, ordenación por decisión, triaje de ficheros y curación pre-RAG) que incorporan probabilidades calibradas devueltas por modelos de decisión de "Sistema 1" en lugar de generar texto con un LLM generativo.

El objetivo declarado es resolver tareas de recuperación, ordenación y clasificación documental con cero tokens de salida y sin construir índices vectoriales, apoyándose en backends de decisión locales (`Strands Decider v2`, `Laya`), en la nube (`Jev`) o en la API `gemini-decision-1` de Google. Incluye una CLI (`sys1-find`, `sys1-sort`, `sys1-triage`, `sys1-curate`), un servidor MCP con herramientas para integración en agentes y dos artículos en LaTeX con sus informes de benchmarks.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB y no declara pipeline, idiomas ni licencia en los metadatos de Hugging Face (la licencia MIT aparece únicamente en el README y en el badge del proyecto). No contiene pesos de modelo: es un paquete de código y papers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; librería Python de algoritmos de decisión (búsqueda en árbol, SPRT bayesiano, Multi-Pivot + HodgeRank, routing en dos capas) que consume modelos de decisión externos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; documentación en inglés y japonés |
| Licencia | MIT (según README y badge); no declarada en metadatos de Hugging Face |
| Formato de pesos | no aplica (repositorio de código y papers; tamaño 0.0 GB) |

## Arquitectura y entrenamiento

El proyecto no entrena ni distribuye un modelo propio. Su arquitectura es la de una capa de orquestación que envuelve "modelos de decisión de Sistema 1" que devuelven probabilidades calibradas con 0 tokens de salida. Sobre esas probabilidades se ejecutan algoritmos clásicos: búsqueda en árbol sin índice vectorial y `git bisect` semántico (`tree_search.py`, `binary_bayes.py`, `sprt.py`), ordenación de documentos por causalidad del cuerpo mediante Multi-Pivot + HodgeRank (`decision_sort.py`), triaje open-set con routing en dos capas y SPRT absoluto (`decision_filing.py`), elicitación interactiva de criterios A-vs-B (`criterion_elicitor.py`) y curación pre-RAG no destructiva (`prerag_curator.py`).

Los backends soportados son `Strands Decider v2` y `Laya` en local, `Jev` en la nube (endpoint `/v1/systemone`) y `gemini-decision-1` de Google (`v1beta/decisions`), más un proveedor `mock` offline para CI. La librería requiere Python 3.10+ y solo la biblioteca estándar. No se documenta en la información disponible ningún proceso de entrenamiento, dataset, RLHF/DPO ni innovación de tipo decodificación especulativa o atención lineal; la innovación declarada es el uso de probabilidades de decisión dentro de algoritmos clásicos en lugar de generación de texto.

## Capacidades

- Búsqueda en árbol sin índice vectorial (`sys1-find tree`) y `git bisect` en lenguaje natural (`sys1-find bisect`), con modos como `transition`.
- Ordenación de documentos sin fecha ni título fiable mediante criterio textual (`sys1-sort`), con asistente interactivo `--wizard` de preguntas A-vs-B.
- Triaje open-set de ficheros con routing en dos capas, vista previa dry-run por defecto y rollback mediante `.sys1_undo_log.json` (`sys1-triage`, `sys1-find undo`).
- Curación pre-RAG no destructiva que filtra basura y ficheros confidenciales, agrupa revisiones sin metadatos y aísla la versión canónica más reciente (`sys1-curate`).
- Servidor MCP por stdio (`sys1-find mcp`) con herramientas `search_tree`, `bisect_history`, `health_check`, `sort_documents`, `triage_files`, `apply_triage_moves`, `undo_triage`, `curate_for_rag` y `suggest_criterion_questions` (el README menciona 9 herramientas en la cabecera y 8 en la sección de integración).
- Agent Skills incluidas en `.agents/skills/`: `ragless-tree-search` y `decision-organizer`.
- Soporte multi-proveedor vía `.env` o `--provider` (`systemone`, `gemini`, `mock`).
- Suite de 35 tests sin dependencias para validación en CI.

## Casos de uso

- Búsqueda en repositorios de código sin índice: `sys1-find tree` localiza ficheros por consulta semántica con 0 ms de construcción de índice; según el README alcanza 97.1% R@1 (100% semántico) sobre 505 ficheros, útil en monorepos donde mantener un índice vectorial es costoso.
- Localización de regresiones en historial Git: `sys1-find bisect --git-log --mode transition` identifica el commit que introdujo un cambio descrito en lenguaje natural; el README reporta 100% de coincidencia exacta en el modo `transition`.
- Ordenación de documentación sin metadatos: `sys1-sort` ordena documentos con títulos desordenados y sin fecha según un criterio textual (por ejemplo, "de básico a avanzado"), con $\tau = 0.612$ frente a 0.241 de `Extract-then-Sort` y 0.445 de pairwise con LLM, y 0 tokens de salida.
- Organización de carpetas de descargas: `sys1-triage` clasifica ficheros en un espacio de trabajo con vista previa dry-run y rollback en un comando; el README reporta 95.0% de precisión ID con 0.0% de misfiling OOD.
- Limpieza previa a la ingesta en una base de datos vectorial: `sys1-curate` genera un manifiesto no destructivo que reduce el envenenamiento por versiones obsoletas del 65% al 5% y el tamaño de la BD en un 71.4%, con una reducción del 74.8% en tiempo neto de embeddings.
- Integración en agentes de código: el servidor MCP `sys1-find mcp` se conecta a Claude Code, Cursor, OpenCode o Antigravity para exponer búsqueda, triaje y curación como herramientas invocables por el agente.
- Elicitación de criterios de ordenación: `sys1-sort --wizard` formula preguntas A-vs-B para inferir el criterio implícito del usuario en 3 o menos preguntas (20/20 = 100% según el README).
- Validación en pipelines de CI: el proveedor `mock` offline permite ejecutar los 35 tests y la CLI sin claves de API ni red.

## Benchmarks y rendimiento

Los datos siguientes provienen del README del proyecto y de sus informes de benchmarks; no se han verificado de forma independiente.

| Tarea | Metrica | Resultado | Referencia comparada |
|---|---|---|---|
| Búsqueda en árbol sin índice | R@1 | 97.1% (100% semántico) en 505 ficheros, 0 ms de índice | no disponible |
| Búsqueda con Beta-SPRT | Reducción de llamadas API negativas | 90.8% | no disponible |
| `git bisect` modo `transition` | Coincidencia exacta | 100% | no disponible |
| Ordenación por contenido | Kendall tau | 0.612 | `Extract-then-Sort` 0.241; pairwise LLM 0.445 |
| Elicitación A-vs-B | Acierto en ≤3 preguntas | 20/20 = 100% | no disponible |
| Triaje open-set | Precisión ID / misfiling OOD | 95.0% / 0.0% | TF-IDF 55%; Embedding 90% (p = 7.63e-6) |
| Curación pre-RAG | Envenenamiento obsoleto | 65% → 5% | no disponible |
| Curación pre-RAG | R@1 de la última versión | 35% → 95% (p = 2.84e-10) | no disponible |
| Curación pre-RAG | Tamaño de BD / tiempo de embeddings | -71.4% / -74.8% | no disponible |

## Requisitos de hardware

- No requiere GPU: la librería es Python 3.10+ con solo la biblioteca estándar y no ejecuta inferencia neuronal local.
- El cómputo pesado se delega en el backend de decisión configurado: `systemone` local (`Strands Decider v2` / `Laya`), `Jev` en la nube o `gemini-decision-1` de Google. Los requisitos de VRAM dependen exclusivamente del backend elegido y no se detallan en la información disponible.
- El proveedor `mock` funciona completamente offline y sin hardware especial, pensado para CI y pruebas.
- Despliegue: instalación con `pip install -e .`, ejecución de CLI (`sys1-find`, `sys1-sort`, `sys1-triage`, `sys1-curate`) o servidor MCP por stdio (`sys1-find mcp`) integrable en clientes MCP compatibles.
- Latencia y throughput: no se publican cifras de latencia absoluta; el README indica 0 tokens de salida por decisión y 0 ms de construcción de índice en la búsqueda en árbol.

## Comparativa con modelos similares

No hay modelos comparables directos en el mismo formato, ya que el repositorio no distribuye pesos. Como alternativas funcionales para las mismas tareas:

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System 1 Pathfinder v0.4.0 | Librería Python + backends de decisión | no aplica | no disponible | MIT (según README) | Repo HF con 0 descargas, 0 likes |
| Índice vectorial + LLM generativo (por ejemplo, RAG clásico) | Pipeline con embeddings y LLM | depende del LLM | depende del LLM | depende del componente | Ampliamente disponible |
| TF-IDF / BM25 | Recuperación léxica clásica | no aplica | no aplica | variable | Estándar en bibliotecas |
| Pairwise LLM (referencia citada en el README) | LLM generativo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni un modelo desplegable: es código, papers y documentación. No debe tratarse como un modelo de lenguaje.
- Los metadatos de Hugging Face no declaran licencia, idiomas ni pipeline; la licencia MIT solo consta en el README y en el badge del proyecto. Conviene verificar el fichero `LICENSE` antes de uso comercial.
- Los benchmarks reportados (97.1% R@1, 0.0% misfiling OOD, $\tau = 0.612$, etc.) proceden del propio autor y no se han validado de forma independiente; además, los informes citados corresponden a conjuntos de prueba propios.
- El rendimiento real depende del proveedor de decisión configurado (`systemone`, `gemini` o `mock`); con `mock` los resultados son reglas offline y no reflejan el comportamiento de los backends reales.
- El README presenta una inconsistencia: la cabecera anuncia un servidor MCP de 9 herramientas y la sección de integración lista 8.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de adopción verificable en el momento de la consulta.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe de los backends de decisión subyacentes; la documentación oficial está en inglés y japonés.
- Para producción con `gemini` o `Jev` es necesario configurar claves de API y conexión de red, lo que introduce dependencia de servicios externos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RintaroMatsumoto/systemone-pathfinder-paper
- Repositorio GitHub del proyecto: https://github.com/RintaroMatsumoto/systemone-pathfinder
- DOI Paper 1 (Zenodo): https://doi.org/10.5281/zenodo.24972909
- DOI Paper 2 (Zenodo): https://doi.org/10.5281/zenodo.25001970
- README en japonés: `README_ja.md` (dentro del repositorio)
- Manual de usuario en japonés: `docs/USER_MANUAL_ja.md`
- Manual de usuario en inglés: `docs/USER_MANUAL_en.md`
- Paper 1 (LaTeX): `paper/main.tex`
- Paper 2 (LaTeX): `paper/paper2_sort_filing_prerag.tex`
- Informe de benchmarks Paper 1: `docs/04_benchmark_report.md`
- Informe de benchmarks Paper 2: `docs/11_phase5_6_benchmark_report.md`
- Artículo de blog (inglés): `articles-en/decision-sort-filing-prerag-en.md`
