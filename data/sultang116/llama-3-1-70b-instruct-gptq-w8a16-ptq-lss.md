# Sultang116/Llama-3.1-70B-Instruct-GPTQ-W8A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-GPTQ-W8A16-PTQ-LSS es una cuantización post-entrenamiento (PTQ) del modelo meta-llama/Llama-3.1-70B-Instruct, publicada por el usuario Sultang116. Se ha generado con GPTQ en modo weight-only (W8A16): los pesos se almacenan en enteros de 8 bits con grupo de 128 y simetría, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` se mantiene en bfloat16. El checkpoint se distribuye en formato compressed-tensors `pack-quantized` y está pensado para servirse con vLLM.

El propósito declarado es puramente de investigación: medir cómo la cuantización post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulación social (predicción de respuestas a encuestas y de efectos de tratamiento), comparándolo con el modelo base en bfloat16. No es un checkpoint afinado ni evaluado para otros usos.

Aunque el nombre indica 70B, el recuento real de parámetros en los safetensors es de 19.750.200.416 (unos 19,75 mil millones), lo que conviene tener en cuenta al planificar el despliegue. El modelo hereda la licencia Llama 3.1 Community License y la política de uso aceptable de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados GPTQ W8A16 |
| Parámetros totales | 19.750.200.416 (según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.1, no confirmada en la model card) |
| Tipos de cuantización | GPTQ weight-only 8 bits (int8), grupo de 128, simétrico; activaciones en bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantización GPTQ del checkpoint meta-llama/Llama-3.1-70B-Instruct (revisión `1605565b47bb9346c5515c34102e054115b4f98b`). La arquitectura subyacente es la de Llama 3.1 (transformer decoder-only con atención por grupos y RoPE), aunque la model card no detalla la configuración interna. La cuantización se aplicó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, con los siguientes ajustes GPTQ: `actorder: static`, `block_size: 128`, `dampening_frac: 0.01`, observer `memoryless_minmax`. Los pesos se guardan como enteros de 8 bits con estrategia de grupo (tamaño 128) y simetría; las activaciones no se cuantizan (A16), y la capa `lm_head` queda excluida de la cuantización.

El conjunto de calibración fue C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraídas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. No se realizó ningún entrenamiento adicional ni ajuste fino: se trata exclusivamente de una transformación de pesos. La model card incluye la receta exacta (`recipe.yaml`) y metadatos de construcción (`agent30_build.json`), además de un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Instruct de Llama 3.1.
- Instrucciones multi-turno y seguimiento de formato (chat template de Llama 3.1).
- Capacidades de código y matemáticas propias del modelo base (no verificadas específicamente en esta cuantización).
- Soporte de tool calling y function calling heredado del modelo base (no documentado en la model card de esta cuantización).
- Capacidades multilingües del modelo base (no documentadas para esta cuantización).
- Uso previsto específico: predicción de respuestas a encuestas y estimación de efectos de tratamiento en estudios de simulación social.
- No se documentan modos especiales (thinking, visión, audio) en esta model card.

## Casos de uso

- Simulación social e investigación de encuestas: el modelo se construyó para medir el efecto de la cuantización en tareas de predicción de respuestas a encuestas; se usaría como sustituto del modelo bf16 en experimentos controlados para comparar el desplazamiento de comportamiento.
- Predicción de efectos de tratamiento: en estudios que simulan respuestas contrafactuales de agentes LLM, este checkpoint permite ejecutar el mismo pipeline con pesos de 8 bits y contrastar resultados frente al modelo bf16.
- Evaluación de robustez de la cuantización: sirve como referencia GPTQ W8A16 dentro de un banco de pruebas con RTN y AWQ a 8 y 4 bits, permitiendo aislar el impacto del método de cuantización.
- Servicio de inferencia con vLLM: la model card confirma carga y generación con vLLM 0.25.0 usando el kernel Marlin, por lo que puede desplegarse como endpoint compatible con la API de vLLM.
- Generación de texto general en inglés: al mantener las activaciones en bfloat16 y una degradación de perplejidad de solo +0,10 % en WikiText-2, es utilizable para tareas de generación estándar cuando se prioriza reducir el espacio de pesos frente al bf16.
- Reproducibilidad de experimentos: la inclusión de `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y `ckpt_sha` permite replicar la construcción del checkpoint y verificar su integridad en entornos de investigación.

## Benchmarks y rendimiento

La model card solo publica perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Perplejidad de tokens | Incremento |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Este modelo (GPTQ W8A16) | 3,781 | +0,10 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 73,7 GB, lo que da una referencia del espacio en disco de los pesos cuantizados; la VRAM necesaria para inferencia será del mismo orden más el overhead de activaciones y caché KV en bfloat16.
- GPU recomendadas: la model card indica que el estudio se ejecutó en dos máquinas NVIDIA GB10 con paralelismo de pipeline (PP=2, Ray), lo que sugiere que el checkpoint no cabe cómodamente en una sola GPU de gama consumer.
- GPU consumer: no se documenta que quepa en una sola RTX 4090 (24 GB) ni en GPUs con menos VRAM; el tamaño de pesos lo hace inviable sin paralelismo o particionado.
- Opciones de despliegue: vLLM (verificado con la versión 0.25.0 y kernel Marlin). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W8A16) | 19,75 B (según safetensors) | No disponible | GPTQ 8 bits weight-only | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-70B-Instruct (bf16) | 70 B (nominal) | No disponible en la información | Ninguna (bf16) | Llama 3.1 Community | Hugging Face |
| Otras cuantizaciones GPTQ/AWQ del mismo base | No disponible | No disponible | GPTQ/AWQ 8 y 4 bits | Llama 3.1 Community | No disponible |

La model card menciona que el estudio compara RTN, GPTQ y AWQ a 8 y 4 bits, pero no proporciona enlaces ni identificadores de esos checkpoints alternativos.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigación: el autor declara que no está afinado ni evaluado para usos distintos de la simulación social.
- Discrepancia en el recuento de parámetros: el nombre indica 70B pero los safetensors suman 19,75 B; conviene verificar la integridad y el mapeo de pesos antes de usarlo en producción.
- Idiomas soportados no documentados; la calibración se hizo solo con C4 en inglés, lo que puede sesgar el comportamiento en otros idiomas.
- Riesgo de alucinación inherente al modelo base, no mitigado ni evaluado en esta cuantización.
- La cuantización introduce una degradación pequeña pero medible (+0,10 % de perplejidad en WikiText-2); el impacto en tareas específicas no se cuantifica en la model card.
- Licencia Llama 3.1 Community: el uso comercial está sujeto a los términos de Meta, incluida la política de uso aceptable; es necesario revisar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- Solo se ha verificado el funcionamiento con vLLM 0.25.0 y kernel Marlin; otros backends no están garantizados.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Dataset de calibración C4: https://huggingface.co/datasets/allenai/c4
