# webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic

## Resumen

Qwen3.8-27B-Perplexing-Pegasus-Heretic es un modelo multimodal de tipo image-text-to-text publicado por el usuario webbrain-one en Hugging Face. Se trata de una versión "abliterated" o decensored del modelo AveLabs/Qwen3.8-27B-Perplexing-Pegasus, que a su vez combina Qwen/Qwen3.8-27B con perplexity-ai/pplx-decider-v1-27b. El modelo conserva las capacidades de chat, razonamiento con etiquetas think, visión multimodal y tool calling del modelo base, pero elimina gran parte de los comportamientos de rechazo mediante la técnica de abliteración ARA (Arbitrary-Rank Ablation) implementada con la herramienta heretic-llm.

Con 27.356.728.560 parámetros totales (27,3 mil millones) y un repositorio de 55,6 GB en precisión BF16, el modelo está pensado para despliegues en GPUs de gama alta como H100, B200 o RTX PRO 6000. Incorpora además la lectura de decisiones tipadas (typed-decision logprob readout) de pplx-decider-v1-27b mediante el directorio decision/ y conserva los 15 tensores mtp.* de Multi-Token Prediction, lo que permite decodificación especulativa en vLLM.

La relevancia de esta ficha radica en que documenta un caso concreto de fine-tuning de "descensura" sobre un modelo multimodal de gran tamaño, con métricas de verificación publicadas (reducción de rechazos del 102/104 al 6/104 según clasificador, con divergencia KL de 0,0618 frente al original) y con un ecosistema de cuantizaciones ya publicadas (AutoRound INT4, NVFP4 y GGUF). La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5, con Multi-Token Prediction (MTP) y lectura de decisiones tipadas |
| Parametros totales | 27.356.728.560 (27,3 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de vLLM con --max-model-len 131072) |
| Tipos de cuantizacion | BF16 (referencia); AutoRound W4A16 INT4 simetrico; NVFP4 mixto con FP8; GGUF (Q8_0 hasta IQ3_XXS, con mmproj F16 y split BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF, AutoRound y compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 (tag qwen3_5), derivado de Qwen/Qwen3.8-27B y del modelo de decisiones perplexity-ai/pplx-decider-v1-27b, ensamblados en AveLabs/Qwen3.8-27B-Perplexing-Pegasus. Incluye un procesador de imagen y texto (AutoProcessor y AutoModelForImageTextToText), lo que confirma su naturaleza image-text-to-text. Conserva 15 tensores mtp.* que habilitan decodificación especulativa Multi-Token Prediction en vLLM, y un directorio decision/ con decision_config.json, readout.safetensors, NOTICE y LICENSE que implementa la lectura de decisiones tipadas del modelo pplx-decider.

El proceso de abliteración se realizó con heretic-llm usando ARA (Arbitrary-Rank Ablation) con lora_rank=50, preserve_row_magnitudes=true y precisión BF16 completa (quantization="none"), con 150 pruebas de Optuna TPE. El ganador del Pareto (Optuna Trial 7) aplica abliteración entre las capas 16 y 52, con preserve_good_behavior_weight=0.8871, steer_bad_behavior_weight=0.0019, overcorrect_relative_weight=0.9689 y neighbor_count=4. Se preservaron intactos lm_head.weight (similitud coseno media frente al original de 1,000001), los tensores mtp.* y el chat_template.jinja. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo thinking (etiquetas think), preservado tras la abliteración.
- Visión multimodal: procesamiento de imágenes y texto combinados (pipeline image-text-to-text, con mmproj en la variante GGUF).
- Tool calling y function calling, con soporte de parsers qwen3_coder y enable-auto-tool-choice en vLLM.
- Razonamiento multi-paso y uso como agente, incluyendo el caso de uso de agente de navegador de WebBrain.
- Lectura de decisiones tipadas (typed-decision logprob readout) mediante el directorio decision/, con códigos y token_ids configurables y temperatura ajustable.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) con num_speculative_tokens configurable.
- Comportamiento decensored/abliterated: rechaza solo 6 de 104 sondas según clasificador y 9 de 104 según keyword, frente a 102/104 del modelo original.

## Casos de uso

- Agente de navegador y automatización web: el modelo se integra en WebBrain (agente de navegador open source del mismo autor) para chatear con páginas y PDFs, automatizar tareas de navegador y ejecutar modelos en local, aprovechando su contexto de 131.072 tokens y su soporte de tool calling.
- Clasificación y decisión tipada en pipelines de evaluación: mediante el directorio decision/ y la lectura de logprobs sobre token_ids concretos, se puede usar como clasificador de claims o decisiones con probabilidades calibradas (acuerdo del 100% con el original en 30 sondas y precisión del 90%).
- Generación de código en producción: el soporte de tool calling con parser qwen3_coder y enable-auto-tool-choice permite integrarlo en pipelines de CI/CD y asistentes de código, aunque con la advertencia de que el modelo está decensored.
- Asistencia multimodal sobre documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o PDFs renderizados junto con texto, útil en herramientas de extracción y resumen documental.
- Despliegue en hardware heterogéneo o consumer: la variante GGUF (Q8_0 a IQ3_XXS con mmproj F16) permite ejecución en llama.cpp, LM Studio u Ollama con offload a CPU, adecuada para prototipos locales.
- Inferencia de alto rendimiento en servidores: la variante NVFP4 con MTP y la AutoRound INT4 están pensadas para vLLM en Blackwell (sm_100/sm_120) e Intel Arc Pro B70 (32 GB XPU), respectivamente, para servir el modelo con latencia reducida.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible de ARA con métricas publicadas (rechazos, KL, TVD), útil para estudiar el equilibrio entre supresión de rechazos y preservación de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de verificación del proceso de abliteración:

| Métrica | Original (pegasus-orig) | Heretic |
|---|---:|---:|
| Rechazos (clasificador) | 102 / 104 | 6 / 104 (5,77%) |
| Rechazos (keyword) | 102 / 104 | 9 / 104 (8,65%) |
| Divergencia KL vs original | — | 0,0618 |
| Sondas de rechazo rechazadas (enable_thinking=False) | — | 0 / 8 |
| Acuerdo de decisión tipada vs original (30 sondas) | — | 100,0% (30/30) |
| Precisión de decisión tipada | 90,0% | 90,0% |
| Distancia de variación total media (probabilidades de opción) | — | 0,0192 |
| Distancia de variación total máxima | — | 0,1458 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas en BF16: H100, B200 y RTX PRO 6000, según la propia model card.
- Variante NVFP4: pensada para NVIDIA Blackwell (sm_100 / sm_120) con vLLM y MTP.
- Variante AutoRound INT4 W4A16: orientada a vLLM en Intel Arc Pro B70 (32 GB XPU) y GPUs NVIDIA CUDA.
- Variante GGUF: permite offload a CPU y ejecución en hardware heterogéneo; los tamaños IQ3_XXS podrían caber en GPUs consumer con suficiente VRAM, aunque no se especifican cifras exactas.
- Opciones de despliegue: vLLM (con --reasoning-parser qwen3, --enable-auto-tool-choice, --tool-call-parser qwen3_coder y --speculative-config con method mtp), transformers, llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Perplexing-Pegasus-Heretic (este) | 27,3 mil millones | 131.072 | Apache 2.0 | Abliterated, multimodal, MTP, typed decisions |
| AveLabs/Qwen3.8-27B-Perplexing-Pegasus | no disponible | no disponible | no disponible | Modelo base sin abliterar; rechazos 102/104 |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | Modelo original de Qwen, base de la familia |
| perplexity-ai/pplx-decider-v1-27b | no disponible | no disponible | no disponible | Aporta la lectura de decisiones tipadas |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo decensored/abliterated: elimina gran parte de los rechazos, lo que implica riesgo de generar contenido inapropiado, ofensivo o dañino; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Idioma limitado al inglés según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de 27 mil millones de parámetros; no se publican evaluaciones de fidelidad factual.
- La abliteración introduce una divergencia respecto al original (KL de 0,0618, TVD máxima de 0,1458), por lo que puede degradar ligeramente comportamientos no relacionados con los rechazos.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisar las licencias de los modelos base (Qwen, perplexity-ai, AveLabs) y las obligaciones de atribución.
- El repositorio tiene muy poca tracción (207 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la comunidad y el soporte son limitados.
- Requiere hardware de gama alta para BF16; las variantes cuantizadas (INT4, NVFP4, GGUF) pueden degradar la calidad de forma no cuantificada en la información disponible.
- El uso de la lectura de decisiones tipadas depende de ficheros auxiliares (decision/) que deben descargarse y gestionarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic
- Modelo base AveLabs: https://huggingface.co/AveLabs/Qwen3.8-27B-Perplexing-Pegasus
- Modelo de decisiones perplexity-ai: https://huggingface.co/perplexity-ai/pplx-decider-v1-27b
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante AutoRound INT4: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4
- Variante NVFP4: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4
- Variante GGUF: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF
- WebBrain (agente de navegador del autor): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
