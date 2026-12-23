# stealth-model/Qwen4

## Resumen

Qwen4-35B-A3B es el primer modelo de la familia Qwen 4 cuyos pesos se publican abiertamente. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que permite ejecutarlo en equipos de consumo con GPU de 8 GB y 32 GB de RAM del sistema. Fue publicado por Alibaba el 4 de diciembre de 2026 bajo licencia Apache 2.0, y esta ficha corresponde a la redistribucion en formato GGUF que hace Stealth Models (stealth-model/Qwen4), que incluye cuantizaciones para llama.cpp, un proyector multimodal y una tabla de n-gramas de 20.000 millones de entradas para decodificacion especulativa.

El modelo destaca por su contexto nativo de 1 millon de tokens, soporte de entrada de imagen y video, y cuatro niveles de esfuerzo de razonamiento (xhigh, high, low y off). Su relevancia actual radica en que ofrece capacidades de razonamiento y vision cercanas a modelos mucho mayores con un coste de inferencia muy reducido gracias a la activacion dispersa de expertos y a la decodificacion especulativa asistida por tabla n-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35B (metadatos del Hub: 176.943.899.520 pesos totales en el repo) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (y mmproj en Q4_K, Q5_K, Q6_K, Q8_0, F16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (la model card indica Apache 2.0 para el modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture-of-Experts: de los 35.000 millones de parametros totales solo 3.000 millones se activan por token, lo que permite mantener la mayor parte del modelo en RAM del sistema y obtener velocidades de inferencia practicas en hardware modesto. El modelo incluye una tabla de n-gramas de 20.000 millones de entradas (11,5 GB, o 21,8 GB en Q8_K_XL) que llama.cpp lee bajo demanda desde el SSD, sin ocupar VRAM ni apenas RAM. Esa tabla actua como mecanismo de decodificacion especulativa.

El modelo soporta nativamente 1 millon de tokens de contexto y entrada multimodal de imagen y video mediante un proyector separado (mmproj). Dispone de cuatro niveles de esfuerzo de razonamiento seleccionables (xhigh, high, low, off), con etiquetas think en la generacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con niveles de esfuerzo configurables (xhigh, high, low, off).
- Procesamiento de codigo y matematicas (inferido de la categoria de modelo y del benchmark de razonamiento, sin datos especificos).
- Vision: entrada de imagenes y video mediante el proyector multimodal (mmproj).
- Contexto largo de 1 millon de tokens nativo.
- Razonamiento visual y trabajo con imagenes de alta resolucion.
- No se indica soporte explicito de tool calling ni de function calling en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: con una GPU de 8 a 16 GB y 32 GB de RAM se puede ejecutar la cuantizacion Q4_K_XL (24,7 GB en memoria) y obtener respuestas de un modelo de 35B con calidad cercana al original, gracias a la activacion de solo 3B parametros por token.
- Analisis de documentos extensos: el contexto de 1 millon de tokens permite procesar libros completos, bases de codigo o expedientes legales en una sola pasada sin troceado.
- Descripcion y analisis de video e imagenes: el proyector mmproj (de 0,46 a 0,90 GB segun cuantizacion) permite tareas de vision por computador conversacionales en local.
- Asistentes de razonamiento con coste controlado: los niveles de esfuerzo permiten ajustar la profundidad de razonamiento al presupuesto de latencia, usando "off" para respuestas rapidas y "xhigh" para problemas complejos.
- Investigacion con modelos abiertos: al ser el primer Qwen 4 con pesos abiertos y licencia Apache 2.0, es adecuado para experimentacion academica y fine-tuning sobre arquitecturas MoE.
- Despliegue en Mac y hardware de escritorio: las cuantizaciones IQ3_XXS (17,2 GB) e IQ4_XS (20,5 GB) caben en Mac de 24 a 36 GB, permitiendo uso offline sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B | Qwen3.6-35B-A3B | Qwen3.8-27B |
|---|---|---|---|
| StealthMark (v1.10.3) | 46,8 | 17,6 | 47,2 |
| General Intelligence | 43,5 | no disponible | no disponible |
| Visual Intelligence | 54,8 | no disponible | no disponible |

Datos de divergencia KL media frente a BF16 (menor es mejor, mediciones de Unsloth sobre 11 conjuntos de texto): IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017. Por debajo de IQ3_XXS la perdida crece rapidamente: Q2_K_XL 0,096 e IQ1_S 0,301.

## Requisitos de hardware

- 8 a 16 GB de GPU con 32 GB de RAM: Q4_K_XL (24,7 GB en memoria, 36,2 GB de descarga).
- GPU de 24 GB (RTX 3090, 4090, RX 7900 XTX): IQ4_XS (20,5 GB en memoria, 32,0 GB de descarga).
- GPU de 32 GB (RTX 5090): Q5_K_XL (27,8 GB en memoria, 43,2 GB de descarga).
- 48 GB de VRAM o mas: Q8_K_XL (40,5 GB en memoria, 62,3 GB de descarga).
- Mac de 24 GB: IQ3_XXS (17,2 GB en memoria, 28,7 GB de descarga).
- Mac de 32 o 36 GB: IQ4_XS.
- Mac de 48 GB: Q5_K_XL.
- Mac de 64 GB o mas, AMD Strix Halo, NVIDIA DGX Spark: Q8_K_XL.
- La tabla de n-gramas (11,5 GB, o 21,8 GB en Q8_K_XL) no ocupa VRAM ni apenas RAM porque se lee bajo demanda desde el SSD.
- Despliegue con llama.cpp (soporte de Qwen 4 anadido en el PR #33626 del 3 de diciembre de 2026); se recomienda una build de esa fecha o posterior. Ejemplo con GPU de 16 GB, 32 GB de RAM y contexto de 128k usando `-ngl all --n-cpu-moe 23`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | StealthMark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) | 1M | 46,8 | Apache 2.0 / qwen-community-1.0 | Pesos abiertos (GGUF) |
| Qwen3.6-35B-A3B | 35B (3B activos) | no disponible | 17,6 | no disponible | Pesos abiertos |
| Qwen3.8-27B | 27B | no disponible | 47,2 | no disponible | Pesos abiertos |

## Limitaciones y advertencias

- La cuantizacion a 4 bits (Q4_K_XL) conserva el razonamiento pero degrada el detalle visual; por debajo de IQ3_XXS la perdida de calidad aumenta de forma acusada (KL 0,096 en Q2_K_XL, 0,301 en IQ1_S).
- La licencia declarada en el repo es qwen-community-1.0, mientras que la model card menciona Apache 2.0 para el modelo base; conviene verificar las condiciones exactas antes de uso comercial.
- Riesgo de alucinacion: no se han publicado tasas especificas; como cualquier LLM, requiere verificacion en tareas factuales.
- Idiomas soportados no documentados en la informacion disponible.
- Soporte de tool calling y function calling no confirmado.
- El uso de la tabla n-gramas requiere un SSD con lectura aleatoria razonable; en discos lentos la decodificacion especulativa puede degradarse.
- La cuantizacion IQ3_XXS de este repo es de Unsloth, distinta de la IQ3_XXS de ISTA-DASLab probada en los benchmarks de Stealth Models (mismo nombre, archivo distinto).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Benchmark StealthMark: https://stealthmark.ai/
- Pagina del modelo en Stealth Models: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Comparativa Qwen3.8-27B vs Qwen4-35B-A3B: https://stealthmodels.com/compare/qwen3.8-27b-vs-qwen4-35b-a3b
- Analisis de cuantizaciones: https://stealthmodels.com/quantized/qwen4-35b-a3b
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Cuantizacion IQ3_XXS de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Sitio de Stealth Models: https://stealthmodels.com
