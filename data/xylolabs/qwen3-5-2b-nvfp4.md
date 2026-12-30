# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Xylolabs/Qwen3.5-2B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo multimodal Qwen3.5-2B de Qwen, realizada por Xylolabs con OBS/GPTQ en grupos de 16 pesos y empaquetada para su despliegue en vLLM mediante el formato ModelOpt. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y es un checkpoint cuantizado del que se conservan en BF16 los pesos de visión y el proyector multimodal.

Su relevancia práctica reside en la reducción de memoria: los pesos ocupan 2,6 GB (frente al checkpoint BF16 original) y, junto con la caché para un contexto de 32K (0,4 GB), permiten planificar el servicio en una GPU de 8 GB. El autor publica métricas de fidelidad cuantizada (divergencia KL media de 0,03165 y acuerdo top-1 del 91,18 % frente a BF16 sobre 512 tokens) y un comando directo de servicio con `--quantization modelopt_fp4`.

La ficha describe el modelo empaquetado y su uso con vLLM; los detalles de arquitectura y entrenamiento del modelo original remiten a la model card de upstream Qwen3.5-2B, disponible como enlace.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible (el recuento no está verificado; no se infieren pesos ni VRAM a partir de él) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (valor usado en el comando de servicio de vLLM) |
| Tipos de cuantización | NVFP4 W4A16 con grupos de 16 pesos, cuantizado con OBS/GPTQ (ModelOpt); pesos de visión y proyector en BF16; el archivo redondea solo los pesos y no incluye escalas de activación |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de la revisión fijada del modelo base) |
| Formato de pesos | safetensors (biblioteca transformers, compatible con vLLM `modelopt_fp4`) |

## Arquitectura y entrenamiento

El checkpoint corresponde a la revisión `15852e8c1636` de Qwen/Qwen3.5-2B, un modelo multimodal de la familia Qwen3.5 que acepta texto e imagen como entrada. No se proporciona en la información disponible el número de capas, dimensión de embeddings, cabezas de atención ni la composición del dataset de entrenamiento original. Sí se especifica la técnica de cuantización: OBS/GPTQ con granularidad de grupo de 16 pesos, en formato NVFP4 W4A16 de ModelOpt.

La cuantización mantiene en BF16 los pesos de la torre de visión y el proyector, y solo reduce a 4 bits los pesos del resto de la red. La versión publicada el 2026-12-22 sustituye `model.safetensors`: las capas que vLLM fusiona comparten una única escala y los archivos no contienen escalas de activación, lo que evita degradaciones adicionales por cuantización de activaciones (el propio autor reporta que con activaciones de 4 bits la perplejidad sube de 20,1/25,1 a 21,5/27,3 en DGX Spark). No se publica información sobre fases de RLHF, DPO o entrenamiento adicional específico de esta cuantización.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text).
- Conversación: compatible con formatos conversacionales (`conversational`).
- Razonamiento y generación de código: heredados del modelo base Qwen3.5-2B; no se detallan métricas específicas en la información disponible.
- Multilingüismo: no disponible.
- Tool calling y agentes: no especificado explícitamente en la información disponible; el autor indica que se puede servir en vLLM para integrarlo en agentes de programación.
- Despliegue eficiente: cuantización de 4 bits diseñada para ejecutarse en GPUs de gama media y en NVIDIA DGX Spark con vLLM.

## Casos de uso

- Servicio multimodal en GPU de 8 GB: desplegar el modelo con vLLM (`--quantization modelopt_fp4 --max-model-len 32768`) para tareas de imagen y texto en equipos con memoria limitada, aprovechando los 2,6 GB de pesos y 0,4 GB de caché de contexto.
- Prototipado de agentes de programación: la tarjeta incluye una instrucción pensada para que un agente de código ejecute el despliegue en vLLM, útil en entornos de desarrollo automatizados.
- Análisis de documentos con imágenes: procesar páginas escaneadas o capturas acompañadas de preguntas en conversaciones multi-turno dentro de la ventana de 32K tokens.
- Evaluación de fidelidad de cuantizaciones: el autor publica KL y acuerdo top-1 frente a BF16; el checkpoint sirve como referencia para estudios de compresión y comparativas entre formatos.
- Investigación en inferencia sobre hardware NVIDIA de consumo y estaciones compactas (DGX Spark), donde el formato NVFP4 reduce el consumo de memoria sin cambiar el resto del pipeline.
- Generación de descripciones y preguntas y respuestas sobre imágenes en aplicaciones de bajo coste, como clasificación asistida o accesibilidad.
- Integración en pipelines de CI/CD de modelos: el formato ModelOpt y la compatibilidad con vLLM facilitan pruebas de regresión de calidad tras cambios en la cuantización (por ejemplo, el cambio de escalas de capas fusionadas de diciembre de 2026).

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas por el autor (divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 retenidas de 512 tokens, con las escalas de pesos que aplica vLLM):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Retenidas KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,57 GB | 0,02650 | 0,03332 | 0,03512 | 0,03165 | 91,18 % |

Perplejidad en servicio con vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad retenidas |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 20,1 | 25,1 |
| BF16, NVIDIA H200 | - | 19,2 | 24,2 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 20,1 | 25,1 |
| BF16, NVIDIA DGX Spark | - | 19,3 | 24,2 |

Con activaciones de 4 bits además de pesos de 4 bits, la perplejidad en DGX Spark fue de 21,5 y 27,3 en lugar de 20,1 y 25,1. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: pesos 2,6 GB y caché de contexto de 32K de 0,4 GB; el autor recomienda planificar una GPU de 8 GB incluyendo los búferes de vLLM.
- GPU recomendadas en los ejemplos del autor: NVIDIA H200 (unidad única) y NVIDIA DGX Spark.
- GPU de consumo: no se detallan modelos concretos compatibles; el requisito declarado de 8 GB permite GPUs de gama media con 8 GB de memoria, siempre que el backend vLLM soporte `modelopt_fp4`.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4 --max-model-len 32768`; la tarjeta no menciona soporte de llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponible.
- Fecha de creación: 2026-12-08; última actualización: 2026-12-28.

## Comparativa con modelos similares

| Modelo | Tipo | Memoria de pesos | Contexto | Licencia | Servido |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | NVIDIA NVFP4 W4A16, ModelOpt | 2,57–2,6 GB | 32 768 (en el comando de ejemplo) | Apache 2.0 | vLLM `modelopt_fp4` |
| Qwen/Qwen3.5-2B | BF16 (modelo base) | No disponible | No disponible | Apache 2.0 | vLLM estándar |
| Otras cuantizaciones de Qwen3.5-2B | No disponible en la información | No disponible | No disponible | Apache 2.0 | No disponible |

Comparativa de rendimiento frente a alternatives: los únicos datos publicados son frente a BF16 del propio modelo base (perplejidad 20,1/25,1 frente a 19,2/24,2 y 19,3/24,2 según hardware, KL media 0,03165, top-1 91,18 %). No hay datos comparativos con modelos de otros autores en la información disponible.

## Limitaciones y advertencias

- Verifique que utiliza la revisión del 2026-12-22 o posterior: los `model.safetensors` anteriores tienen escalas distintas y no son compatibles con la lógica de fusión de capas de vLLM; hay que volver a descargar si los archivos son antiguos.
- La cuantización a 4 bits introduce degradación medible: la perplejidad sube alrededor de 0,9–1,0 puntos respecto a BF16 y el acuerdo top-1 con la referencia es del 91,18 %, lo que implica diferencias de generación en aproximadamente 1 de cada 11 tokens en los conjuntos evaluados.
- Los archivos solo redondean pesos y no incluyen escalas de activación; no deben usarse añadiendo cuantización de activaciones sin volver a validar, ya que el propio autor reporta un empeoramiento de perplejidad (21,5/27,3 frente a 20,1/25,1).
- Soporte limitado de backends: solo se documenta vLLM con `modelopt_fp4`; la disponibilidad en llama.cpp, Ollama u otros entornos no está garantizada.
- Idiomas, sesgos, riesgos de alucinación y restricciones de uso de los datos originales no están descritos en la información disponible; los derechos y la licencia provienen de la revisión fijada de upstream Apache 2.0.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño total ni la VRAM a partir de él.
- El modelo se publica sin likes ni verificaciones externas en el momento de la consulta; solo se confían las métricas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica de KL media: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/resolve/main/accuracy-top1-dark.png
