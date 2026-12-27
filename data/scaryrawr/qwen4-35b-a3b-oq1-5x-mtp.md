# scaryrawr/Qwen4-35B-A3B-oQ1.5x-mtp

## Resumen

Qwen4-35B-A3B-oQ1.5x-mtp es una cuantización experimental para Apple Silicon del modelo multimodal Qwen4-35B-A3B de Qwen, distribuida por el usuario scaryrawr en Hugging Face. Se trata de un checkpoint convertido con omlx, un fork de oMLX que introduce decodificadores trellis (`t1` y `t1p5`) para pesos por debajo de 2 bits, e incorpora una tabla n-gram de 20,48 mil millones de entradas y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El modelo base es un MoE de 35B parámetros con aproximadamente 3B activos por token, y esta variante conserva capacidades de image-text-to-text (el vision tower está retenido). El checkpoint ocupa 21,90 GiB en disco (23,5 GB) y el autor reporta un pico de memoria MLX de 11,68 GiB con la tabla n-gram en SSD y MTP activado, lo que permite ejecutarlo en Macs con memoria unificada moderada.

Su relevancia actual es doble: por un lado, explora cuantizaciones sub-2-bit mediante trellis coding sobre expertos enrutados; por otro, demuestra un esquema de decodificación especulativa con un draft head de 0,86B parámetros y una tasa de aceptación del 83% en texto. Es, sin embargo, un checkpoint experimental con requisitos de runtime muy concretos y una fidelidad moderada frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con vision tower y cabeza MTP; cuantizacion trellis oQ |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje; 20,480B corresponden a la tabla n-gram) |
| Parametros activos | 3B (segun el nombre A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Trellis 1/1,5/2 bits con row scale; affine 6 bits grupo 64; trellis 6 bits; affine 8 bits grupos 64 y 128; BF16; n-gram affine 4 bits grupo 32 |
| Idiomas soportados | No disponibles (el modelo base Qwen4-35B-A3B; el autor evaluo "multilingual text" en la medicion de fidelidad) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen4-35B-A3B, un Mixture of Experts de 35B parámetros totales del que esta variante cuantizada retiene el backbone lingüístico completo con 35,038B parámetros lógicos, la torre de visión con 0,447B y una cabeza MTP de 0,859B (76 tensores). La cuantización trellis se apoya en los trabajos QTIP (arXiv:2406.11235) y FITQ, y en los experimentos sub-2-bit inspirados en JANGHT.

Los expertos enrutados ocupan 1,62 bits por peso de media, repartidos en 10 capas con códigos de 1 bit, 13 con 1,5 bits y 17 con 2 bits, con un presupuesto repartido por capas de forma que las más sensibles reciben más bytes. El codificador sub-2-bit usa una búsqueda de 128 estados y reescala cada matriz de expertos enrutados para restaurar su norma original. La tabla n-gram (20,48B entradas) usa cuantización affine de 4 bits con grupos de 32 y puede leerse bajo demanda desde SSD (SSD N-gram Offload) o mantenerse en memoria unificada. La cabeza MTP proviene de una conversión oQ6h del mismo Qwen4, con expertos enrutados a 6 bits y proyecciones densas a 8 bits.

El promedio total del checkpoint es de 3,310 bits por peso, o 2,358 excluyendo la tabla n-gram. No se detalla en la información disponible el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto multimodal (pipeline image-text-to-text): admite entradas de imagen y texto, con la torre de visión retenida en el checkpoint.
- Generacion autoregresiva con decodificacion especulativa mediante cabeza MTP opcional (Lightning MTP en oMLX).
- Mejora de inferencia mediante una tabla n-gram grande que puede consultarse desde SSD o cargarse en memoria unificada.
- Comportamiento MoE: 35B parámetros con aproximadamente 3B activos por token.
- Evaluado por el autor en dominios de codigo fuente, documentacion y texto multilingüe (conjunto de validacion de 33 secuencias de 256 tokens).
- Soporte de codigo y razonamiento solo con fidelidad moderada (ver sección de benchmarks): el propio autor advierte probar en la carga de trabajo antes de depender de él para código o razonamiento.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, audio o razonamiento multi-paso especificas.

## Casos de uso

- **Inferencia local en Mac con memoria unificada limitada**: con la tabla n-gram en SSD y MTP activado, el pico medido fue de 11,68 GiB en MLX, lo que permite cargar un MoE de 35B en un M4 Max o equivalente de 64/128 GB sin agotar la RAM.
- **Prototipado de cuantizaciones sub-2-bit**: como referencia viva de un esquema trellis con planner por capas, sirve para investigar el compromiso entre bits por peso y KL frente al BF16.
- **Decodificacion especulativa con draft head**: la cabeza MTP integrada con 83% de aceptación y 149,8 tok/s en SSD permite experimentar con técnicas de speculative decoding en MLX.
- **Evaluación de fidelidad KL y top-1 agreement**: su reporte (`oq_imatrix_report.json`) y sus métricas KL (0,37347 de media) permiten auditar el coste real de una cuantización agresiva antes de adoptarla.
- **Generación de texto corto en local con latencia controlable**: en pruebas de 47–2.056 tokens de prompt y 128 tokens de salida, produjo 114,9–153,7 tok/s según almacenamiento de n-gram y MTP, útil para asistentes locales de respuesta breve.
- **Benchmarking comparativo entre variantes (oQ1.5x frente a oQ1.5e)**: las métricas KL y de aceptación permiten elegir la variante compacta más adecuada en un pipeline de investigación de código y documentación.

## Benchmarks y rendimiento

**Fidelidad frente a Qwen4 BF16** (33 secuencias retenidas de 256 tokens, teacher forcing con MTP off, 8.448 posiciones):

| Backbone | KL media ↓ | KL mediana ↓ | KL percentil 95 ↓ | Acuerdo top-1 ↑ |
|---|---:|---:|---:|---:|
| oQ1.5x | 0,37347 | 0,13002 | 1,47970 | 78,46% |
| oQ1.5e | 1,15588 | 0,58879 | 4,13832 | 63,15% |

**Generación de texto en Apple M4 Max (128 GB)** (una petición a la vez, MLX 0.33.0, 8 prompts de 47–2.056 tokens, 128 tokens codiciosos por prompt, reutilización de prefijo desactivada):

| Almacenamiento n-gram | MTP off | MTP on | Aceptación del draft | Pico de memoria MLX con MTP |
|---|---:|---:|---:|---:|
| Memoria unificada | 120,6 tok/s | 153,7 tok/s | 83,1% | 23,60 GiB |
| SSD | 114,9 tok/s | 149,8 tok/s | 82,9% | 11,68 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: pesos en disco de 21,90 GiB; pico de memoria MLX medido de 11,68 GiB con la tabla n-gram en SSD y MTP activado; 23,60 GiB si la tabla se mantiene en memoria unificada.
- **GPU recomendadas**: optimizado para Apple Silicon (medido en M4 Max con 128 GB). No se documenta soporte para GPU NVIDIA ni CUDA.
- **GPU de consumo**: cabe en Macs con memoria unificada moderada (el autor recomienda margen adicional para macOS, contextos largos, imágenes y peticiones concurrentes); no se indica compatibilidad con GPUs consumer NVIDIA.
- **Despliegue**: exclusivamente mediante el fork de oMLX del autor (requiere los decodificadores `t1` y `t1p5`); no funciona con oMLX upstream v0.8.9 ni con loaders MLX estándar.
- **Latencia y throughput**: 114,9–153,7 tok/s en M4 Max según almacenamiento de n-gram y MTP; 149,8 tok/s con MTP on y tabla en SSD; 153,7 tok/s con tabla en memoria.
- **Ajustes recomendados**: activar SSD N-gram Offload para leer la tabla de 11,92 GiB bajo demanda y activar Lightning MTP para decodificación especulativa (el draft head está incluido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B (3B activos, MoE) | No disponible | Referencia de fidelidad (KL = 0) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-oQ1.5x-mtp | 56,823B logicos (35,038B LLM + 20,480B n-gram) | No disponible | KL media 0,37347, top-1 78,46% | Apache 2.0 | Hugging Face (scaryrawr) |
| Qwen4-35B-A3B-oQ1.5e | No disponible en detalle | No disponible | KL media 1,15588, top-1 63,15% | Apache 2.0 | Hugging Face (scaryrawr, reportado por el autor) |

Únicamente se dispone de comparación cuantitativa frente a la variante oQ1.5e del mismo autor; no hay datos publicados frente a otros modelos de la misma categoría en la informacion disponible.

## Limitaciones y advertencias

- **Checkpoint experimental**: requiere un fork concreto de oMLX; los decodificadores trellis `t1` y `t1p5` no están en oMLX v0.8.9 ni en MLX estándar.
- **Fidelidad reducida**: el propio autor advierte de que "cambia aproximadamente una de cada cinco predicciones top" y recomienda probar en la carga de trabajo antes de depender de él para código o razonamiento.
- **Solo Apple Silicon**: no hay soporte documentado para GPU NVIDIA ni otros runtimes (vLLM, llama.cpp, TGI, Ollama).
- **Coste de la tabla n-gram**: 11,92 GiB adicionales en disco y opcionalmente en memoria unificada; debe activarse SSD N-gram Offload para evitar picos de 23,60 GiB.
- **Pruebas limitadas**: las mediciones no cubrieron visión, calidad en contexto largo ni muestreo; solo texto corto y codicioso.
- **Licencia**: Apache 2.0 en el modelo base y derivado; se recomienda revisar LICENSE del repo.
- **Sin datos de benchmarks de tareas**: no hay MMLU, HumanEval ni GSM8K publicados para esta conversión, por lo que el rendimiento real en tareas está sin verificar.
- **Sesgos**: no se documentan sesgos específicos del modelo base ni de la versión cuantizada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/scaryrawr/Qwen4-35B-A3B-oQ1.5x-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork oMLX del autor: https://github.com/scaryrawr/omlx/tree/e50a5cdfda091d401afbe3779ce188e3400def5b
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio del autor omlx: https://github.com/scaryrawr/omlx
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Repositorio JANGHT: https://github.com/jjang-ai/jangq
- Informe de calibración: ./oq_imatrix_report.json (en el repositorio del modelo)
- Licencia: ./LICENSE (en el repositorio del modelo)
