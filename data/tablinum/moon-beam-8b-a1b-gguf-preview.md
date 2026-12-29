# tablinum/Moon-Beam-8B-A1B-GGUF-Preview

## Resumen

Moon-Beam 1 · 8B-A1B es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por tablinum, con aproximadamente 8.000 millones de parametros totales y en torno a 1.000 millones activos por token, lo que le permite una inferencia mucho mas economica que un modelo denso de tamano equivalente. Se distribuye como cuantizacion GGUF del modelo base `tablinum/Moon-Beam-8B-A1B` y esta pensado para ejecutarse en `llama.cpp` y en el runtime propio `terrabeam`.

Su rasgo diferencial es la integracion de una "biblioteca" externa consultable (denominada Engram), que el modelo puede interrogar mediante una herramienta de busqueda. Con la biblioteca abierta, el modelo respondio 601 de 1.000 preguntas de SimpleQA, frente a 30 con la biblioteca cerrada, lo que ilustra el salto de rendimiento en tareas factuales. Ademas soporta modo de pensamiento activado por defecto y llamadas a herramientas (tool calling).

Resulta relevante para desarrolladores porque demuestra un patron hibrido entre parametros y recuperacion externa sobre un modelo pequeno y de licencia MIT, desplegable en hardware de consumo, con una ventana de contexto de 131.000 tokens y una cabeza de borrador MTP para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, con cabeza de borrador MTP para decodificacion especulativa |
| Parametros totales | 7.893.392.800 (aprox. 8B) |
| Parametros activos | aprox. 1B (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M entre otros; el repositorio ocupa 59,0 GB con todos los ficheros) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (el modelo base completo esta en `tablinum/Moon-Beam-8B-A1B`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con unos 8.000 millones de parametros totales y en torno a 1.000 millones activos, un diseno que reduce el coste computacional por token manteniendo la capacidad del modelo completo. Soporta una ventana de contexto nativa de 131.072 tokens y cuenta con una cabeza de borrador MTP (Multi-Token Prediction) que permite decodificacion especulativa en `llama.cpp` mediante `--spec-type draft-mtp`.

El detalle de los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no esta disponible en la informacion proporcionada. La innovacion tecnica declarada es la integracion de "Engram", una biblioteca consultable que el modelo interroga como herramienta; los resultados publicados reportan un aumento de 12,1% a 86,5% en EngramBench (503 preguntas) y de 10,5% a 28,0% en AA-Omniscience (200 preguntas dificiles) al abrir la biblioteca. La model card tambien menciona una "memoria a largo plazo" opcional (`--memory long-term`) para recordar hechos entre conversaciones, aunque no se especifica su implementacion.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 131K tokens.
- Modo de pensamiento (thinking) activado por defecto; se puede desactivar por peticion con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling / function calling, en particular la herramienta de busqueda sobre la biblioteca Engram activable con `--library-tool`.
- Razonamiento multi-paso orientado a agentes.
- Recuperacion aumentada sobre paquetes de biblioteca: por defecto un paquete de 6,6 GB, y paquetes opcionales `--pack wiki` (Wikipedia en ingles, 33,6 GB) y `--pack full` (76 GB).
- Memoria a largo plazo opcional entre conversaciones (`--memory long-term`).
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion en GPU.

## Casos de uso

- Asistentes de preguntas y respuestas tecnicas: el modelo puede consultar la biblioteca Engram para responder sobre documentacion de herramientas (por ejemplo, configuracion de VS Code) en lugar de depender solo de sus pesos, lo que reduce alucinaciones factuales.
- Atencion al cliente con conocimiento interno: usando `--pack wiki` o un paquete propio, se puede servir un asistente sobre base de conocimiento con contexto de 131K tokens y consumo de solo ~1B parametros activos por token.
- Integracion en pipelines de agentes y automatizacion: el soporte de tool calling y razonamiento multi-paso permite encadenar busquedas y acciones dentro de flujos automatizados, con API estilo OpenAI en local.
- Generacion de codigo asistida en el IDE: la model card documenta integracion con Cursor, Continue, Cline, opencode y Claude Code a traves de `terrabeam`.
- Busqueda aumentada sobre corpus propios: la arquitectura de biblioteca consultable se puede emplear para indexar documentacion interna y reducir la tasa de error en consultas factuales.
- Prototipado en estaciones de trabajo sin GPU de datacenter: con cuantizacion Q4_K_M y ~1B parametros activos, es viable en portatiles y equipos de consumo mediante `llama.cpp`.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Test | Sin biblioteca | Con biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 correctas | 601 correctas |
| EngramBench (503 preguntas) | 12,1% | 86,5% |
| AA-Omniscience (200 preguntas) | 10,5% | 28,0% |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero de referencia es `Moon-Beam-8B-A1B-Q4_K_M.gguf` y el repositorio completo ocupa 59,0 GB con todas las cuantizaciones.
- GPU recomendadas: no disponible. La model card indica que en GPU la cabeza de borrador MTP acelera la inferencia (`-ngld 99 --spec-type draft-mtp --spec-draft-n-max 2`).
- Encaje en GPU de consumo: no confirmado por el autor; por tamano del checkpoint Q4_K_M, el modelo es razonablemente desplegable en GPU de gama alta de consumo, pero no hay cifras publicadas.
- Opciones de despliegue: `terrabeam` (runtime propio, API OpenAI-compatible en `http://127.0.0.1:8080/v1`), `llama.cpp` b12078 o posterior, y guias de integracion para Open WebUI, LM Studio, Ollama, Claude Code, Cursor, Continue, Cline y opencode.
- Latencia y throughput: no disponibles. Se recomienda `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0` y, si aparecen repeticiones en listas largas con el modo pensamiento desactivado, `--repeat-penalty 1.05`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay benchmarks ni especificaciones de alternativas para contrastar).

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay soporte multilingue declarado.
- Riesgo de alucinacion factual cuando la biblioteca esta cerrada: en SimpleQA cae a 30/1.000 aciertos sin acceso a la biblioteca.
- Con el modo pensamiento desactivado, los resumenes y listas largas pueden repetirse o extenderse; el autor recomienda `--repeat-penalty 1.05` y fijar `max_tokens`, aunque no elimina todos los casos.
- Requiere `llama.cpp` b12078 o posterior; versiones anteriores no son compatibles.
- La biblioteca por defecto (6,6 GB) no incluye Wikipedia; los paquetes `--pack wiki` (33,6 GB) y `--pack full` (76 GB) implican descargas y almacenamiento considerables.
- Licencia MIT, sin restricciones conocidas para uso comercial.
- Los resultados de SimpleQA, EngramBench y AA-Omniscience se midieron sin penalizacion de repeticion; la reproduccion exacta depende de la configuracion de muestreo indicada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF-Preview
- Repositorio GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados evaluados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Runtime terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guia de integraciones: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Script de evaluacion Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
