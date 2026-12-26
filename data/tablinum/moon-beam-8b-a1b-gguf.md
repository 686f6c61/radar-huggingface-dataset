# tablinum/Moon-Beam-8B-A1B-GGUF

## Resumen

Moon-Beam 8B-A1B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por tablinum, disenado para combinar un tamano compacto (aproximadamente 8.000 millones de parametros totales) con una activacion de apenas 1.000 millones de parametros por token, lo que lo hace especialmente adecuado para entornos con recursos limitados. Su propuesta diferencial es el mecanismo "engram", una biblioteca externa consultable que permite al modelo buscar informacion en tablas y corpus estructurados para responder preguntas factuales, reduciendo la dependencia de la memoria parametrica.

La distribucion GGUF de esta ficha esta optimizada para llama.cpp y el runner propio terrabeam, con soporte de thinking mode y tool calling. El modelo esta entrenado principalmente en ingles y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en herramientas locales.

Su relevancia actual radica en el enfoque hibrido: un modelo pequeno con una biblioteca externa de 6,6 GB que eleva el rendimiento en SimpleQA de un 3,0% a un 60,1%, y en EngramBench de un 12,1% a un 86,5%, demostrando que la ampliacion por recuperacion puede compensar la limitada capacidad parametrica de un modelo de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con mecanismo engram de biblioteca externa |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | ~1B (denominacion A1B) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M; el repo contiene multiples cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base tablinum/Moon-Beam-8B-A1B) |

## Arquitectura y entrenamiento

Moon-Beam 8B-A1B emplea una arquitectura Mixture of Experts de aproximadamente 7,9 mil millones de parametros totales con alrededor de 1 mil millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La innovacion principal es el mecanismo "engram": un modulo de recuperacion que consulta una biblioteca externa estructurada (tablas de datos y, opcionalmente, Wikipedia) y alimenta al modelo con informacion relevante durante la generacion. Esta biblioteca se descarga por separado (6,6 GB por defecto, 33,6 GB con el pack de Wikipedia o 76 GB con el pack completo).

La distribucion GGUF incorpora una cabeza de borrador (draft head, MTP) para decodificacion especulativa con llama.cpp, que acelera la generacion en GPU. El modelo soporta thinking mode activado por defecto, desactivable mediante el parametro de plantilla de chat "enable_thinking": false, y tool calling. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que esa informacion no figura en la model card.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con thinking mode activado por defecto (desactivable por peticion).
- Tool calling y function calling.
- Consulta a biblioteca externa (engram) para preguntas factuales sobre tablas y Wikipedia.
- Modo de memoria a largo plazo para recordar hechos entre conversaciones (opcion `--memory long-term`).
- Uso como agente con busqueda autonoma en la biblioteca (`--library-tool`).
- Soporte de API compatible con OpenAI a traves de terrabeam.
- Compatibilidad con llama.cpp (build b12078 o superior) y tooling asociado (Open WebUI, LM Studio, Ollama, Claude Code, Cursor, Continue, Cline, opencode).

## Casos de uso

- Asistencia tecnica documental: el modelo consulta la biblioteca engram para responder procedimientos concretos (por ejemplo, cambiar el perfil de terminal por defecto en VS Code) sin depender de su memoria parametrica.
- Preguntas factuales con verificacion: en escenarios de QA donde se requiere precisar datos, la busqueda en la biblioteca eleva sustancialmente la tasa de acierto en SimpleQA y EngramBench.
- Agentes locales con memoria persistente: mediante `--memory long-term` puede recordar hechos entre sesiones, util para asistentes personales en escritorio.
- Integracion en entornos de desarrollo: como backend local compatible con OpenAI API, se conecta a Cursor, Continue, Cline o Claude Code para asistencia de codigo y tool calling.
- Despliegue en estaciones de trabajo sin GPU de gama alta: el diseno MoE con ~1B parametros activos y cuantizacion Q4_K_M (archivo de ~6,6 GB de biblioteca asociado) permite ejecucion en equipos de consumo.
- Busqueda aumentada sobre Wikipedia: con `--pack wiki` (33,6 GB) el modelo puede responder preguntas abiertas con recuperacion de conocimiento enciclopedico.
- Razonamiento multietapa con thinking mode: tareas que se benefician de un modo de razonamiento explicito antes de responder, desactivable para respuestas rapidas.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo modelo y mismas preguntas con la biblioteca cerrada frente a abierta):

| Test (preguntas) | Thinking on, cerrado → abierto | Thinking off, cerrado → abierto | Lo que busca la biblioteca |
|---|---:|---:|---|
| EngramBench (503) | 12,1% → 86,5% | 8,5% → 87,9% | Tabla propia de cada pregunta |
| SimpleQA (1.000) | 3,0% → 60,1% | 3,0% → 58,1% | Wikipedia en ingles |
| AA-Omniscience (200) | 10,5% → 28,0% | 7,5% → 27,0% | Tablas por campo (algunas no descargables) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dependiente de la cuantizacion. Con Q4_K_M, el modelo pesa aproximadamente 6,6 GB, por lo que cabe en GPUs de consumo con 8 GB o mas; cuantizaciones superiores requieren mas memoria.
- GPU recomendadas: no se especifican en la model card; por el tamano y la cuantizacion Q4_K_M, cabe en RTX 4090 y GPUs equivalentes, y la decodificacion especulativa con draft head esta pensada para ejecucion en GPU.
- GPU de consumo: si, en GPUs con al menos 8 GB de VRAM para Q4_K_M.
- Opciones de despliegue: terrabeam (runner oficial, API compatible OpenAI en http://127.0.0.1:8080/v1), llama.cpp (llama-server, build b12078 o superior), y compatibilidad declarada con Open WebUI, LM Studio, Ollama, Claude Code, Cursor, Continue, Cline y opencode.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card recomienda la decodificacion especulativa con draft head (`-md`) para acelerar en GPU con `--spec-type draft-mtp --spec-draft-n-max 2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 8B-A1B (este) | ~7,9B totales, ~1B activos (MoE) | 131K | SimpleQA 60,1% con biblioteca; EngramBench 86,5% | MIT | GGUF en Hugging Face, base en safetensors |
| Alternativas de ~8B densos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: relevante cuando la biblioteca esta cerrada; con la biblioteca abierta el rendimiento en SimpleQA sigue siendo del 60,1%, por lo que una parte notable de las respuestas puede ser incorrecta.
- Limitaciones de contexto o idioma: el modelo esta entrenado unicamente en ingles; el contexto maximo es de 131.072 tokens.
- Restricciones de licencia: MIT, sin restricciones comerciales conocidas, aunque se recomienda verificar los terminos de los packs adicionales de la biblioteca (Wikipedia y pack completo).
- La biblioteca engram es un componente externo descargable (6,6 GB por defecto, 33,6 GB con Wikipedia, 76 GB con el pack completo) y debe desplegarse junto al modelo para obtener los resultados publicados; sin ella, el rendimiento se degrada drasticamente.
- El thinking mode esta activado por defecto, lo que incrementa la latencia y el consumo de tokens; conviene desactivarlo en peticiones sensibles a coste.
- Para llama.cpp se requiere la build b12078 o superior.
- Algunas tablas de AA-Omniscience no son descargables, lo que afecta a la reproducibilidad de esos resultados parcialmente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Biblioteca (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados evaluados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guia de aplicaciones: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- AGENTS.md: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/AGENTS.md
