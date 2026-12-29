# tablinum/Moon-Beam-8B-A1B-GGUF

## Resumen

Moon-Beam 1 · 8B-A1B es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por tablinum, con aproximadamente 7.900 millones de parametros totales y unos 1.000 millones activos. Esta ficha corresponde a la version cuantizada en GGUF del modelo base `tablinum/Moon-Beam-8B-A1B`, publicada para su ejecucion en llama.cpp y en el runtime propio del autor, terrabeam.

Su propuesta diferencial es el mecanismo "engram": una biblioteca de conocimiento local que el modelo puede consultar mediante una herramienta de busqueda integrada. Segun los datos del autor, con la biblioteca cerrada el modelo respondio 30 de 1.000 preguntas de SimpleQA; con la biblioteca abierta respondio 601. En EngramBench (503 preguntas sobre tablas de la propia biblioteca) pasa de 12,1 % a 86,5 %, y en AA-Omniscience (200 preguntas dificiles) de 10,5 % a 28,0 %.

El modelo soporta una ventana de contexto de 131.072 tokens, modo de razonamiento ("thinking", activado por defecto), tool calling, y publica una cabeza de decodificacion especulativa (MTP) para acelerar la inferencia en GPU. Todo ello bajo licencia MIT, lo que lo hace atractivo para experimentacion y despliegue comercial sin restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 7.893.392.800 (~7,9 B) |
| Parametros activos | ~1 B (A1B en la denominacion del modelo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF, multiples niveles (entre ellos Q4_K_M, usado en los ejemplos del autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo cuantizado); pesos completos en el repositorio base `tablinum/Moon-Beam-8B-A1B` |

## Arquitectura y entrenamiento

Moon-Beam 1 emplea una arquitectura MoE con ~7,9 B de parametros totales y ~1 B activos por token, disenada para reducir el coste de inferencia manteniendo una ventana de contexto de 131.072 tokens. El modelo base es `tablinum/Moon-Beam-8B-A1B`; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los datos de entrenamiento y el proceso de ajuste no estan disponibles en la informacion proporcionada.

La innovacion principal es la integracion con "engram", una biblioteca local consultable (6,6 GB por defecto, opcionalmente ampliable con un pack de Wikipedia en ingles de 33,6 GB o un pack completo de 76 GB). El modelo llama a una herramienta de busqueda sobre esa biblioteca, con opciones de busqueda iterativa (`--library-tool`) y memoria a largo plazo (`--memory long-term`). Ademas, se publica una cabeza MTP (multi-token prediction) para decodificacion especulativa en GPU con `llama-server`, y soporte de modo thinking activable o desactivable mediante `chat_template_kwargs`.

## Capacidades

- Generacion de texto conversacional en ingles con ventana de 131.072 tokens.
- Modo thinking activado por defecto, desactivable por peticion (`"enable_thinking": false`).
- Tool calling y function calling, con integracion nativa de la herramienta de busqueda de la biblioteca engram.
- Razonamiento multi-paso y uso de agentes: soporte de busqueda iterativa (`--library-tool`) y memoria entre conversaciones (`--memory long-term`).
- Recuperacion y respuesta sobre conocimiento almacenado en la biblioteca local (documentacion tecnica, tablas propias, Wikipedia opcional).
- Compatibilidad con endpoints estilo OpenAI y harnesses como Open WebUI, LM Studio, Ollama, Claude Code, Cursor, Continue, Cline y opencode.
- Decodificacion especulativa mediante cabeza MTP en llama.cpp.
- Unicamente ingles; no se documenta soporte multilingue.

## Casos de uso

- Asistente de documentacion interna: cargando la biblioteca engram con la documentacion de la empresa, el modelo busca en las tablas y responde preguntas tecnicas concretas, reduciendo alucinaciones frente a un modelo de 8 B sin recuperacion.
- Agente de soporte para desarrolladores: con `--library-tool`, el modelo puede encadenar varias busquedas sobre guias tecnicas (por ejemplo, configuracion de editores o herramientas) antes de responder, lo que encaja en flujos de ayuda multi-paso.
- Automatizacion de consultas exploratorias con SimpleQA: util para evaluar y validar la calidad de una base de conocimiento propia comparando respuestas con la biblioteca abierta y cerrada.
- Integracion en IDE y asistentes de codigo: al exponer una API compatible con OpenAI y soportar tool calling, puede conectarse a Cursor, Continue, Cline u opencode para asistencia en edicion y busqueda de referencias.
- Chatbot local con memoria: con `--memory long-term` puede recordar hechos entre sesiones, adecuado para asistentes personales o de equipo desplegados en local sin enviar datos a terceros.
- Despliegue en hardware de consumo: al ser MoE con ~1 B activo y cuantizacion GGUF Q4_K_M, cabe en GPU de gama entusiasta y permite experimentacion local con contexto largo.
- Analisis sobre Wikipedia en ingles: activando `--pack wiki` (33,6 GB), sirve como buscador conversacional sobre contenidos enciclopedicos para investigacion o educacion.
- Pipelines de razonamiento con modo thinking desactivable: en tareas donde la latencia importa, se desactiva el modo thinking por peticion y se controla la generacion con `max_tokens` y `repeat_penalty`.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del autor sobre el efecto de la biblioteca engram:

| Benchmark | Biblioteca cerrada | Biblioteca abierta |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 correctas | 601 correctas |
| EngramBench (503 preguntas) | 12,1 % | 86,5 % |
| AA-Omniscience (200 preguntas) | 10,5 % | 28,0 % |

El autor indica que tambien existen resultados graduados en el directorio `stats` del repositorio, pero no se detallan en la informacion proporcionada. Las puntuaciones se midieron sin penalizacion de repeticion. No hay datos disponibles de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparativas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: con ~1 B de parametros activos y un fichero Q4_K_M, la inferencia en GPU es viable en tarjetas de 8-12 GB; el contexto de 131.072 tokens aumenta notablemente el consumo de KV cache, por lo que conviene ajustar `-c` segun la VRAM disponible.
- GPU recomendadas: RTX 4090 (24 GB) para contexto largo y velocidad; GPU de 8-12 GB para uso con contexto moderado. A100 o H100 no son necesarias para el tamano del modelo, aunque permitirian mayor longitud de contexto y concurrencia.
- Cabe en GPU de consumo: si, con cuantizacion GGUF Q4_K_M, en tarjetas de 8 GB o superiores en funcion del contexto.
- Opciones de despliegue: `terrabeam` (runtime propio del autor, con API estilo OpenAI en `http://127.0.0.1:8080/v1`), `llama-server` de llama.cpp (requiere build b12078 o posterior), y compatibilidad documentada con Ollama, LM Studio, Open WebUI, Claude Code, Cursor, Continue, Cline y opencode.
- Latencia y throughput: no disponible. El autor indica que la cabeza MTP acelera la inferencia en GPU con `--spec-type draft-mtp --spec-draft-n-max 2`, pero no se publican cifras de tokens por segundo.
- Almacenamiento: el repo GGUF ocupa 59,0 GB; la biblioteca por defecto anade 6,6 GB, el pack wiki 33,6 GB y el pack completo 76 GB.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de terceros en la informacion disponible. Como referencia de categoria, los modelos MoE con ~1 B activo y cuantizacion GGUF son comparables en coste de inferencia, pero no hay cifras verificadas para establecer una comparativa de rendimiento.

| Aspecto | Moon-Beam-8B-A1B | Alternativas MoE ~1B activo | Alternativas densas ~8B |
|---|---|---|---|
| Parametros totales | ~7,9 B | no disponible | no disponible |
| Parametros activos | ~1 B | no disponible | ~8 B |
| Contexto | 131.072 | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Rendimiento | Solo benchmarks propios de engram | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no hay datos de rendimiento multilingue.
- La mejora en conocimiento depende enteramente de la biblioteca engram: con la biblioteca cerrada el rendimiento en SimpleQA (30/1.000) es muy bajo, por lo que su uso en produccion exige mantener y actualizar la biblioteca.
- Riesgo de alucinacion: no hay datos de seguridad publicados; el autor advierte que, con el modo thinking desactivado, las listas largas pueden repetirse o extenderse sin control, recomendando `repeat_penalty` 1.05 y `max_tokens`.
- Limitaciones de contexto: aunque la ventana es de 131.072 tokens, no se documenta el impacto de contextos muy largos en calidad ni en consumo de memoria.
- La arquitectura interna, datos de entrenamiento y proceso de ajuste no estan documentados en la model card.
- El uso de la biblioteca y de las funciones avanzadas depende del runtime terrabeam (version 0.7.5 en la fecha de actualizacion); fuera de el, llama.cpp no dispone de la biblioteca.
- El repo GGUF incluye las ilustraciones de la model card y pesa 59,0 GB, lo que puede suponer un coste de descarga notable.
- La licencia MIT permite uso comercial, pero no debe confundirse con la de la biblioteca o el pack de Wikipedia, cuyos terminos no se detallan en la informacion disponible.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Arbol de GGUF descargables: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Biblioteca y dataset: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guia de harnesses: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Ultima release de terrabeam: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
