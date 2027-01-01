# tablinum/Moon-Beam-8B-A1B-GGUF

## Resumen

Moon-Beam 1 · 8B-A1B (GGUF) es la distribucion cuantizada en formato GGUF del modelo de lenguaje Moon-Beam 1 8B-A1B, desarrollado por tablinum. Se trata de un transformer con arquitectura de mezcla de expertos (MoE) de 8.000 millones de parametros totales y aproximadamente 1.000 millones de parametros activos por token (de ahi el sufijo "A1B"), disenado para ejecucion local en hardware de consumo. Integra modo de razonamiento (thinking), soporte de tool calling y un mecanismo propietario de recuperacion sobre una biblioteca documental externa denominado "engram".

El aspecto mas diferencial del modelo es ese engram: la model card reporta que, sobre 1.000 preguntas de SimpleQA, el modelo respondio correctamente 601 con la biblioteca abierta frente a 30 con la biblioteca cerrada, es decir, el mismo conjunto de pesos con y sin acceso a recuperacion externa. En EngramBench (503 preguntas) el salto reportado es de 12,1 % a 86,5 %. Ademas, el repositorio incluye una cabeza de borrador MTP para decodificacion especulativa en llama.cpp y soporta una ventana de contexto de 131.072 tokens, cifras poco habituales en un MoE de menos de 1.000 millones de parametros activos.

La relevancia actual del modelo radica en su combinacion de licencia MIT, formato GGUF listo para llama.cpp y un esquema de recuperacion complementario que permite consultar Wikipedia o una biblioteca de 6,6 GB sin cambiar de modelo. El autor ya publica una version posterior, Moon-Beam 1.5 (Preview), que segun la model card reduce el razonamiento un 31 % y corrige los GGUF de 1 bit "Lite-Beam v3".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con cabeza de borrador MTP para decodificacion especulativa |
| Parametros totales | 7.893.392.800 (aproximadamente 8B) |
| Parametros activos | Aproximadamente 1B por token (segun denominacion "A1B") |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Varias cuantizaciones GGUF publicadas, incluidas Q4_K_M y variantes de 1 bit ("Lite-Beam v3" reparadas en la version 1.5); no se detalla el catalogo completo |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); los pesos completos estan en tablinum/Moon-Beam-8B-A1B |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos: de los 7.893 millones de parametros totales solo se activan aproximadamente 1.000 millones por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano nominal. La model card menciona ademas una cabeza MTP (multi-token prediction) publicada como archivo separado (`Moon-Beam-8B-A1B-MTP-Q4_K_M.gguf`) que, combinada con llama.cpp y las opciones `--spec-type draft-mtp --spec-draft-n-max 2`, acelera la generacion en GPU mediante decodificacion especulativa. El modelo activa por defecto el modo de razonamiento, que puede desactivarse por peticion con `chat_template_kwargs: enable_thinking = false`.

El componente "engram" enlaza el modelo con una biblioteca de 6,6 GB que la herramienta terrabeam descarga junto con los pesos; existe una opcion `--library-tool` para que el modelo vuelva a consultar la biblioteca de forma autonoma, `--memory long-term` para recordar hechos entre conversaciones, y packs adicionales `wiki` (Wikipedia en ingles, 33,6 GB) y `full` (76 GB). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los benchmarks graduados publicados en el repositorio (carpeta `stats`) indican que las puntuaciones se midieron sin penalizacion de repeticion y con los parametros de muestreo recomendados (temperatura 1.0, top-p 0.95, top-k 20, min-p 0).

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activable o desactivable por peticion.
- Razonamiento de multiples pasos ("thinking") util en tareas que requieren planificacion intermedia.
- Soporte de tool calling y function calling, orientado a integracion con agentes (la model card menciona compatibilidad con Claude Code, Cursor, Continue, Cline y opencode).
- Recuperacion externa mediante la biblioteca "engram", con opcion de busqueda autonoma por parte del modelo.
- Memoria a largo plazo entre conversaciones activable con `--memory long-term`.
- Contexto largo de 131.072 tokens, que permite manejar documentos extensos y conversaciones de muchas vueltas.
- Vocacion de "swarm" y auto-verificacion (el autor menciona el bucle `RalphLoop` introducido en la version 1.5, no presente como tal en esta revision).
- Modelo unicamente en ingles: no hay soporte multilingue declarado.

## Casos de uso

- Asistente de documentacion tecnica local: con el engram activo y el pack `wiki`, el modelo puede responder preguntas sobre herramientas y procedimientos (el ejemplo de la model card es como cambiar el perfil de terminal por defecto en VS Code) sin salir de la maquina, lo que resulta adecuado para entornos sin acceso a internet.
- Atencion al cliente en ingles con trazabilidad: la ventana de 131.072 tokens permite mantener historial de conversacion y documentos de producto en el mismo contexto; la licencia MIT permite integrarlo en un backend comercial.
- Agente de codigo en IDE: al soportar tool calling y exponerse como API compatible con OpenAI en `http://127.0.0.1:8080/v1`, se puede enchufar a Cursor, Cline o Continue para asistencia contextual sobre repositorios.
- Responde preguntas factuales sobre dominios cubiertos por la biblioteca: el salto reportado en SimpleQA (30 a 601 sobre 1.000) y en EngramBench (12,1 % a 86,5 %) lo hacen apto para tareas tipo QA factual cuando se dispone del pack correspondiente, siempre que el dominio este indexado.
- Ejecucion local en portatiles: la combinacion de MoE de ~1B activos y cuantizacion Q4_K_M (del orden de pocos GB) permite servir el modelo en equipos de consumo, algo que no suele ser viable con modelos densos de 8B a contexto completo.
- Prototipado rapido de pipelines de agentes: la decodificacion especulativa con la cabeza MTP reduce latencia en GPU, lo que facilita iterar sobre prompt engineering y flujos multi-paso en un portatil con GPU.
- Memoria persistente de asistente personal: con `--memory long-term`, el modelo puede recordar preferencias y hechos entre sesiones para un asistente de escritorio en ingles.

## Benchmarks y rendimiento

| Benchmark | Con biblioteca (engram) | Sin biblioteca |
|---|---|---|
| SimpleQA (1.000 preguntas) | 601 correctas | 30 correctas |
| EngramBench (503 preguntas) | 86,5 % | 12,1 % |

La model card cita ademas un resultado parcial de la linea "from 10" que aparece truncado en la informacion disponible y no permite reconstruir la cifra final. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no se detalla por cuantizacion en la model card; el ejecutable terrabeam selecciona el archivo adecuado para la maquina del usuario y descarga ademas la biblioteca de 6,6 GB, por lo que el espacio en disco a considerar es el del GGUF elegido mas esos 6,6 GB (o 33,6 GB con `--pack wiki`, 76 GB con `--pack full`).
- GPU recomendadas: no se especifican modelos concretos. La decodificacion especulativa con la cabeza MTP se activa con `-ngld 99` en llama.cpp y, segun la model card, aporta velocidad "en una GPU".
- GPU de consumo: con cuantizacion Q4_K_M y ~1B parametros activos el modelo es candidato razonable para GPU de consumo, pero la model card no publica una tabla de VRAM por cuantizacion que permita confirmarlo modelo a modelo.
- Despliegue: llama.cpp (servidor `llama-server`, requiere build b12078 o posterior) y la herramienta terrabeam, que expone una API estilo OpenAI en `http://127.0.0.1:8080/v1`. La guia del proyecto documenta integracion con Open WebUI, LM Studio, Ollama, Claude Code, Cursor, Continue, Cline y opencode. No se mencionan vLLM ni TGI.
- Ajustes de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`, con `--jinja -c 131072`. Con el modo thinking desactivado y listas largas, la model card recomienda `--repeat-penalty 1.05` y fijar `max_tokens`.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moon-Beam 1 8B-A1B (este) | ~8B totales, ~1B activos | 131.072 | MIT | GGUF en HF, pesos completos en HF | Recuperacion "engram" integrada |
| Moon-Beam 1.5 8B-A1B (Preview) | ~8B totales, ~1B activos (segun autor) | no disponible | MIT (segun el repositorio del autor) | GGUF en HF | Version posterior: thinking 31 % mas corto, `RalphLoop`, GGUF de 1 bit reparados |
| Alternativas MoE de ~8B totales y ~1B activos | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

La informacion disponible no contiene datos suficientes para comparar este modelo con alternativas de terceros en parametros, benchmarks o rendimiento; la unica comparacion trazable es con la revision 1.5 del propio autor.

## Limitaciones y advertencias

- Soporte exclusivo de ingles: no hay capacidades multilingues declaradas, por lo que no es adecuado para tareas en castellano u otros idiomas.
- Riesgo de alucinacion alto sin recuperacion: sobre SimpleQA, el modelo acierta solo 30 de 1.000 preguntas con la biblioteca cerrada, lo que desaconseja usarlo como fuente de conocimiento factual sin el engram o sin RAG propio.
- Dependencia de la biblioteca engram: las cifras altas de SimpleQA y EngramBench se obtienen con un corpus concreto (6,6 GB por defecto, 33,6 GB con Wikipedia); fuera de ese corpus el rendimiento decae al nivel de los pesos del modelo.
- Repeticiones con thinking desactivado: la model card advierte de que, con el razonamiento desactivado, los resumenes y listas largas pueden repetirse o prolongarse; la penalizacion de repeticion 1.05 "ayuda, pero no arregla todos los casos", por lo que conviene fijar `max_tokens`.
- Los resultados reportados estan medidos sin penalizacion de repeticion y con ajustes de muestreo concretos; reproducirlos con otros parametros puede dar cifras distintas.
- Version superada: el autor recomienda explicitamente la version 1.5 (Preview) por mejoras en el modo de razonamiento y reparacion de las cuantizaciones de 1 bit, lo que sugiere que los GGUF de 1 bit de esta revision pueden presentar problemas.
- Licencia MIT: no impone restricciones de uso comercial, pero el modelo se distribuye sin garantias y las cifras de evaluacion provienen del propio autor, sin replicacion independiente conocida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Version 1.5 (Preview) GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Formatos disponibles de 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Biblioteca (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluacion de engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Herramienta terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guia de integracion (harnesses): https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Instalador (macOS/Linux): https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Instalador (Windows): https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.ps1
- Notas para agentes: ./AGENTS.md (en el repositorio del modelo)
- Release 0.7.5 de terrabeam: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
