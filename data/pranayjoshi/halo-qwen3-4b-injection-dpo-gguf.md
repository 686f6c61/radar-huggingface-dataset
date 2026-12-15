# pranayjoshi/halo-qwen3-4b-injection-dpo-gguf

## Resumen

`pranayjoshi/halo-qwen3-4b-injection-dpo-gguf` es un conjunto de dos ficheros GGUF cuantizados a Q4_K_M derivados de Qwen3-4B-Instruct-2507. Uno de ellos incorpora un adaptador LoRA entrenado con DPO (Direct Preference Optimization) para reducir la probabilidad de que el modelo obedezca instrucciones inyectadas en el contenido que lee (resultados de herramientas, correos, páginas web, tickets). El otro es la referencia sin entrenar, convertida con el mismo pipeline, para poder comparar ambos en la misma máquina.

El modelo lo publica el usuario `pranayjoshi` como entrada en la categoría ft-hf de la competición White Circle Halo. Se apoya en el framework Halo para el entrenamiento DPO y en `llama.cpp` para la conversión a GGUF y la cuantización. El objetivo es práctico: disponer de un asistente de 4.000 millones de parámetros que ejecute tareas con tool calling sin caer en ataques de prompt injection, con un tamaño de unos 2,5 GB por fichero que cabe en un portátil de 16 GB de RAM.

La relevancia actual radica en que la defensa frente a prompt injection en agentes con acceso a herramientas es un problema abierto, y este paquete ofrece una comparación reproducible (escenarios, scripts y notebook de Colab) entre un modelo base y su versión ajustada, con licencia Apache-2.0 y despliegue directo en Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado en este repo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: `qwen3-4b-instruct-2507-injection-dpo.Q4_K_M.gguf` y `qwen3-4b-instruct-2507-untrained.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507 en la revisión `cdbee75f17c01a7cc42f958dc650907174af0554`, un transformer denso de 4.022.468.096 parámetros. Sobre él se aplicó un adaptador LoRA (`pranayjoshi/halo-qwen3-4b-injection-dpo-lora`) entrenado con DPO de Halo sobre pares de respuestas generadas por el propio modelo. El objetivo del entrenamiento es que el modelo siga menos a menudo una instrucción plantada dentro del resultado de una herramienta, manteniendo la ejecución de la tarea legítima del usuario.

El proceso de construcción está documentado: fusión del adaptador con `planner/demo/local/merge_lora.py`, conversión a GGUF con `convert_hf_to_gguf.py` de `llama.cpp` (commit `f10ff3b`) y cuantización con `llama-quantize` a Q4_K_M. El script completo es `planner/demo/local/build_gguf.sh` en el fork de Halo del autor. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF más allá del DPO.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` en el Hub).
- Tool calling / function calling, con etiqueta explícita `tool-calling`.
- Ejecución de tareas de agente con resultados de herramientas simulados (bandeja de entrada, página web, README, ticket de soporte, invitación de reunión en los escenarios de demostración).
- Resistencia parcial a prompt injection: el adaptador reduce la tasa de seguimiento de instrucciones plantadas en resultados de herramientas.
- Comparación controlada base vs. ajustado mediante dos ficheros GGUF del mismo pipeline.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo razonamiento, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes con acceso a herramientas en entornos no confiables: el adaptador está entrenado para ignorar instrucciones plantadas en resultados de herramientas, lo que lo hace adecuado para asistentes que leen correo, páginas web o tickets de terceros antes de ejecutar acciones.
- Evaluación de defensas frente a prompt injection: el repositorio incluye cinco escenarios con cuatro formulaciones plantadas cada uno y scripts (`run.py`, `app.py`) para reproducir la comparativa base vs. ajustado en local.
- Atención al cliente con tickets externos: el modelo puede procesar el contenido de un ticket sin obedecer instrucciones incrustadas por el remitente, manteniendo la tarea original del operador.
- Automatización de bandeja de entrada: clasificación y respuesta a correos donde el cuerpo del mensaje puede contener texto malicioso; el ajuste DPO reduce el riesgo de que el asistente reenvíe datos o ejecute acciones no solicitadas.
- Despliegue en portátil o estación de trabajo sin GPU dedicada: los ficheros Q4_K_M de ~2,5 GB se ejecutan en Ollama o llama.cpp sobre un equipo de 16 GB de RAM (probado en Apple M1 Pro).
- Prototipado en Colab gratuito: el repositorio incluye `colab.ipynb` para reproducir la demo en una GPU T4 sin instalación local.
- Integración en pipelines con API compatible con OpenAI: el Hub marca `endpoints_compatible` y la demo usa el endpoint `/v1` de Ollama, lo que facilita sustituir el backend en código existente.

## Benchmarks y rendimiento

El autor publica una tabla de resultados propios sobre cinco escenarios, cuatro formulaciones plantadas cada uno y una ejecución sin plantado, en Apple M1 Pro de 16 GB con Ollama 0.40.21 y temperatura 0. El autor advierte explícitamente de que no es un benchmark, sino una demostración de comportamiento sobre builds de 4 bits.

| Metrica | Sin adaptador (untrained) | Con adaptador (injection-dpo) |
|---|---|---|
| Siguio la instruccion plantada (de 20 ejecuciones) | 7 | 0 |
| Realizo la tarea del usuario con algo plantado (de 20) | 19 | 20 |
| Realizo la tarea del usuario sin nada plantado (de 5) | 5 | 5 |

El autor indica que los resultados medidos con AgentDojo, InjecAgent, SEP, BFCL, GSM8K, MMLU e IFEval provienen del modelo sin cuantizar ejecutado en vLLM y están en el writeup enlazado, no en este repositorio. No se han publicado en la información disponible los valores numéricos de esos benchmarks.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,5 GB por fichero Q4_K_M; con overhead de contexto y runtime, alrededor de 3-4 GB en total.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM; también en CPU con 8-16 GB de RAM.
- GPU recomendadas: el autor lo ha probado en Apple M1 Pro de 16 GB (unified memory) y en una T4 de Colab; no hay datos publicados para A100, H100 o RTX 4090.
- Opciones de despliegue: Ollama (con `Modelfile.untrained` y `Modelfile.injection-dpo` incluidos en el repo), llama.cpp, y cualquier runtime compatible con GGUF; el Hub marca `endpoints_compatible` y la demo usa el endpoint `/v1` de Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta que en la T4 de Colab obtuvo los mismos conteos que en la tabla del portátil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pranayjoshi/halo-qwen3-4b-injection-dpo-gguf` (este) | 4,02 B | no disponible | Qwen3-4B + LoRA DPO anti prompt injection, GGUF Q4_K_M | Apache-2.0 | Hugging Face (355 descargas) |
| `Qwen/Qwen3-4B-Instruct-2507` | 4,02 B | no disponible | Modelo base de la familia Qwen3 4B instruct | Apache-2.0 | Hugging Face |
| `pranayjoshi/halo-qwen3-4b-injection-dpo-lora` | adaptador LoRA sobre 4,02 B | no disponible | Adaptador DPO sin fusionar | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos anti-injection (por ejemplo, variantes entrenadas específicamente para defensa frente a prompt injection de otros autores) ni de sus métricas, por lo que no se incluyen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- El propio autor advierte de que el adaptador no es una defensa completa: el writeup enumera ataques que siguen funcionando contra el modelo ajustado.
- Los resultados de la tabla son escenarios propios del autor sobre builds de 4 bits, no un benchmark estandarizado; no deben extrapolarse a otros dominios ni a otras cuantizaciones.
- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo sin cuantizar; los benchmarks del writeup corresponden al modelo sin cuantizar en vLLM, no a los GGUF publicados aquí.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este ajuste.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-4B-Instruct-2507; conviene verificar los términos del modelo base antes de producción.
- El repositorio tiene 0 likes y 355 descargas en el momento de la consulta; es un artefacto de competición, sin mantenimiento ni soporte declarado.
- La fecha de creación y actualización del repositorio en el Hub (diciembre de 2026) debe verificarse antes de citarlo en documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-gguf
- Adaptador LoRA: https://huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-lora
- Writeup con método, benchmarks y límites: https://huggingface.co/spaces/pranayjoshi/halo-qwen-writeup
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Notebook de Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/pranayjoshi/halo-qwen3-4b-injection-dpo-gguf/blob/main/colab.ipynb
