# Xylolabs/Qwen3.6-35B-A3B-NVFP4

## Resumen
Qwen3.6-35B-A3B-NVFP4 es una cuantizacion de precisión mixta NVFP4 del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs el 13 de diciembre de 2026 (última actualización el 24 de diciembre de 2026). El modelo base pertenece a la familia Qwen3.6 y es un transformer MoE de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, orientado a tareas image-text-to-text (razonamiento multimodal y conversacional) mediante el pipeline `image-text-to-text` de Hugging Face.

La cuantizacion emplea `ModelOpt MIXED_PRECISION` con pesos W4A16 (NVFP4) para los expertos MoE enrutados y compartidos y para `lm_head`, proyecciones de atención en FP8, y mantiene en BF16 las capas de visión (`model.visual.*`), el módulo MTP nativo, los embeddings, los routers y las normalizaciones. El método de cuantizacion es OBS/GPTQ. El resultado es un checkpoint de 23,424 GB, frente al repositorio completo de 23,5 GB, con una degradación medida frente al modelo en BF16 de KL 0,026 en WikiText-2 y 92,57 % de acuerdo top-1.

El modelo resulta relevante para desarrolladores que quieren servir el Qwen3.6 MoE multimodal en GPUs de centro de datos con FP4 nativo (NVIDIA Blackwell/Hopper con soporte NVFP4) reduciendo el uso de memoria sin perder capacidad de visión ni el MTP para decodificación especulativa. La model card documenta un arranque en vLLM 0.35.0 sobre una única NVIDIA H200.

## Especificaciones tecnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6, tipo `qwen3_5_moe`), multimodal image-text-to-text, con módulo MTP nativo (`mtp.*`) |
| Parámetros totales | 35 B (según denominación del modelo base; no verificado de forma independiente) |
| Parámetros activos | 3 B (según denominación del modelo base; MoE) |
| Longitud de contexto | no disponible en la información proporcionada; la receta de arranque de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (W4A16) con `ModelOpt MIXED_PRECISION`; FP8 en proyecciones de atención; BF16 en visión, MTP, embeddings, routers y norms; método OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`; tag `8-bit`) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE multimodal de la familia Qwen3.6 (`qwen3_5_moe`), con parámetros totales del orden de 35 B y 3 B activos por token, e incluye un cabezal de visión (`model.visual.*`) y un módulo MTP nativo (`mtp.*`) para decodificación multi-token. Sobre este checkpoint, Xylolabs aplica cuantizacion OBS/GPTQ en precisión mixta: los expertos MoE enrutados y compartidos, junto con `lm_head`, se cuantizan a NVFP4 con activaciones en BF16 (W4A16); las proyecciones de atención pasan a FP8; y los componentes sensibles (visión, MTP, embeddings, routers y normas) permanecen en BF16. El checkpoint se cuantiza desde la revisión `345d467b117d1fd5eda9b879a5988de9ae5f47a7` del upstream.

No se documentan en la información proporcionada los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO). Tampoco se documenta el proceso de calibración de la cuantizacion más allá de la mención al método OBS/GPTQ y a las métricas frente a BF16.

## Capacidades
- Generación de texto y conversación multimodal (pipeline `image-text-to-text`,输入端 imagen y texto).
- Razonamiento multi-turno y conversacional, con ventana operativa configurable (la receta de vLLM usa 32 768 tokens).
- Soporte de visión a través de las capas `model.visual.*` mantenidas en BF16.
- Decodificación multi-token (MTP) nativa mediante el módulo `mtp.*`, que permanece en BF16.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline estándar de `transformers`.
- No se documenta tool calling, function calling, modo agente, capacidades de audio ni un thinking mode explícito en la información proporcionada.

## Casos de uso
- Servicio multimodal de preguntas y respuestas sobre documentos e imágenes: usando el pipeline `image-text-to-text` y una ventana de 32 768 tokens, el modelo puede procesar facturas, capturas de pantalla o figuras técnicas y responder preguntas conversacionales, con las capas de visión en BF16 para preservar calidad visual.
- Agente conversacional de atención al cliente con imágenes: el modelo mantiene conversaciones multi-turno condicionadas a imágenes del usuario, y su tamaño en memoria (23,4 GB) permite desplegarlo en una única GPU H200 con vLLM.
- Asistencia de análisis de imágenes industriales: clasificación y descripción guiada de imágenes de producto o defectos mediante prompts estructurados, aprovechando las métricas de fidelidad del checkpoint (0,026 de KL en WikiText-2, 92,57 % de acuerdo top-1 frente a BF16).
- Despliegue de alto rendimiento en GPU de centro de datos: el arranque documentado con `vllm serve` sobre H200 y `--max-num-seqs 64` permite atender cargas concurrentes con latencia reducida gracias a la cuantizacion NVFP4 y al MTP para decodificación especulativa.
- Evaluación comparativa de cuantizaciones NVFP4: el checkpoint incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, además de imágenes de KL y top-1 frente al tamaño del checkpoint, útiles para estudiar la relación tamaño/fidelidad frente a un baseline Q4_K_M de `llama.cpp` (0,83x).
- Integración en pipelines de `transformers 5.27.0`: los pesos safetensors y el tag `transformers` permiten cargar el modelo en scripts de evaluación o fine-tuning ligero sobre el modelo base cuantizado.

## Benchmarks y rendimiento
El autor publica una tabla de fidelidad de la cuantizacion frente al modelo en BF16, medida en NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16:

| Métrica | Valor NVFP4 (W4A16) |
|---|---:|
| Tamaño del checkpoint | 23,424 GB |
| WikiText-2 KL | 0,026132 |
| WikiText-2 top-1 | 92,57 % |
| Chat KL | 0,040305 |
| Chat top-1 | 93,74 % |
| Held-out KL | 0,043316 |
| Held-out top-1 | 92,65 % |
| Answer check | 40/40 |

Además, la card indica dos valores de perplejidad del modelo servido en H200: 9,4 en WikiText-2 (frente a 9,3 en BF16) y 12,6 en texto held-out (frente a 12,5 en BF16), y compara con un baseline `llama.cpp` `Q4_K_M` con un factor 0,83x. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Memoria de pesos: el checkpoint ocupa 23,424 GB en disco (repositorio de 23,5 GB), por lo que se requiere una GPU con al menos ~24 GB de VRAM para pesos, más lo necesario para KV cache y runtime de vLLM.
- GPU recomendadas: NVIDIA H200, que es la GPU en la que el autor documenta el arranque y las métricas; se requiere soporte de NVFP4 (Blackwell/Hopper con kernels compatibles) para la ruta FP4 nativa.
- GPU de consumo: no disponible en la información proporcionada; el checkpoint no está pensado para `llama.cpp` ni para GPUs sin soporte NVFP4.
- Despliegue: `vllm serve Xylolabs/Qwen3.6-35B-A3B-NVFP4 --max-model-len 32768 --max-num-seqs 64` con vLLM 0.35.0; la librería es `transformers` y el pipeline `image-text-to-text`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-NVFP4 | 35 B totales / 3 B activos | no disponible (receta: 32 768) | apache-2.0 | Hugging Face, vLLM | Cuantizacion NVFP4 W4A16 + FP8, visión y MTP en BF16, 23,4 GB |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35 B totales / 3 B activos | no disponible | apache-2.0 | Hugging Face | Modelo base sin cuantizar; perplejidad WikiText-2 9,3 |
| Baseline `llama.cpp` Q4_K_M | no disponible | no disponible | no disponible | no disponible | Referencia del autor: 0,83x frente al checkpoint NVFP4 |
| Otros checkpoints NVFP4 del mismo modelo base | no disponible | no disponible | no disponible | no disponible | Comparaciones externas referenciadas en `BENCHMARKS.md` |

## Limitaciones y advertencias
- La cuantizacion introduce degradación medible frente a BF16: KL 0,026 en WikiText-2, 0,040 en chat y 0,043 en held-out, con acuerdo top-1 del 92,57-93,74 %; aunque el answer check es 40/40 frente a 39/40 en BF16, no se garantiza paridad en todas las tareas.
- No hay datos sobre rendimiento en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se puede validar la capacidad de razonamiento, código o matemáticas del modelo a partir de la card.
- Los idiomas soportados no están documentados; no se puede garantizar cobertura multilingüe específica.
- El modelo requiere hardware con soporte NVFP4 (H200/Blackwell) y vLLM 0.35.0 o superior; no hay ruta documentada para GPUs de consumo ni para `llama.cpp`.
- No se documentan sesgos conocidos, riesgo específico de alucinación ni restricciones adicionales de licencia más allá de apache-2.0. La licencia apache-2.0 permite uso comercial con atribución.
- La cuantizacion mantiene en BF16 visión, MTP, embeddings, routers y normas, lo que limita la reducción de memoria adicional pero preserva calidad en esas componentes.
- No se ha verificado el recuento de parámetros (35 B / 3 B) de forma independiente; el propio repositorio advierte que el recuento de parámetros no está verificado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/NOTICE
