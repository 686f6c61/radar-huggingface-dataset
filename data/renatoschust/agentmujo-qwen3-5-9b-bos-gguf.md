# renatoschust/agentmujo-qwen3.5-9b-bos-gguf

## Resumen

AgentMujo Qwen3.5-9B BOS es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B de Alibaba, especializado en function calling y en el idioma bosnio (código ISO `bs`). Lo desarrolla el usuario renatoschust y se distribuye como cuantización GGUF Q8_0, pensada para su uso con llama.cpp y Ollama. El modelo parte de un adaptador LoRA de rango 64 (más los embeddings) entrenado durante 200 pasos sobre un subconjunto del dataset agentmujo-joint-01, que posteriormente se fusionó en los pesos base en bf16 y se convirtió a GGUF.

La relevancia de esta ficha es doble. Por un lado, cubre un hueco poco habitual: el soporte de tool calling estructurado en una lengua de bajos recursos como el bosnio. Por otro, el autor documenta de forma explícita el proceso de conversión (obligatorio `--no-mtp` para evitar el error `blk.24 not found`) y advierte de que la calidad solo se ha verificado con una prueba de formato de 5 casos, no con la batería completa de evaluación.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B) y se publica bajo licencia Apache 2.0. El repositorio ocupa 9,5 GB y el archivo principal `model-q8.gguf` ronda los 8,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B); no se detalla en la model card |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de Ollama sugiere `num_ctx 16384` |
| Tipos de cuantizacion | GGUF Q8_0 (única publicada en este repo); existe versión fusionada en bf16 en otro repo |
| Idiomas soportados | bosnio (`bs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); safetensors en el repo fusionado bf16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen/Qwen3.5-9B (revisión `c20223623576`), un transformer decoder-only de aproximadamente 9B parámetros. Sobre esa base se entrenó un adaptador LoRA de rango 64 que incluye también los `embed_tokens`, durante 200 pasos. El adaptador se fusionó en los pesos base en bf16 y el resultado se convirtió a GGUF con `convert_hf_to_gguf.py --outtype f16 --no-mtp`, generando 427 tensores y un fichero f16 de 17,9 GB, que después se cuantizó a Q8_0 con `llama-quantize`.

El entrenamiento se realizó en el superordenador LUMI (de ahí la etiqueta "LUMI" en el nombre) sobre un subconjunto del dataset `shaban2024/agentmujo-joint-01`, versión `joint_v0.43`, con 32.660 ejemplos. La model card no detalla la composición exacta del dataset, el número total de tokens ni si hubo fases de RLHF o DPO. La innovación principal es el protocolo de tool calling: el adaptador se validó con una prueba de formato que obtuvo 5 de 5 respuestas canónicas con la etiqueta `tool_call`, lo que confirma que el modelo emite el formato estructurado esperado, aunque no mide la calidad semántica de las llamadas.

## Capacidades

- Generación de texto conversacional en bosnio.
- Function calling / tool calling con formato estructurado canónico (etiqueta `tool_call`), validado con una prueba de formato de 5 casos.
- Razonamiento multi-turno y uso como agente dentro de pipelines que sigan el protocolo de sistema documentado en `benchmark/system_spec_bs.txt`.
- Capacidades multilingües limitadas al bosnio según la model card (no se declaran otros idiomas).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en esta variante; el modelo base relacionado se etiqueta explícitamente como "NonThinking".
- Compatible con endpoints (`endpoints_compatible` en los tags de Hugging Face).

## Casos de uso

- Asistentes de atención al cliente en bosnio: el modelo puede gestionar conversaciones multi-turno con contexto ampliado (el ejemplo de Ollama configura `num_ctx 16384`) y responder en la lengua del usuario.
- Agentes de automatización con tool calling: al emitir llamadas estructuradas en formato canónico, puede integrarse en orquestadores que ejecuten funciones externas (consultas a bases de datos, APIs internas) a partir de lenguaje natural en bosnio.
- Automatización de soporte técnico: el ejemplo de la model card ("Koji servis troši najviše CPU-a?") sugiere su uso para consultas de diagnóstico de sistemas y monitorización, conectando con herramientas de observabilidad.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q8_0 de unos 8,9 GB, cabe en GPUs de consumo con suficiente VRAM y permite inferencia offline sin depender de servicios en la nube.
- Prototipado de agentes de computer-use: el ecosistema del autor publica benchmarks de GUI-grounding (ScreenSpot-Pro) y evidencias de acciones firmadas (gama-mandate), lo que sugiere su uso en líneas de investigación de agentes que interactúan con interfaces.
- Investigación en lenguas de bajos recursos: sirve como punto de partida para estudiar el comportamiento de tool calling en bosnio y compararlo con modelos multilingües más grandes.
- Integración en pipelines de CI/CD para pruebas de formato: la prueba de 5 casos y el protocolo de sistema permiten usar el modelo como referencia para validar que otros modelos emiten el formato de llamada esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad general (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta una prueba de formato interna de 5 casos con resultado 5/5 en emisión canónica de la etiqueta `tool_call`, y advierte explícitamente de que no se ejecutó la batería completa AgentMujo-Bench (48 casos).

Los benchmarks publicados en el ecosistema del autor corresponden a otras líneas de trabajo, no a este modelo:

| Benchmark | Resultado | Nota |
|---|---|---|
| ScreenSpot-Pro (línea computer-use) | 1.355/1.581 = 85,71 % | Publicado con predicciones por ítem y scorer (DOI 10.5281/zenodo.24732632) |
| AgentMujo-Bench (48 casos) | no ejecutado | La model card lo declara pendiente |
| Prueba de formato tool_call | 5/5 | Solo prueba de formato, no de calidad |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa unos 8,9 GB, por lo que se necesitan aproximadamente 9-11 GB de VRAM para cargar los pesos completos en GPU, más el espacio para el contexto (a 16.384 tokens el KV cache añade varios GB según la configuración).
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso local cómodo.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más si se reduce el contexto; en 8 GB no cabe el Q8_0 completo y habría que recurrir a cuantizaciones menores (no publicadas en este repo).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama (la model card incluye un Modelfile de ejemplo con `num_ctx 16384`). No se documenta soporte de vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| AgentMujo Qwen3.5-9B BOS (este) | ~9B | no disponible (ejemplo 16.384) | bosnio | Apache 2.0 | GGUF Q8_0 | Ajuste LoRA para tool calling en bosnio; validación solo de formato |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | multilingüe (no detallado) | Apache 2.0 | safetensors | Modelo base sin especialización en bosnio ni en tool calling |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | ~9B | no disponible | bosnio | no disponible | GGUF Q8 | Punto de partida declarado por el autor; sin ajuste de tool calling |
| agentmujo-qwen3-vl-30b-a3b-lora | ~30B (MoE, activos no disponibles) | no disponible | no disponible | no disponible | LoRA | Variante multimodal del mismo ecosistema, mayor tamaño |

## Limitaciones y advertencias

- La calidad solo se ha verificado con una prueba de formato de 5 casos; no se ejecutó la batería completa AgentMujo-Bench de 48 casos, por lo que el rendimiento real en tareas de agente es incierto.
- El modelo está especializado únicamente en bosnio; no se declaran capacidades en castellano ni en otros idiomas, y su uso fuera de `bs` puede degradarse.
- Riesgo de alucinación inherente a los modelos de ~9B, agravado por el ajuste corto (200 pasos) y por la falta de evaluación de calidad.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-9B, hereda los sesgos del corpus de entrenamiento original, no evaluados aquí.
- La conversión requiere `--no-mtp` de forma obligatoria para el checkpoint Qwen3.5; omitirlo provoca el error `blk.24 not found`. Cualquier reproducción del pipeline debe respetar esta restricción.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad ni de idoneidad para producción; se recomienda validar con un conjunto de evaluación propio antes de desplegar.
- No se documenta soporte de vLLM ni TGI, lo que limita las opciones de escalado en producción frente a otros formatos.
- El contexto máximo real no está especificado; el valor de 16.384 del ejemplo de Ollama es una configuración sugerida, no un límite confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador LoRA: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora
- Versión fusionada bf16: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos
- Versión fechada: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-2026-11-05
- Modelo de partida: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Variante multimodal: https://huggingface.co/renatoschust/agentmujo-qwen3-vl-30b-a3b-lora
- Dataset: https://huggingface.co/datasets/shaban2024/agentmujo-joint-01
- Benchmark computer-use (DOI): https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (DOI): https://doi.org/10.5281/zenodo.24732646
