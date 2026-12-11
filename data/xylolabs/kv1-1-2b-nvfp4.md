# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo base klein-ml/KV1-1.2B, publicada por Xylolabs. El modelo original es un transformer de 1.170.340.608 parámetros (aproximadamente 1,2 mil millones) orientado a generación de texto conversacional, construido sobre la arquitectura LFM2 (según la etiqueta `lfm2` de Hugging Face). Xylolabs aplica una cuantización de pesos y activaciones a FP4 mediante ModelOpt, reduciendo el checkpoint a 0,851 GB frente al peso completo en BF16.

La relevancia de esta ficha radica en que demuestra la viabilidad de la cuantización NVFP4 en modelos pequeños: el checkpoint corre en vLLM 0.34.0 sobre hardware Hopper con el kernel `HummingNvFp4LinearKernel`, aunque la aceleración nativa W4A4 requiere NVIDIA Blackwell. El modelo conserva coherencia de texto en pruebas greedy limitadas y mantiene una divergencia baja respecto al BF16 original en métricas de KL.

El modelo se distribuye con licencia "other" heredada de la revisión upstream fijada, sin idiomas declarados explícitamente. Es un artefacto técnico pensado para despliegue en producción con vLLM y para evaluar el impacto de la cuantización FP4 en modelos de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, segun tag `lfm2`) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), grupos de 16 pesos, escalas globales FP4 compartidas en proyecciones fusionadas por vLLM |
| Idiomas soportados | No disponible |
| Licencia | other (heredada de la revision upstream) |
| Formato de pesos | safetensors (cuantizado ModelOpt NVFP4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base KV1-1.2B emplea la arquitectura LFM2, un diseño de transformer compacto orientado a generación de texto conversacional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la model card proporcionada. El checkpoint cuantizado conserva la estructura del modelo original y solo modifica la representación numérica de los pesos.

La innovación técnica principal de esta versión es la cuantización NVFP4 con Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos. Las proyecciones fusionadas por vLLM comparten sus escalas globales FP4, lo que permite un GEMM weight-only FP4 con activaciones BF16 en Hopper mediante `HummingNvFp4LinearKernel`. La aceleración nativa W4A4 requiere NVIDIA Blackwell. El build se realizó sobre la revisión `56695c436711cd6af059b84aa9d63cf0cc80866c` del modelo upstream.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`.
- Razonamiento y generación de texto general: validado con prompts greedy en la model card (coherencia de texto en dos prompts, con 8 y 0 tokens coincidentes antes de divergir del BF16).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de inferencia gestionada.
- Despliegue en vLLM: soporte explícito mediante `--quantization modelopt_fp4`.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de bajo coste en producción: el checkpoint de 0,851 GB permite servir un modelo conversacional de 1,2B parámetros con requisitos de VRAM reducidos, adecuado para entornos con GPUs de gama media o múltiples instancias por nodo.
- Evaluación de cuantización FP4: útil para investigadores que quieran medir el impacto de NVFP4 frente a BF16 y GGUF Q4_K_M en tareas de generación, usando las métricas de KL y top-1 agreement publicadas.
- Chatbots de atención al cliente: al ser un modelo conversacional pequeño, puede gestionar diálogos multi-turno en entornos con latencia estricta, aunque la ventana de contexto efectiva debe validarse (el ejemplo usa 1024 tokens).
- Prototipado rápido en vLLM: el comando `vllm serve` documentado permite levantar el modelo en minutos para pruebas de integración en pipelines de aplicaciones.
- Inferencia en hardware Blackwell: para aprovechar la aceleración nativa W4A4, el modelo es candidato a despliegues en GPUs de nueva generación con throughput optimizado.
- Benchmarking de kernels de cuantización: sirve como caso de prueba para comparar `HummingNvFp4LinearKernel` frente a alternativas como llama.cpp Q4_K_M en modelos pequeños.
- Educación y experimentación: su tamaño reducido y su licencia permisiva (a validar) lo hacen adecuado para entornos docentes y pruebas de concepto.

## Benchmarks y rendimiento

| Quant | Size | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 0.851 GB | 0.032148 | 90.55% | 0.030247 | 91.93% | 0.035745 | 90.17% | 0.032713 | 20/33 |
| Xylolabs NVFP4-W4A4 | 0.851 GB | 0.104894 | 83.11% | 0.076077 | 86.94% | 0.107665 | 83.61% | 0.096212 | 21/33 |

El auto-KL completo en GPU con BF16 reportado es de 0.000000 en wiki, chat y held-out. La comparación con llama.cpp Q4_K_M indica 21/33 respuestas greedy correctas con un KL medio de 0.041715, frente a 20/33 y 0.032713 del NVFP4-W4A16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB para los pesos NVFP4, más overhead de activaciones y KV cache (dependiente de la longitud de contexto configurada).
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración nativa W4A4.
- Cabe en GPU consumer: sí, en GPUs con al menos 2-4 GB de VRAM efectiva (por ejemplo, RTX 3060, RTX 4060, RTX 4090), siempre que el soporte de NVFP4 esté disponible en el runtime.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; transformers con `custom_code`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el modelo generó texto coherente en dos prompts greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-NVFP4 | 1,17B | No disponible | NVFP4 (W4A16/W4A4) | other | Hugging Face |
| klein-ml/KV1-1.2B (base) | 1,17B | No disponible | BF16 | other | Hugging Face |
| llama.cpp Q4_K_M (referencia) | Depende del modelo | No disponible | Q4_K_M | Segun modelo | llama.cpp |

La comparación directa con otros modelos de 1,2B no está disponible en la información proporcionada. La referencia más cercana es el modelo base BF16 y la cuantización Q4_K_M de llama.cpp usada en las métricas de la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos.
- Riesgo de alucinación: no cuantificado; el modelo es pequeño (1,2B) y puede generar contenido incorrecto con mayor frecuencia que modelos mayores.
- Limitaciones de contexto: la longitud de contexto no está declarada; el ejemplo de despliegue usa 1024 tokens, lo que sugiere una ventana efectiva limitada.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Licencia: "other", heredada de la revisión upstream; es necesario revisar los términos exactos antes de uso comercial.
- Divergencia respecto a BF16: en pruebas greedy, los tokens coincidentes antes de divergir fueron 8 y 0, lo que indica que la cuantización puede alterar respuestas en generación libre.
- Aceleración W4A4: requiere NVIDIA Blackwell; en Hopper solo se dispone de W4A16.
- Madurez: el modelo tiene 69 descargas y 0 likes, sin validación comunitaria amplia.
- Compatibilidad: el soporte se limita a vLLM 0.34.0 y transformers; otros runtimes no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Revisión upstream fijada: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Model card upstream: https://huggingface.co/klein-ml/KV1-1.2B/blob/56695c436711cd6af059b84aa9d63cf0cc80866c/README.md
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/BENCHMARKS.md
