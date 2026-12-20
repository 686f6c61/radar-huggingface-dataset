# Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF

## Resumen

NumaroQ-GGUF es una reedición cuantizada en formato GGUF del modelo Mistral 5 Nano (95B-A7B) en su variante Preview, publicada por Numaro a partir del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token, lo que permite ejecutar un modelo de escala 95B con un coste computacional cercano al de un 7B denso.

La relevancia de esta publicación reside en la cuantización propietaria NumaroQ, que según los datos del autor mejora la perplejidad frente a cuantizaciones IQ2_XXS de terceros (como las de Unsloth) manteniendo un tamaño de 26,71 GB, y en el soporte de offload híbrido GPU+RAM que permite ejecutar el modelo en GPUs de consumo de 12-16 GB dejando solo 3,46 GB de pesos no-MoE en VRAM.

El objetivo del proyecto es ofrecer GGUF estándar, sin kernels personalizados ni forks de motor, compatible directamente con `llama.cpp`, LM Studio y cualquier runner GGUF, lo que simplifica su despliegue en entornos locales y de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; modelo base Mistral 5 Nano 95B-A7B Preview |
| Parametros totales | 95.192.439.439 |
| Parametros activos | A7B (aproximadamente 7B activos por token) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | NumaroQ-IQ2_XXS (26,71 GB) y NumaroQ-IQ1_M (23,94 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 5 Nano 95B-A7B Preview, un transformer con arquitectura de mezcla de expertos (MoE) de 95,19B parámetros totales y aproximadamente 7B activos por token. La nomenclatura A7B indica el número de parámetros activos, lo que reduce el coste de inferencia por token respecto a un modelo denso de tamaño equivalente. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta publicación es la cuantización NumaroQ aplicada sobre los pesos del modelo base, con cuantizaciones IQ2_XXS e IQ1_M generadas con imatrix. Según los datos del autor, la cuantización NumaroQ-IQ2_XXS alcanza una perplejidad en WikiText-2 de 7,1677 ± 0,1800 frente a 7,6951 ± 0,1946 de la IQ2_XXS de Unsloth, y reduce la brecha de perplejidad en código OOD frente a la referencia 4-bit cerrada al 68,2% (frente al 0,0% de Unsloth). Los pesos GGUF son estándar y no requieren kernels personalizados.

## Capacidades

- Generación de texto conversacional (el modelo está etiquetado como `conversational`).
- Razonamiento y generación de código, según se desprende de las métricas de perplejidad en código OOD reportadas por el autor.
- Ejecución en llama.cpp con soporte de flash attention (`-fa on`) y offload selectivo de expertos a CPU.
- Compatible con endpoints estándar de GGUF (`endpoints_compatible`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling y modo agente: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con la cuantización IQ2_XXS (26,71 GB) y offload híbrido de expertos a RAM del sistema, el modelo puede ejecutarse en GPUs de 12-16 GB manteniendo solo 3,46 GB de pesos no-MoE en VRAM, lo que permite usar un modelo de 95B en equipos domésticos.
- Servidor de chat con llama-server: el ejemplo de arranque con `llama-server -ngl 999 -fa on -c 8192` y parámetros de muestreo `--temp 0.6 --top-p 0.95 --min-p 0.05` indica un uso directo como servidor de conversación con contexto de 8192 tokens.
- Despliegue en Apple Silicon: con memoria unificada de 32 GB o más, el formato GGUF estándar permite ejecutar el modelo vía Metal en Macs de gama alta.
- Despliegue en GPUs AMD: compatible con Vulkan y ROCm en RDNA 3, RDNA 4 y CDNA mediante llama.cpp.
- Evaluación comparativa de cuantizaciones: el modelo sirve como referencia para medir el impacto de NumaroQ frente a cuantizaciones de terceros en perplejidad y throughput, con datos publicados de WikiText-2 y código OOD.
- Integración en LM Studio y runners GGUF: al no requerir kernels personalizados, puede cargarse directamente en LM Studio o cualquier runner compatible con GGUF para prototipado rápido.
- Uso en entornos con VRAM limitada y RAM abundante: el offload selectivo de bloques de expertos (`-ot "blk\.(...)\.ffn_(up|down)_exps=CPU"`) permite ajustar qué capas residen en CPU, útil en estaciones de trabajo con 12-16 GB de VRAM y 64 GB o más de RAM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Release | Tamano | WikiText-2 PPL (↓) | OOD Code PPL (↓) | Brecha OOD Code vs 4-bit cerrado | Prompt Eval (pp256) | Offload hibrido (tg64, ≤15 GiB VRAM) |
|---|---:|---:|---:|---:|---:|---:|
| MXFP4 oficial (referencia 4-bit) | 51,37 GB | 6,0091 ± 0,1455 | 2,0342 ± 0,0473 | 100% | 720,8 t/s | — |
| Unsloth UD-IQ2_XXS | 26,76 GB | 7,6951 ± 0,1946 | 2,3025 ± 0,0571 | 0,0% | 814,5 t/s | 1,20 t/s |
| NumaroQ-IQ2_XXS (recomendado) | 26,71 GB | 7,1677 ± 0,1800 | 2,1196 ± 0,0506 | 68,2% | 941,3 t/s | 3,25 t/s |
| NumaroQ-IQ1_M (compacto) | 23,94 GB | 8,8777 ± 0,2321 | 2,1785 ± 0,0522 | 46,2% | 537,3 t/s | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 26,71 GB para IQ2_XXS con offload completo; 23,94 GB para IQ1_M; con offload híbrido solo 3,46 GB de pesos no-MoE deben residir en GPU y los expertos enrutados se transmiten desde la RAM del sistema.
- GPU recomendadas: offload completo en tarjetas de 32 GB o más (por ejemplo, A100 40/80 GB, H100, RTX 5090, RTX 4090 de 24 GB no alcanza para offload completo pero sí para híbrido). En GPUs de 8-24 GB se usa offload híbrido GPU + RAM.
- GPU de consumo: sí cabe en RTX 4090 (24 GB) y GPUs de 12-16 GB mediante offload híbrido con RAM del sistema; en Apple Silicon con memoria unificada de 32 GB o más vía Metal.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y cualquier runner compatible con GGUF; también soporta CUDA (NVIDIA), Vulkan/ROCm (AMD RDNA 3, RDNA 4, CDNA) y Metal (Apple Silicon).
- Latencia y throughput: prompt eval de 941,3 t/s en pp256 para IQ2_XXS (frente a 814,5 t/s de Unsloth IQ2_XXS y 720,8 t/s de la referencia MXFP4); en offload híbrido con tg64 y ≤15 GiB de VRAM, 3,25 t/s para IQ2_XXS frente a 1,20 t/s de Unsloth.
- Recomendación de parámetros de ejecución: `-ngl 999 -fa on -c 8192 --temp 0.6 --top-p 0.95 --min-p 0.05`; para GPUs de 12-16 GB con offload a RAM, añadir `-ot "blk\.(19|20|22|23|24|25|27|28|29|30|32|33|34|36|37)\.ffn_(up|down)_exps=CPU"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NumaroQ-IQ2_XXS (este) | 95,19B totales / ~7B activos | no disponible | 7,1677 ± 0,1800 | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face (3.580 descargas) |
| Unsloth UD-IQ2_XXS | 95,19B totales / ~7B activos | no disponible | 7,6951 ± 0,1946 | heredada del modelo base | GGUF en Hugging Face |
| MXFP4 oficial (referencia 4-bit) | 95,19B totales / ~7B activos | no disponible | 6,0091 ± 0,1455 | mistral-5-ecosystem-open-weight-license | pesos oficiales del modelo base |

La comparativa se limita a las cuantizaciones del mismo modelo base publicadas en la model card; no se dispone de datos de modelos de otros autores con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantización IQ2_XXS e IQ1_M introduce pérdida de precisión: la perplejidad en WikiText-2 pasa de 6,0091 (referencia 4-bit) a 7,1677 (IQ2_XXS) y 8,8777 (IQ1_M), y la brecha en código OOD frente a 4-bit cerrado es del 68,2% y 46,2% respectivamente.
- La licencia es `mistral-5-ecosystem-open-weight-license` (etiqueta "other"), por lo que las condiciones de uso comercial deben consultarse en el enlace de licencia del modelo base antes de desplegar en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación en la documentación proporcionada.
- El modelo es una variante Preview del modelo base, lo que implica que puede haber cambios en versiones posteriores.
- El offload híbrido reduce drásticamente el throughput de generación (3,25 t/s en tg64 con ≤15 GiB de VRAM), por lo que no es adecuado para cargas de producción con requisitos de baja latencia.
- La longitud de contexto no está documentada; el ejemplo de arranque usa 8192 tokens, pero no se confirma el máximo soportado.
- El repositorio tiene 50,7 GB y solo 1 like y 3.580 descargas en el momento de la consulta; la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE
- Sitio del autor: https://numaro.tech
