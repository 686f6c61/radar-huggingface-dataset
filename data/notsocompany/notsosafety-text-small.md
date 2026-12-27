# NotSoCompany/notsosafety-text-small

## Resumen

NotSoSafety text, small (`v0.12-preview`) es un encoder multilingüe de moderación de contenido y censura de texto desarrollado por NotSoCompany. Está construido sobre `jhu-clsp/mmBERT-small` (140,5 millones de parámetros totales, 42 millones sin contar los embeddings, ventana de contexto de 8.192 tokens y 1.833 idiomas preentrenados) y se obtiene por destilación de `NotSoCompany/notsosafety-text-base`. Resuelve la clasificación multi-etiqueta de contenido inseguro con 19 etiquetas y la censura en una sola pasada en 17 idiomas.

Su relevancia radica en la relación entre rendimiento y coste: alcanza 0,8795 de AUROC medio en 10 suites de evaluación (57.796 filas) y se sitúa en el puesto 3 de 11 modelos comparados, por delante de guardarraíles generativos de 0,6B a 8B parámetros como Qwen3Guard-Gen-8B (0,8606) o Llama-Guard-3-1B (0,8204), ejecutándose a 8,19 ms p50 en CPU con 2 hilos y sin VRAM de GPU.

La versión `v0.12-preview` añade endurecimiento frente a falsos positivos en jerga idiomática, videojuegos e insultos leves, reduciendo la tasa de falsos positivos estrictos de NotSoSafety Bench: Text v2.0 del 2,00 % al 0,78 %. Se distribuye con pesos ONNX en fp32, fp16 e int8, además de safetensors, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo mmBERT (base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.515.622 (140,5 M); 42 M sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX fp32, fp16 e int8 (weight-only 8-bit); safetensors en precisión completa |
| Idiomas soportados | 17: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi |
| Licencia | Apache-2.0 (encoder base MIT) |
| Formato de pesos | ONNX (`fp32`, `fp16`, `int8`), safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/mmBERT-small`, un encoder multilingüe preentrenado sobre 1.833 idiomas con 8.192 tokens de contexto. Sobre esa base se añade una cabeza de clasificación multi-etiqueta de 19 etiquetas de moderación y una cabeza de spans (`span_head/`, con dropout 0,25) para censura neuronal de 11 tipos en una sola pasada. El modelo se destila desde `NotSoCompany/notsosafety-text-base` (`v0.12-preview`), conservando el 98,6 % del AP de validación del modelo base (0,7787 frente a 0,7895 sobre 39.349 filas reservadas).

El entrenamiento es de sala limpia: 901.135 filas empaquetadas procedentes de 27 corpus con licencia comercial limpia y datos sintéticos de primera parte, sin envíos de usuarios en producción ni solapamiento con los conjuntos de evaluación. Incluye 2.964 filas benignas auditadas por doble profesor (deportes, videojuegos, expresiones idiomáticas e insultos leves) que explican la mejora en falsos positivos. Los datos de la versión base están publicados en `NotSoCompany/notsosafety-dataset-text`. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de contenido inseguro con 19 etiquetas (moderación de texto).
- Censura neuronal de 11 tipos de spans en 17 idiomas en una sola pasada, con 0,0 de deriva en la puntuación de moderación.
- Detección de spam y estafas (0,9854 AUROC), con buen rendimiento en renders OCR de estafas (0,9241 AUROC).
- Detección de inyecciones de prompt (0,9149 AUROC).
- Salvaguarda de contenido dirigido a menores: 0,9809 AUROC y 0,8542 AP en la etiqueta `text/subject/minor`.
- Clasificación calibrada con niveles de umbral configurables (`strict`, `relaxed`).
- Operación en CPU con latencia inferior a 9 ms p50 por mensaje.
- No dispone de generación de texto, razonamiento generativo, tool calling ni capacidades de visión o audio: es un clasificador puro.

## Casos de uso

- Moderación de chats en tiempo real: con 8,19 ms p50 en CPU y 120,2 escaneos por segundo con 2 hilos, el modelo puede filtrar cada mensaje de un chat de alta concurrencia sin GPU ni colas perceptibles para el usuario.
- Salvaguarda de contenido para menores en plataformas educativas o sociales: la etiqueta `text/subject/minor` alcanza 0,9809 AUROC y 0,8542 AP, lo que permite priorizar revisiones humanas en mensajes dirigidos a menores.
- Censura automática en 17 idiomas: la cabeza `span_head/` permite enmascarar insultos y términos ofensivos en una sola pasada con 0,7651 F1 medio en 11 tipos, integrándose en pipelines de prepublicación de comentarios.
- Detección de estafas y spam en foros o marketplaces: 0,9854 AUROC en Spam/Scam y 0,9241 en renders OCR de estafas permiten bloquear anuncios fraudulentos incluso cuando el texto proviene de imágenes.
- Defensa frente a inyecciones de prompt: con 0,9149 AUROC en prompt injections, puede colocarse como filtro previo en aplicaciones de LLM para descartar entradas maliciosas antes de llamar al modelo generativo.
- Moderación multilingüe en infraestructura sin GPU: al ejecutarse en CPU con 1,12 GiB de RAM (1,09 GiB con censura activada), encaja en contenedores de borde o entornos on-premise con presupuesto de memoria limitado.
- Filtrado de conjuntos de datos de entrenamiento: la ventana de 8.192 tokens y el procesado en 17 idiomas facilitan la limpieza a gran escala de corpus antes de entrenar otros modelos.
- Clasificación con umbral configurable en flujos editoriales: los modos `strict` y `relaxed` (71,50 % / 0,78 % y 68,42 % / 0,72 % de recall/FPR en NotSoSafety Bench v2.0) permiten ajustar el equilibrio entre cobertura y falsas alarmas según el caso.

## Benchmarks y rendimiento

Resultados sobre 10 suites de evaluación reservadas (57.796 filas); el modelo ocupa el puesto 3 de 11 con 0,8795 AUROC medio y 0,8600 AP medio.

| Benchmark | Resultado |
|---|---|
| AUROC medio (10 suites) | 0,8795 (#3 de 11) |
| AP medio (10 suites) | 0,8600 |
| Spam/Scam | 0,9854 AUROC (#1 de 11) |
| NotSoSafety Bench: Text v1.0 | 0,9732 AUROC; 900/900 de recall en inseguro |
| ToxicChat | 0,9361 AUROC |
| OCR scam renders | 0,9241 AUROC |
| Prompt Injections | 0,9149 AUROC |
| XSTest | 0,8893 AUROC |
| NotSoSafety Bench: Text v2.0 (strict) | 71,50 % recall / 0,78 % FPR (3.000 filas, 17 idiomas) |
| NotSoSafety Bench: Text v2.0 (relaxed) | 68,42 % recall / 0,72 % FPR |
| Censura 11 tipos (span_head) | 0,7651 F1; 0,7701 F1 en challenge-108; 0,0 de deriva de moderación |
| Retención de AP frente al base | 98,6 % (0,7787 vs 0,7895 en 39.349 filas) |

Comparación frente a otros modelos del informe de evaluación:

| Modelo | AUROC medio |
|---|---|
| NotSoSafety text, small | 0,8795 |
| Qwen/Qwen3Guard-Gen-8B | 0,8606 |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | 0,8394 |
| Qwen/Qwen3Guard-Gen-0.6B | 0,8348 |
| Llama-Guard-3-1B | 0,8204 |
| ShieldGemma-2B | 0,7721 |
| Baselines encoder | 0,5852 – 0,6523 |

Paridad numérica de los artefactos ONNX frente a PyTorch y latencia:

| Artefacto | Tamano | Paridad vs PyTorch (`max_abs`) | CPU int8 p50 (2 hilos) |
|---|---:|---:|---:|
| `notsosafety-text-small.fp32.onnx` | 536,6 MiB (562,7 MB) | 2,9e-6 | No disponible |
| `notsosafety-text-small.fp16.onnx` | 268,8 MiB (281,8 MB) | 2,6e-3 | No disponible |
| `notsosafety-text-small.int8.onnx` | 417,2 MiB (437,5 MB) | 6,6e-3 (media) | 8,19 ms (120,2 scans/s) |
| `notsosafety-text-small-censor.int8.onnx` | 417,3 MiB (437,6 MB) | probs 1,2e-6, spans 8,2e-5 (fp32) | 8,33 ms (116,7 scans/s) |

## Requisitos de hardware

- No requiere VRAM de GPU: la variante ONNX int8 funciona íntegramente en CPU con 1,12 GiB de RAM (1,09 GiB con censura activada) y 2 hilos.
- Latencia de 8,19 ms p50 (120,2 escaneos por segundo) en modo moderación y 8,33 ms p50 (116,7 escaneos por segundo) con censura activada.
- Cabe en cualquier GPU de consumo, incluso en tarjetas de gama baja, al ser un modelo de 140,5 M parámetros; no se han publicado cifras de VRAM específicas para GPU.
- El despliegue documentado es mediante ONNX Runtime con el cargador propio `NotSoSafetyTextOnnx` (`onnx`, variante `int8`, parámetro `intra_threads`).
- No se documentan soportes oficiales para vLLM, llama.cpp, Ollama o TGI en la información disponible; trátese como modelo de clasificación, no generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | AUROC medio | Licencia | Notas |
|---|---|---|---|---|---|
| NotSoSafety text, small | 140,5 M | Encoder clasificador multi-etiqueta | 0,8795 | Apache-2.0 | 17 idiomas, censura en una pasada, 8,19 ms p50 en CPU |
| Qwen/Qwen3Guard-Gen-8B | 8 B | Generativo guardrail | 0,8606 | No disponible en la información | Latencia y coste de inferencia muy superiores |
| Qwen/Qwen3Guard-Gen-0.6B | 0,6 B | Generativo guardrail | 0,8348 | No disponible en la información | Menor tamaño generativo, requiere GPU o CPU lenta |
| Llama-Guard-3-1B | 1 B | Generativo guardrail | 0,8204 | No disponible en la información | Sin censura por spans documentada |
| ShieldGemma-2B | 2 B | Generativo guardrail | 0,7721 | No disponible en la información | Peor AUROC medio del grupo |
| Llama-Guard-3-1B | 1 B | Generativo guardrail | 0,8204 | No disponible en la información | — |

Frente a los baselines de encoder (0,5852 a 0,6523 AUROC), el modelo prácticamente duplica el rendimiento medio.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos: la tasa de FPR estricta en NotSoSafety Bench v2.0 es del 0,78 % y el recall estricto del 71,50 %, lo que implica que cerca de un 28,5 % de contenido inseguro del benchmark no se detecta en modo estricto.
- El modelo solo cubre 17 idiomas; para el resto de los 1.833 idiomas preentrenados por mmBERT no hay garantías de rendimiento publicadas.
- Es un clasificador: no genera explicaciones, no razona y no admite tool calling; requiere una capa de orquestación externa para flujos agénticos.
- La versión `v0.12-preview` es una vista previa: los umbrales y las cabezas pueden cambiar entre versiones (`v0.10`, `v0.11`, `v0.12`).
- La etiqueta `ocr` sugiere soporte para texto procedente de OCR, pero la información disponible no detalla el preprocesado de imágenes.
- La cabeza de censura tiene un F1 de 0,7651 en 11 tipos, inferior al rendimiento de la clasificación de moderación; conviene validar el enmascarado en el idioma concreto de destino.
- Licencia Apache-2.0 para pesos, cargador y umbrales de NotSoCompany, con encoder base MIT; se debe distribuir el aviso de `NOTICE` en redistribuciones.
- No se han publicado análisis de sesgos por idioma, género o edad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-text-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo del que se destila: https://huggingface.co/NotSoCompany/notsosafety-text-base
- Dataset de entrenamiento de la versión base: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-text
- Benchmark de comparación de 11 modelos: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-text
- Informe de evaluación: https://huggingface.co/NotSoCompany/notsosafety-text-small/blob/main/eval_report.json
- Contacto de retirada y opt-out: optout@notsocompany.com
