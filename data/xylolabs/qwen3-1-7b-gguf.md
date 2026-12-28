# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es un repositorio de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario Xylolabs y pensado para su ejecución con llama.cpp. Cubre un rango de 18 variantes de cuantización, desde IQ1_S (0,53 GB) hasta Q8_0 (1,83 GB), lo que permite desplegar un modelo conversacional de 2.031.739.904 parámetros de pesos en hardware muy limitado, incluidos equipos de escritorio sin GPU dedicada.

El modelo base Qwen3-1.7B es un transformer denso de 1,7 mil millones de parámetros de la familia Qwen3, distribuido bajo licencia Apache 2.0. El valor de este repositorio no está en el modelo en sí, sino en el trabajo de cuantización: la matriz de importancia y las métricas de divergencia KL y coincidencia top-1 frente a la referencia BF16 permiten elegir el compromiso exacto entre tamaño en disco y fidelidad de la salida, algo poco habitual en repositorios GGUF de terceros.

Es relevante ahora porque la cuantización de un modelo de esta escala por debajo de 1,3 GB (Q4_K_M) o incluso 0,55 GB (IQ1_M) habilita inferencia local en portátiles, Raspberry Pi y contenedores con límites estrictos de memoria, manteniendo licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-1.7B; no se detalla en la model card) |
| Parametros totales | 2.031.739.904 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; se menciona un ejemplo de 32K de contexto para Q8_0 en 8 GB de VRAM |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, IQ4_XS, IQ4_NL, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Se limita a indicar que se trata de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) de Qwen/Qwen3-1.7B, revisión `70d244cc`, para llama.cpp. El pipeline declarado es text-generation con etiqueta conversational.

La innovación técnica destacable está en el proceso de cuantización: se ha generado una matriz de importancia (`Qwen3-1.7B-imat.imatrix`) y, en el archivo BENCHMARKS.md, se publican métricas de fidelidad frente a una referencia BF16 en GGUF sobre WikiText-2 y prosa reservada. Las métricas son divergencia KL media y acuerdo top-1 de token. Estas cifras permiten cuantificar la degradación de cada variante en lugar de estimarla cualitativamente. No se indica en la información disponible qué método de entrenamiento (RLHF, DPO u otro) se aplicó al modelo base.

## Capacidades

- Generación de texto conversacional en formato GGUF para llama.cpp.
- Compatible con la familia de cuantizaciones GGUF estándar de llama.cpp (IQ/Q_K/Q8_0).
- Uso mediante `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`.
- Etiquetas think: la model card del repositorio no menciona el soporte de etiquetas think del modelo base; no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil: con Q4_K_M (1,28 GB), el modelo se ejecuta íntegramente en CPU o en una GPU integrada, ofreciendo un asistente de chat sin envío de datos a un servidor externo y con licencia Apache 2.0 para uso comercial.
- Despliegue en dispositivos de borde: IQ2_XS (0,73 GB) o IQ3_XXS (0,77 GB) permiten ejecutar el modelo en dispositivos con menos de 1 GB de RAM disponible, como Raspberry Pi o contenedores con cuotas estrictas de memoria.
- Generación de texto en pipelines de CI: la variante Q8_0 (1,83 GB) o Q6_K (1,67 GB) caben en un runner de CI con GPU de 8 GB y pueden generar documentación, resúmenes o mensajes de commit en tareas automatizadas.
- Clasificación y extracción de información en lote: las métricas KL y top-1 publicadas permiten elegir una cuantización como IQ4_NL (89,92% de acuerdo top-1, 1,05 GB) para tareas donde la fidelidad estricta no es crítica, reduciendo coste de memoria.
- Evaluación comparativa de cuantizaciones: el propio repositorio sirve como caso de estudio para investigadores que quieran reproducir el efecto de la cuantización imatrix sobre la divergencia KL en WikiText-2 y prosa reservada.
- Prototipado de aplicaciones con modelos pequeños en memoria: Q4_K_S (1,24 GB) mantiene un 93,61% de acuerdo top-1 en WikiText-2, adecuado para iterar rápido en prototipos de generación de texto sin provisionar GPUs grandes.
- Motor de respuestas en un sistema embebido con modelo único residente: Q3_K_M (1,07 GB) con 91,19% de acuerdo top-1 en WikiText-2 permite mantener el modelo cargado permanentemente en memoria en un dispositivo de 2 GB de RAM.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de cuantización frente a la referencia BF16 en GGUF. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Reservado KL | Reservado top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,53 | 5,579801 | 16,60% | 4,565877 | 13,69% |
| IQ1_M | 0,55 | 4,290259 | 25,65% | 3,537273 | 22,33% |
| IQ2_XXS | 0,59 | 2,082249 | 46,18% | 2,159967 | 38,11% |
| IQ2_M | 0,69 | 1,675870 | 50,03% | 1,684570 | 45,58% |
| IQ2_XS | 0,73 | 1,211903 | 57,13% | 1,431797 | 50,81% |
| IQ3_XXS | 0,77 | 0,683079 | 66,78% | 0,771114 | 62,95% |
| IQ2_S | 0,79 | 0,565553 | 69,68% | 0,632508 | 66,50% |
| Q2_K | 0,80 | 0,210992 | 79,14% | 0,248185 | 78,32% |
| IQ3_S | 1,00 | 0,166770 | 82,63% | 0,191182 | 81,63% |
| IQ4_XS | 1,01 | 0,056804 | 89,56% | 0,063983 | 88,19% |
| IQ3_M | 1,03 | 0,050524 | 89,50% | 0,057846 | 89,01% |
| IQ4_NL | 1,05 | 0,045515 | 89,92% | 0,053780 | 89,41% |
| Q3_K_M | 1,07 | 0,041300 | 91,19% | 0,044145 | 90,71% |
| Q4_K_S | 1,24 | 0,019110 | 93,61% | 0,020613 | 93,25% |
| Q4_K_M | 1,28 | 0,016099 | 94,22% | 0,016674 | 94,12% |
| Q5_K_M | 1,47 | 0,006681 | 96,47% | 0,007372 | 96,17% |
| Q6_K | 1,67 | 0,004032 | 97,19% | 0,003863 | 97,22% |
| Q8_0 | 1,83 | 0,002564 | 97,74% | 0,002700 | 97,44% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más la caché KV. El rango va de 0,53 GB (IQ1_S) a 1,83 GB (Q8_0) de pesos.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. La model card indica que Q8_0 cabe en una GPU de 8 GB con un contexto de 32K.
- GPU de consumo: el modelo completo cabe en cualquier GPU con 2-4 GB de VRAM o en CPU pura mediante llama.cpp, dado que incluso Q8_0 (1,83 GB) es muy pequeño.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad GGUF, cualquier frontend que lo soporte. La model card cita `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | 2.031.739.904 pesos | no disponible (ejemplo 32K en 8 GB para Q8_0) | GGUF | Apache 2.0 | 18 variantes con métricas KL/top-1 públicas |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | safetensors, etc. | Apache 2.0 | Referencia BF16 en GGUF citada por el autor |
| Alternativas de 1-2B en GGUF | no disponible | no disponible | GGUF | varias | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS) muestran divergencias KL muy altas (5,58 y 2,08 en WikiText-2) y acuerdos top-1 por debajo del 50%, lo que se traduce en degradación seria de la calidad de generación. No se recomiendan para uso en producción sin evaluación propia.
- Riesgo de alucinación propio de un modelo de 1,7B parámetros; la información disponible no incluye evaluación de tareas que permita acotarlo.
- Idiomas soportados no documentados en la model card del repositorio.
- Se han reemplazado archivos en el repositorio el 2026-12-26 y el 2026-12-27 (por ejemplo, Q2_K e IQ4_XS con mejora de KL de 0,616 a 0,230 y de 0,081 a 0,060). Las descargas anteriores a esas fechas pueden contener cuantizaciones peores.
- Licencia Apache 2.0 en el repositorio; el modelo base Qwen3-1.7B también declara Apache 2.0 en la información disponible, por lo que el uso comercial parece permitido, pero conviene verificar la licencia del modelo base original.
- El repositorio pesa 18,1 GB por acumular las 18 variantes; descargar el conjunto completo no es necesario.
- No se publican benchmarks de tarea; las métricas disponibles solo miden fidelidad respecto al BF16, no capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de importancia: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF/blob/main/Qwen3-1.7B-imat.imatrix
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF/blob/main/BENCHMARKS.md
