# Xylolabs/Nemotron-3-Nano-4B-NVFP4

## Resumen
Nemotron-3-Nano-4B-NVFP4 es una cuantización en NVFP4 (4 bits en punto flotante) de NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de lenguaje pequeño desarrollado por NVIDIA y comprimido a partir de NVIDIA-Nemotron-Nano-9B-v2 mediante el framework Nemotron Elastic. La versión cuantizada corre a cargo de Xylolabs y está pensada para servir el modelo en vLLM sobre hardware NVIDIA con soporte de FP4.

El modelo emplea una arquitectura híbrida `nemotron_h` que combina capas de atención, capas Mamba (SSM) y convoluciones, con un enfoque unificado para tareas de razonamiento y no razonamiento: genera una traza de razonamiento antes de la respuesta final, controlable mediante *system prompt*. El repo ocupa 4,1 GB frente a los 7,95 GB del BF16 original, manteniendo en BF16 las capas de atención y Mamba 11, 12, 16, 17, 23, 24, 31 y 32, todas las convoluciones, los embeddings y `lm_head`.

Es relevante ahora porque demuestra que una cuantización a 4 bits específica para hardware Blackwell/Hopper apenas degrada la perplejidad respecto al BF16 (18,3 frente a 18,0 en WikiText-2 servido en H200) y reduce el peso a la mitad, facilitando el despliegue en GPUs con menos memoria. Con datos de corte de septiembre de 2024 y apenas 69 descargas, se trata de una publicación muy reciente (diciembre de 2026) orientada a primeros usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h`: atención + Mamba (SSM) + convoluciones; modelo base comprimido con Nemotron Elastic |
| Parametros totales | Nominalmente 4B según el nombre del modelo base; recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 con modelopt_fp4); repo etiquetado también como 8-bit; capas de atención y Mamba 11, 12, 16, 17, 23, 24, 31 y 32, convoluciones, embeddings y `lm_head` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (transformers, custom_code); 4,09 GB/4,1 GB |

## Arquitectura y entrenamiento
El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 se entrena desde cero por NVIDIA y se comprime a partir de NVIDIA-Nemotron-Nano-9B-v2 con el framework Nemotron Elastic (arXiv:2511.16664). La arquitectura híbrida `nemotron_h` (documentada en el informe técnico Nemotron-H, arXiv:2504.03624) alterna capas de atención con capas Mamba y convoluciones, lo que reduce el coste de memoria de la caché KV frente a un transformer puro. El modelo está diseñado como un SLM unificado para tareas de razonamiento y no razonamiento, con la posibilidad de activar o desactivar la traza de razonamiento vía *system prompt*.

La cuantización de Xylolabs mantiene en BF16 las capas de atención y Mamba de los bloques 11, 12, 16, 17, 23, 24, 31 y 32, todas las convoluciones, los embeddings y `lm_head`, y pasa el resto de pesos a NVFP4. Se ofrecen dos variantes de activación: W4A16 (pesos en FP4, activaciones en 16 bits) y W4A4 (pesos y activaciones en FP4). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el corte de datos de preentrenamiento es septiembre de 2024.

## Capacidades
- Generación de texto conversacional en formato multi-turno.
- Razonamiento controlable: genera una traza de razonamiento antes de responder, desactivable mediante *system prompt* (con ligera pérdida de precisión en prompts difíciles).
- Adecuado para tareas de razonamiento y no razonamiento en un único modelo unificado.
- Despliegue en vLLM con `--quantization modelopt_fp4` y `--trust-remote-code`.
- Compatible con endpoints en formato OpenAI (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de *tool calling*, agentes, visión, audio ni multilingüismo explícito.

## Casos de uso
- Servicio conversacional en producción con vLLM: el modelo se sirve con `--quantization modelopt_fp4 --max-num-seqs 64`, ocupando 4,09 GB en lugar de 7,95 GB, lo que libera memoria para más secuencias concurrentes o para una GPU más pequeña.
- Razonamiento con control de coste: en prompts simples se desactiva la traza de razonamiento para reducir latencia y tokens generados; en prompts complejos se activa para mejorar la precisión final.
- Despliegue en DGX Spark: el autor valida la variante W4A4 en NVIDIA DGX Spark con perplejidad cercana al BF16 (18,6 frente a 18,0 en WikiText-2), útil para entornos de desarrollo con hardware compacto.
- Evaluación de cuantizaciones en pipelines internos: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con divergencia KL y acuerdo top-1 frente a BF16, lo que permite comparar variantes antes de fijar una configuración de producción.
- Chat en formato OpenAI: la etiqueta `endpoints_compatible` permite integrar el modelo en clientes que esperan la API de OpenAI sin cambiar el código de la aplicación.
- Sustitución de un modelo BF16 en H200: al servir el NVFP4 en H200 se obtiene perplejidad 18,3 en WikiText-2 y 35,2 en *held-out* frente a 18,0 y 35,0 del BF16, con la mitad de tamaño de pesos.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (divergencia KL y acuerdo top-1 frente a BF16 en 80 ventanas WikiText-2, 39 de chat y 40 *held-out* de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,09 GB | 0,01069 | 0,01228 | 0,01463 | 0,01253 | 94,39 % | 6/7 |
| Xylolabs NVFP4 (W4A4) | 4,09 GB | 0,03469 | 0,03355 | 0,04125 | 0,03650 | 90,17 % | 6/7 |

Perplejidad servida en vLLM:

| Configuracion | Redondeo | WikiText-2 | Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 en NVIDIA H200 | solo pesos | 18,3 | 35,2 |
| BF16 en NVIDIA H200 | - | 18,0 | 35,0 |
| Xylolabs NVFP4 en NVIDIA DGX Spark | pesos y activaciones | 18,6 | 36,1 |
| BF16 en NVIDIA DGX Spark | - | 18,0 | 35,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: pesos en 4,09 GB; el autor indica que el comando de ejemplo arranca en vLLM 0.35.0 sobre una NVIDIA H200 y que el valor por defecto de 1.024 secuencias de vLLM no cabe en GPUs más pequeñas porque cada secuencia paralela necesita su propio bloque de caché Mamba. Por eso el ejemplo usa `--max-num-seqs 64`.
- GPU recomendadas: NVIDIA H200 (validada por el autor) y NVIDIA DGX Spark (validada para W4A4); el soporte de FP4 depende de hardware con esa capacidad (Hopper/Blackwell).
- GPU de consumo: no hay datos de validación en RTX 4090 u otras GPU de consumo; no disponible.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --trust-remote-code`; transformers con `custom_code`; llama.cpp, Ollama y TGI no se mencionan como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B-NVFP4 | ~4B (nominal) | No disponible | NVIDIA Nemotron Open Model License | Hugging Face, vLLM | Perplejidad WikiText-2 18,3 (H200) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B (nominal) | No disponible | NVIDIA Nemotron Open Model License | Hugging Face | Perplejidad WikiText-2 18,0 (H200); 7,95 GB |
| NVIDIA-Nemotron-Nano-9B-v2 (modelo padre) | 9B (nominal) | No disponible | NVIDIA Nemotron Open Model License | Hugging Face | No disponible en la información proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos con corte en septiembre de 2024, puede carecer de conocimiento posterior a esa fecha.
- Riesgo de alucinación: no cuantificado; como cualquier SLM de ~4B, es esperable un riesgo apreciable en preguntas factuales.
- Idiomas soportados: no disponibles; no se garantiza un soporte multilingüe explícito.
- Licencia: NVIDIA Nemotron Open Model License, con enlace a los términos de empresa de NVIDIA; conviene revisar las restricciones de uso comercial antes de desplegar.
- En producción: requiere GPUs con soporte NVFP4 (validado en H200 y DGX Spark); en GPUs de consumo no hay datos de funcionamiento. El valor por defecto de 1.024 secuencias de vLLM no cabe en GPUs pequeñas por la caché Mamba, por lo que hay que limitar `--max-num-seqs`.
- La variante W4A4 duplica el error de cuantización respecto a W4A16 (KL medio 0,03650 frente a 0,01253) y reduce el acuerdo top-1 al 90,17 %.
- El modelo base requiere `trust_remote_code` y vLLM 0.35.0 o superior para el ejemplo del autor.
- 69 descargas y 0 *likes* en el momento de la consulta: es una publicación muy reciente y poco validada por la comunidad.

## Enlaces
- [Hugging Face: Xylolabs/Nemotron-3-Nano-4B-NVFP4](https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4)
- [Modelo base: nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)
- [Licencia NVIDIA Nemotron Open Model License](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4/blob/main/accuracy-by-size.csv)
- [NOTICE](https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-NVFP4/blob/main/NOTICE)
- [Nemotron Elastic (arXiv:2511.16664)](https://arxiv.org/abs/2511.16664)
- [Nemotron-H tech report (arXiv:2504.03624)](https://arxiv.org/abs/2504.03624)
- [arXiv:2512.20856](https://arxiv.org/abs/2512.20856)
- [arXiv:2512.20848](https://arxiv.org/abs/2512.20848)
- [arXiv:2412.02595](https://arxiv.org/abs/2412.02595)
- [Colección de datasets de preentrenamiento de Nemotron](https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets)
- [Colección de datasets de post-entrenamiento v3 de Nemotron](https://huggingface.co/collections/nvidia/nemotron-post-training-v3)
- [NVIDIA Nemotron Developer Page](https://developer.nvidia.com/nemotron)
- [Discord de NVIDIA AI Developer](https://discord.gg/9xpKQtVvrk)
- [Repo de Xylolabs (tensix-bfp-gptq)](https://github.com/XylolabsInc/tensix-bfp-gptq)
