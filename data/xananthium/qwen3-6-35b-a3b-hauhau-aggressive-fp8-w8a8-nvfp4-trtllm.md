# Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-FP8-W8A8-NVFP4-TRTLLM

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen de Alibaba, publicado como la primera variante de pesos abiertos de la familia Qwen3.6 tras la serie Qwen3.5 de febrero. Se trata de un modelo Mixture-of-Experts (MoE) de 35.951.822.704 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token, diseñado para priorizar estabilidad y utilidad práctica en flujos de trabajo de programación agéntica y razonamiento a nivel de repositorio.

La ficha que nos ocupa, sin embargo, no es el checkpoint original de Qwen, sino una conversión de despliegue publicada por el usuario Xananthium: un checkpoint cuantizado con NVIDIA ModelOpt en formato FP8 W8A8 (pesos y activaciones en 8 bits) con caché KV nativa NVFP4 en tiempo de ejecución para TensorRT-LLM. Los pesos del lenguaje provienen de la variante comunitaria sin censura `HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive` (GGUF Q8_K_P), reconstruida al layout oficial de Qwen3.6 mediante transformaciones inversas de layout GGUF; los tensores de visión y MTP provienen del modelo oficial.

Es relevante ahora porque combina tres elementos poco habituales: una arquitectura híbrida con atención lineal Gated DeltaNet, una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y un empaquetado de cuantización orientado a servir en producción con TensorRT-LLM. No obstante, la propia model card advierte de que el soporte en GPUs Ampere (SM86, como la RTX 3090) es experimental y de que el kernel CUTLASS FP8 MoE estándar rechaza esa arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con encoder de visión; layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)); clase `Qwen3_5MoeForConditionalGeneration` |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | FP8 W8A8 (pesos y activaciones); caché KV NVFP4 en runtime; checkpoint calibrado con ModelOpt `0.47.0rc0` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint TensorRT-LLM/ModelOpt); repo de 38,3 GB |

Datos arquitectónicos adicionales: dimensión oculta 2048, 40 capas, embedding de tokens de 248.320 (con padding), salida LM de 248.320. Gated DeltaNet con 32 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128. Gated Attention con 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión RoPE 64. Expertos con dimensión intermedia 512. Entrenado con MTP multi-paso.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que intercala bloques de atención lineal Gated DeltaNet con bloques de atención con compuerta (Gated Attention) en una proporción de 3 a 1, cada uno seguido de una capa MoE. Este diseño busca reducir el coste computacional del contexto largo manteniendo la calidad de recuperación de información, y explica en parte la ventana nativa de 262.144 tokens. El MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512 por experto, lo que da los ~3B parámetros activos sobre los ~36B totales. El modelo incluye un encoder de visión y está entrenado con multi-token prediction (MTP) en varios pasos, lo que habilita decodificación especulativa.

El checkpoint aquí descrito no es un entrenamiento nuevo: es una reconstrucción y cuantización. Los pesos de lenguaje parten del GGUF Q8_K_P de la variante Hauhau Aggressive sin censura, convertidos al layout oficial de Hugging Face mediante transformaciones inversas de layout GGUF; visión y MTP se toman de `Qwen/Qwen3.6-35B-A3B`. Posteriormente se calibró y exportó con NVIDIA ModelOpt `0.47.0rc0` (commit `022767c`) usando `hf_ptq.py` con `--qformat fp8`, `--kv_cache_qformat nvfp4`, dataset `cnn_dailymail`, 256 muestras de calibración de 512 tokens, batch 1, tensor parallel 2, pipeline parallel 1 y `--skip_generate`. Las 256 muestras completaron sin NaN. El archivo `reconstruction_metadata.json` documenta el proceso de forma legible por máquina. No se dispone de información sobre volumen de tokens de preentrenamiento, composición del dataset ni detalles de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto muy amplia (262.144 tokens nativos).
- Comprensión de imágenes: pipeline `image-text-to-text` con encoder de visión nativo.
- Programación agéntica: la model card de Qwen3.6 destaca mejoras en flujos de frontend y razonamiento a nivel de repositorio.
- Preservación de pensamiento (thinking preservation): opción para retener el contexto de razonamiento de mensajes históricos, orientada a desarrollo iterativo.
- Razonamiento multi-paso y uso en agentes, con MTP entrenado para decodificación especulativa.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen suele ser multilingüe, pero no se detalla en esta ficha).
- Servicio optimizado para TensorRT-LLM con pesos FP8 W8A8 y caché KV NVFP4 calibrada.

## Casos de uso

- Razonamiento sobre repositorios completos: con 262.144 tokens de contexto nativo, el modelo puede ingerir árboles de proyecto, varios módulos y el historial de issues en una sola pasada para tareas de refactorización o auditoría de código.
- Asistente de programación agéntico en IDE: el soporte de MTP y de preservación de pensamiento permite cadenas de iteración largas sin perder el hilo del razonamiento previo, reduciendo la sobrecarga de repetir contexto.
- Despliegue de alto rendimiento en TensorRT-LLM: el empaquetado FP8 W8A8 con caché KV NVFP4 está pensado para servir en producción con menor huella de memoria que un checkpoint BF16, manteniendo precisión de activaciones en 8 bits.
- Procesamiento de documentos técnicos con imagen: al ser `image-text-to-text`, puede extraer información de diagramas, capturas de pantalla o documentación escaneada junto con el texto circundante.
- Análisis de conversaciones largas: atención al cliente o moderación sobre hilos extensos donde la ventana de 262k tokens evita truncar el historial.
- Investigación sobre cuantización: el checkpoint sirve como referencia reproducible de calibración ModelOpt FP8 + NVFP4 KV, con metadatos de reconstrucción y comandos exactos, útil para estudiar el impacto de la cuantización en un MoE híbrido.
- Evaluación de modelos sin censura en entornos controlados: la variante Hauhau Aggressive está pensada para casos donde los rechazos del modelo alineado resultan un obstáculo, siempre bajo revisión y políticas propias.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de lenguaje del modelo base Qwen3.6-35B-A3B comparando con Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B, pero los valores numéricos no están presentes en la información extraída (solo la estructura de la tabla y una imagen externa). No se han publicado resultados de benchmarks en la información disponible para este checkpoint cuantizado concreto.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 38,3 GB en safetensors; en FP8 W8A8 los pesos rondan esa cifra, por lo que se necesita al menos ~40 GB solo para pesos, más la caché KV NVFP4 y el encoder de visión.
- GPU recomendadas: NVIDIA con soporte TensorRT-LLM 1.3.0rc25, preferiblemente Hopper (H100/H200) o Blackwell, donde los kernels FP8 MoE CUTLASS están soportados de forma nativa. La configuración de calibración usó tensor parallel 2, lo que sugiere despliegue multi-GPU.
- GPUs consumer: no cabe en una RTX 4090 (24 GB) en esta cuantización; requeriría al menos dos GPU o una cuantización más agresiva no incluida en este repo.
- Ampere (RTX 3090, SM86): experimental. El kernel CUTLASS FP8 MoE estándar devuelve `CutlassFusedMoE=sm_unsupported`; AutoDeploy ofrece un fallback Torch FP8 gated-SiLU, pero solo soporta oficialmente FP8/auto KV, no NVFP4 KV. La model card indica explícitamente no anunciar servicio exitoso en SM86 hasta completar la verificación.
- Opciones de despliegue: TensorRT-LLM (formato nativo de este checkpoint). El modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero este checkpoint FP8/NVFP4 está empaquetado para TensorRT-LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato de este repo |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (este checkpoint) | ~36B | ~3B | 262.144 (ext. 1.010.000) | apache-2.0 | FP8 W8A8 + NVFP4 KV, safetensors |
| Qwen3.5-35B-A3B | no disponible | no disponible | no disponible | no disponible | BF16 original |
| Gemma4-31B | no disponible | denso | no disponible | no disponible | no disponible |
| Gemma4-26B-A4B | no disponible | ~4B | no disponible | no disponible | no disponible |

La model card del modelo base sitúa a Qwen3.6-35B-A3B frente a Qwen3.5-27B, Gemma4-31B, Qwen3.5-35B-A3B y Gemma4-26B-A4B en benchmarks de lenguaje, pero los valores concretos no están disponibles en la información proporcionada. No se dispone de datos de rendimiento del checkpoint cuantizado frente a las versiones BF16.

## Limitaciones y advertencias

- El checkpoint es una reconstrucción a partir de un GGUF Q8_K_P mediante transformaciones inversas de layout: existe riesgo de divergencia numérica respecto al modelo original, aunque el proceso está documentado en `reconstruction_metadata.json`.
- La variante base es "uncensored": puede producir contenido que los modelos alineados rechazarían. Requiere filtros y políticas propias antes de exponerlo a usuarios finales.
- Soporte Ampere (SM86) experimental y no verificado: no se debe desplegar en RTX 3090 asumiendo funcionamiento correcto.
- NVFP4 se aplica únicamente a la caché KV en runtime; los pesos no son NVFP4/W4. Cualquier expectativa de ahorro de memoria tipo W4 es incorrecta para este repo.
- La cuantización FP8 W8A8 puede degradar ligeramente tareas sensibles a precisión (matemáticas, código de precisión exacta); no se han publicado evaluaciones de la degradación.
- Idiomas soportados no documentados en esta ficha.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación.
- Sesgos conocidos: no disponibles.
- Licencia apache-2.0 permite uso comercial, pero la cadena de modelos base (Qwen3.6 y la variante Hauhau) debe verificarse por separado; la model card enlaza la licencia del modelo Qwen original.
- El repo tiene solo 33 descargas y 1 like en el momento de la consulta: es un artefacto de nicho con validación comunitaria mínima.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Xananthium/Qwen3.6-35B-A3B-Hauhau-Aggressive-FP8-W8A8-NVFP4-TRTLLM
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante sin censura de origen: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
