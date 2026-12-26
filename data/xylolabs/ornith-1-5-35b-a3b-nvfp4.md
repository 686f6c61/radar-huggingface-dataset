# Xylolabs/Ornith-1.5-35B-A3B-NVFP4

## Resumen

Ornith-1.5-35B-A3B-NVFP4 es una versión cuantizada en NVFP4 del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, tal como indica la nomenclatura A3B del checkpoint base. El problema que resuelve es doble: reduce el peso en memoria del modelo original (de BF16 a 23,420 GB en cinco shards) y mantiene la fidelidad numérica respecto al modelo en BF16, algo crítico para desplegar modelos de 35B en GPUs de una sola tarjeta de gama alta.

La cuantización combina dos esquemas: pesos NVFP4 (W4A16) en los expertos MoE enrutados y compartidos y en la `lm_head`, y proyecciones de atención en FP8. La torre de visión, el MTP nativo, los embeddings, enrutadores y normalizaciones se mantienen en BF16. El proceso se realizó con OBS/GPTQ y ModelOpt en precisión mixta, y la licencia resultante es MIT, igual que el checkpoint base.

Es relevante ahora porque demuestra que un MoE multimodal de 35B puede servirse en vLLM 0.35.0 sobre una única NVIDIA H200 con una ventana de 32.768 tokens y 64 secuencias simultáneas, con una divergencia KL muy baja respecto a BF16 (0,057 en WikiText-2 y 0,056 en texto retenido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, tipo `qwen3_5_moe`, con torre de visión y MTP nativo |
| Parametros totales | 35B (según nomenclatura del checkpoint base; recuento no verificado explícitamente) |
| Parametros activos | 3B (según sufijo A3B del checkpoint base) |
| Longitud de contexto | 32.768 tokens (configurado en el arranque recomendado con `--max-model-len 32768`); longitud máxima nativa no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos MoE enrutados y compartidos y en `lm_head`; FP8 en proyecciones de atención; BF16 en visión, MTP, embeddings, enrutadores y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 23,420 GB) |

## Arquitectura y entrenamiento

El checkpoint base pertenece a la familia `qwen3_5_moe`, lo que indica una arquitectura de transformador con capas de mezcla de expertos dispersas: un subconjunto de 3B parámetros activos por token sobre 35B totales. Incluye una torre de visión (`model.visual.*`) que lo habilita para entrada imagen-texto y un cabezal MTP (Multi-Token Prediction) nativo bajo el prefijo `mtp.*`. Los expertos MoE se dividen entre enrutados y compartidos, ambos cuantizados a NVFP4; las proyecciones de atención se cuantizan a FP8.

El proceso de cuantización es de revisión por paridad numérica frente al BF16 original: OBS/GPTQ con precisión mixta mediante ModelOpt, midiendo divergencia KL y acuerdo top-1 en WikiText-2, chat y texto retenido según la model card. No hay información en el material disponible sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento y código implícitos en el modelo base; el material proporcionado no detalla benchmarks específicos para esas tareas.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; la propia ficha sugiere usar agentes de programación para lanzar el modelo en vLLM.
- Generación con decodificación acelerada mediante MTP nativo (cabezal de predicción de múltiples tokens), aunque el material no detalla si se activa por defecto en vLLM.
- Capacidades multilingües: no disponible (la ficha no lista idiomas).

## Casos de uso

- Servicio conversacional multimodal en producción: el modelo acepta pares imagen-texto y mantiene conversaciones multi-turno; con 32.768 tokens de contexto sirve para asistentes con historial largo y adjuntos visuales en una sola H200.
- Atención al cliente automatizada con entrada visual: gestión de consultas donde el usuario aporta capturas, formularios o fotos, con la ventana de 32K cubriendo el historial completo de la conversación.
- Despliegue económico de un MoE de 35B en una sola GPU: gracias a los 23,42 GB de pesos NVFP4, cabe en H200 y simplifica la infraestructura frente a servir el BF16 original (que exigiría múltiples GPUs o un nodo).
- Integración en pipelines de agentes en vLLM: el arranque documentado (`--max-model-len 32768 --max-num-seqs 64`) permite 64 peticiones concurrentes por instancia, adecuado para agentes multi-usuario con tráfico moderado.
- Evaluación de sustitución directa del BF16: los datos de paridad (12,42 pp de diferencia media en KL ~0,057-0,080 y 89,7-91,2 % top-1) permiten comparar el coste de servir NVFP4 frente a BF16 en producción sin cambios de API.
- Prototipado de modelos multimodales en entornos con transformadores: al mantener el formato safetensors y ser compatible con `transformers`, se puede cargar con la librería para experimentos de investigación con imágenes y texto.
- Benchmarking de cuantización NVFP4: su documentación (BENCHMARKS.md, accuracy-by-size.csv) lo convierte en referencia para medir degradación de otros checkpoints cuantizados en la misma arquitectura.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de cuantización frente a BF16 en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16), no benchmarks estándar como MMLU o HumanEval.

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 23,420 GB | 0,057174 | 89,70 % | 0,080168 | 91,13 % | 0,055544 | 91,17 % | 39/40 |

En la model card también se indica que, sirviendo con vLLM 0.35.0 en una H200, la perplejidad es de 11,5 en WikiText-2 (BF16: 11,4) y de 14,7 en texto retenido (BF16: 14,5).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Peso de los pesos: 23,420 GB en 5 shards safetensors, según la model card.
- VRAM estimada para inferencia: ~23,5-24 GB solo para pesos; hay que sumar caché KV y activaciones, de modo que con `--max-model-len 32768` y `--max-num-seqs 64` el arranque documentado se ejecuta en una NVIDIA H200 (141 GB HBM3e).
- GPU recomendadas: NVIDIA H200, único hardware validado en la model card. No hay prueba pública en H100, H20 ni GPUs Blackwell; NVFP4 requiere soporte nativo de ese formato (H200 no es nativo NVFP4, por lo que el soporte de vLLM en H200 requiere la comprobación indicada en la documentación de vLLM).
- Cabida en GPU de consumo: con ~23,5 GB de pesos, no cabe en RTX 4090 (24 GB) cumpliendo el margen para KV cache y contexto largo; en RTX 5090 (32 GB) quedaría ajustada y no está validada por el autor. En Mac o GPUs sin soporte NVFP4 no aplica.
- Opciones de despliegue: vLLM 0.35.0 con el comando `vllm serve Xylolabs/Ornith-1.5-35B-A3B-NVFP4 --max-model-len 32768 --max-num-seqs 64`; transformers (5.27.0) para evaluación en PyTorch; llama.cpp/Ollama no tienen soporte NVFP4 documentado aquí.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card referencia una comparativa completa de rivales en BENCHMARKS.md, pero no se incluye su contenido en el material disponible. Los puntos de comparación seguros son:

| Modelo | Params | Contexto | Cuantizacion | Tamano en disco | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs/Ornith-1.5-35B-A3B-NVFP4 | 35B totales / 3B activos | 32.768 | NVFP4 + FP8 + BF16 mixto | 23,420 GB | MIT |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | no disponible | MIT |

Alternativas comparables de la misma familia o tamaño (otros MoE de 35B-A3B cuantizados) no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a NVFP4 introduce pequeñas divergencias frente a BF16: KL de 0,057 en WikiText-2 y 0,080 en chat, con acuerdo top-1 de ~90 %; el chat muestra mayor degradación que el texto corrido.
- El "answer check" es 39/40, es decir, no es paridad exacta; conviene validar tareas sensibles de razonamiento y matemáticas antes de sustituir el BF16.
- Requiere vLLM 0.35.0 o transformers 5.27.0 (versiones concretas indicadas en la card); versiones anteriores no están validadas.
- El formato NVFP4 no se sirve en GPUs sin dicha capacidad y no hay soporte documentado en llama.cpp/Ollama.
- El uso de 32.768 tokens es una configuración de arranque, no necesariamente el límite nativo del modelo; superarla no está garantizado.
- Riesgo de alucinación y sesgos: no hay documentación en la información proporcionada sobre evaluación de sesgos o seguridad.
- Idiomas soportados: no disponible; si se asumen multilingüismo del modelo base (Qwen 3.5 MoE), no está confirmado en la ficha.
- Licencia MIT con archivos LICENSE, UPSTREAM_QWEN_LICENSE y NOTICE; revisar UPSTREAM_QWEN_LICENSE antes de uso comercial, ya que la ficha mantiene cláusulas adicionales del autor original.
- La nomenclatura 35B-A3B no está verificada contra un recuento real de parámetros; el material advierte de que el recuento no es oficial.
- El checkpoint lleva pocas descargas (243) y 0 likes; no hay evidencia comunitaria masiva de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guía en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs quantization: https://github.com/XylolabsInc/tensix-bfp-gptq (referenciado en assets de la card)
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
