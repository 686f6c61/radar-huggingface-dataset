# Xylolabs/Qwen3-0.6B-QC

## Resumen

Qwen3-0.6B-QC es una exportación cuantizada del modelo Qwen/Qwen3-0.6B de Alibaba Qwen, empaquetada por Xylolabs como binarios de contexto QNN de Qualcomm para ejecutarse sobre la NPU Hexagon mediante ONNX Runtime con el proveedor QNN. No es un modelo nuevo: reutiliza los pesos del checkpoint `c1899de289a0` de Qwen3-0.6B y los transforma en un grafo ONNX cuantizado con el objetivo de acelerar la inferencia en silicio Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing con Hexagon HTP v68).

El modelo base es un decoder causal denso de 0,6B parámetros (0,44B sin embeddings) con 28 capas y atención GQA (16 cabezas Q, 8 KV). La particularidad de esta variante es el esquema de precisión mixta: W4A16 en los pesos lineales con `down_proj` en W8 en las capas 2, 26 y 27, caché KV en UINT8 y `lm_head` en W8A16, con binarios de contexto compartidos para relaciones de aspecto AR=64 y AR=1 y una longitud de contexto operativa de 1024 tokens. Es relevante ahora porque demuestra que un LLM de la familia Qwen3 puede ejecutarse en NPUs de borde con más de 200 tokens/s en prefill y ~13 tokens/s en generación, con un consumo de memoria de 219 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal denso, GQA (16 cabezas Q, 8 KV), 28 capas |
| Parámetros totales | 0,6B (0,44B sin embeddings) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 1024 en los binarios QNN publicados (`ctx_len=1024`) |
| Tipos de cuantización | W4A16 con `down_proj` W8 (capas 2, 26, 27), caché KV UINT8, `lm_head` W8A16 |
| Idiomas soportados | en, zh, ko (según metadatos); el modelo base Qwen3 declara 100+ idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / binarios de contexto QNN (ONNX Runtime QNN), 0,7 GB de repo; 395,6 MB de binarios QNN |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-0.6B original: un transformer decoder causal denso con 28 capas, normalización RMSNorm, atención con GQA (16 cabezas de consulta y 8 de clave/valor) y embedding de tokens compartido con la cabeza de salida. El modelo base se entrenó en dos fases (pretraining y post-training) y soporta conmutación entre modo de razonamiento y modo directo mediante etiquetas think dentro de la misma plantilla de conversación.

La aportación de Xylolabs es puramente de despliegue: conversión del checkpoint a ONNX Runtime y compilación a binarios de contexto QNN para el Hexagon Tensor Processor. La cuantización es mixta (W4A16 con excepciones en W8 para tres capas de `down_proj` y para `lm_head`, más KV en UINT8) para equilibrar tamaño y precisión en la NPU. Los binarios se compilan para dos relaciones de aspecto de contexto compartidas (AR=64 y AR=1), lo que permite reutilizar el grafo compilado con distintos rellenos de entrada. El repositorio incluye un runner `run_qnn_llm.py`; no se documenta en la información disponible ningún dato sobre el dataset de entrenamiento o sobre fases de RLHF/DPO específicas de esta cuantización.

## Capacidades

- Generación de texto autoregresiva en modo conversacional y en modo de razonamiento (etiquetas think).
- Razonamiento de varios pasos, matemáticas y generación de código heredados del Qwen3 base.
- Seguimiento de instrucciones y alineación con preferencias humanas según la documentación de Qwen3.
- Soporte de agentes y llamada a herramientas (tool calling / function calling) en el modelo base.
- Capacidad multilingüe declarada por Qwen3 (100+ idiomas); los metadatos de esta exportación restringen el etiquetado a en, zh y ko.
- Ejecución en NPU Hexagon mediante ONNX Runtime QNN, con proveedor `onnxruntime-qnn` y binarios precompilados.
- Cuantización optimizada para memoria (219 MB de RSS medidos en QCS6490).

## Casos de uso

- Asistentes embebidos en dispositivos con NPU Qualcomm: el modelo cabe en 219 MB de memoria y genera a ~13 tokens/s en QCS6490, adecuado para asistentes de voz o chat local en dispositivos de borde sin GPU dedicada.
- Automatización de atención al cliente en kioscos o terminales: con 1024 tokens de contexto operativo, gestiona conversaciones cortas multi-turno y responde a consultas de dominio acotado sin conexión a la nube.
- Clasificación y extracción de información en el dispositivo: el prefill a ~239 tokens/s (pp128) permite procesar respuestas de formularios, tickets o mensajes cortos y etiquetarlos localmente.
- Traducción y resumen de textos breves en inglés, chino y coreano en dispositivos de borde, aprovechando las capacidades multilingües del modelo base.
- Generación de código asistida en entornos de desarrollo con NPU local: útil para autocompletar fragmentos cortos o explicar funciones, dado que el modelo base está entrenado en código y soporta llamada a herramientas.
- Prototipado de agentes locales con tool calling: el runner `run_qnn_llm.py` permite integrar el modelo en scripts de automatización con prompts estructurados y validar flujos de agente antes de moverlos a un modelo mayor.
- Evaluación y benchmarking de NPUs Hexagon: el repositorio `npU-benchmarks` y `BENCHMARKS.md` sirven para medir rendimiento y precisión de cuantizaciones sobre hardware Qualcomm antes de desplegar modelos mayores.

## Benchmarks y rendimiento

| Hardware | Precisión | Binarios QNN | pp128 (tokens/s) | tg32 (tokens/s) | Precisión (96q) | RSS / Temp. pico |
|---|---|---:|---:|---:|---:|---|
| QCS6490 DragonWing (Hexagon HTP v68, burst) | W4A16 + UINT8 KV + W8 head | 395,6 MB | 239,31 | 13,38 | 71/96 (BF16: 73/96) | 219 MB / 45,7 °C |

Las mediciones se hicieron con `ctx_len=1024` y `taskset -c 4`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, probada en QCS6490 DragonWing con HTP v68. No se documenta compatibilidad con otras NPUs en la información disponible.
- Memoria: 219 MB de RSS medidos en QCS6490; el repositorio completo ocupa 0,7 GB y los binarios QNN 395,6 MB.
- GPU dedicada: no aplica; esta exportación requiere el proveedor ONNX Runtime QNN, no CUDA/ROCm.
- Cabe en dispositivos de borde con NPU Hexagon; no hay soporte documentado para RTX 4090, A100, H100 ni GPUs de consumo.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` y el script `run_qnn_llm.py` incluido. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta exportación.
- Rendimiento medido en QCS6490: 239,31 tokens/s en prefill (pp128) y 13,38 tokens/s en generación (tg32) en modo burst.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-QC (este) | 0,6B | 1024 (QNN); 32.768 en base | ONNX / QNN, NPU Hexagon | Apache-2.0 | Hugging Face, 168 descargas |
| Qwen/Qwen3-0.6B | 0,6B | 32.768 | PyTorch safetensors, GPU/CPU | Apache-2.0 | Hugging Face |
| Otros Qwen3-0.6B cuantizados (GGUF, AWQ) | 0,6B | según modelo base | GGUF / ONNX CPU | Apache-2.0 | no disponible en la información proporcionada |

No hay datos de rendimiento del Qwen3-0.6B-QC frente a Qwen3-0.6B original en GPU en la información disponible; solo se compara la precisión 71/96 frente a 73/96 en BF16 sobre el mismo set de 96 preguntas.

## Limitaciones y advertencias

- Dependencia estricta de hardware Qualcomm: los binarios QNN están compilados para Hexagon HTP v68; no funcionan en GPU NVIDIA/AMD ni en CPU sin conversión adicional.
- Contexto operativo reducido a 1024 tokens en los binarios publicados, frente a los 32.768 del modelo base.
- Pérdida de precisión medida: 71/96 frente a 73/96 en BF16 en el set de 96 preguntas.
- Riesgo de repeticiones infinitas en modo generación, advertido por la documentación de Qwen3; recomienda ajustar `presence_penalty` a 1.5.
- Etiquetado de idiomas restrictivo (en, ko, zh) pese a que el modelo base declara 100+ idiomas; el rendimiento fuera de esos tres idiomas no está verificado.
- Licencia Apache-2.0 heredada del modelo base; no se han documentado restricciones adicionales de uso comercial.
- Cambio reciente en `run_qnn_llm.py` (2026-12-29): la versión anterior podía colgar la placa si la NPU rechazaba un archivo de pesos; conviene usar la versión actual.
- Proyecto de comunidad independiente, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-0.6b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
