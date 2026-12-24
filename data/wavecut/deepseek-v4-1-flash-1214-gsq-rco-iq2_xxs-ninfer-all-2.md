# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214 es la actualización del 14 de diciembre de 2026 del modelo DeepSeek-V4.1-Flash de DeepSeek, un modelo MoE multimodal (texto e imagen) de la familia DeepSeek V4.1. Esta ficha describe el artefacto publicado por WaveCut en Hugging Face: una cuantización GGUF IQ2_XXS de precisión mixta (GSQ-RCO) con matriz de importancia, adaptada para el motor de inferencia NInfer v3 a través del fork NInfer-all. El repositorio ocupa 147,5 GB y acumula 125.482 descargas.

El interés de esta publicación radica en su enfoque de compresión extrema: los expertos enrutados del MoE se almacenan en una mezcla de IQ1_M, IQ2_XXS e IQ2_XS (123,0 GiB para los expertos enrutados), lo que permite ejecutar un modelo de escala DeepSeek en hardware de consumo de gama alta con 24 GB de VRAM (RTX 3090/4090) o superior (RTX 5090, RTX Pro 6000), según los tags del repositorio. Incluye además un borrador especulativo DSpark y una torre de visión, lo que habilita el pipeline image-text-to-text.

Se trata, por tanto, de un artefacto de inferencia especializado, no de un modelo entrenado desde cero: todos los bloques ggml del modelo de texto proceden de la cuantización de Atomic Chat y solo son consumibles por NInfer-all (rama `master`), ya que NInfer estándar rechaza el archivo. La licencia declarada es MIT y el modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + visión), con borrador especulativo DSpark y tabla Engram; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada por tags y model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ2_XXS (precisión mixta GSQ-RCO con imatrix): expertos enrutados IQ1_M (60 de 120 bancos), IQ2_XXS (42) e IQ2_XS (18); drafter DSpark en Q8_0 con expertos enrutados MXFP4; tabla Engram en IQ4_NL (artefacto asociado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `ninfer` / NInfer v3); repo de 147,5 GB; archivo efectivo de 137,34 GiB |

## Arquitectura y entrenamiento

El artefacto es una cuantización de precisión mixta del modelo DeepSeek-V4.1-Flash-1214. La arquitectura es un MoE con componentes adicionales: una tabla Engram específica de la versión 1214, un borrador especulativo DSpark (Q8_0 con expertos enrutados MXFP4) y una torre de visión tomada directamente de la release del modelo base. Los bloques ggml del modelo de texto se copian tal cual desde la cuantización GSQ-RCO de Atomic Chat, cuyas asignaciones RCO de la versión 1017 se adaptaron a 1214 con una matriz de importancia medida sobre 1214 y una cabeza de salida seleccionada por GSQ.

Las cifras de compresión publicadas por Atomic Chat (medidas con llama.cpp frente a la release nativa en MXFP4/BF16) son: perplejidad 2,854 frente a 2,515 y 85,2 % de acuerdo top-1 en texto neutro; perplejidad 2,093 frente a 1,896 y 90,3 % de acuerdo top-1 en código, sobre 12 ventanas de 4.096 tokens cada una. En los primeros 16 KB del corpus wikitext de NInfer, este artefacto obtiene perplejidad 1,848 frente a 2,036 de la variante IQ1_M. El encoder de la versión 1214 cambió en el manejo de tokens de control: solo los conserva donde el template los escribe, de modo que la grafía de un token especial dentro de un mensaje se trata como texto plano; el frontend DeepSeek de NInfer renderiza los prompts del encoder 1017 (idénticos para mensajes ordinarios).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214 (capacidades detalladas no disponibles).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text`, torre de visión incluida en el artefacto.
- Decodificación especulativa mediante el borrador DSpark incluido.
- Ejecución en hardware de consumo de 24 GB de VRAM o superior (tags RTX 3090, RTX 4090, RTX 5090, RTX Pro 6000).
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Inferencia local de un MoE de gran escala en equipos con RTX 4090 o RTX 5090: el artefacto está diseñado para NInfer-all y reduce el peso de los expertos enrutados a 123,0 GiB en memoria de host, permitiendo ejecutar el modelo con offload desde una o varias GPU de consumo.
- Experimentación con cuantización extrema: útil para investigar el compromiso entre tamaño (137,34 GiB) y calidad (perplejidad 1,848 en wikitext de NInfer, 90,3 % de acuerdo top-1 en código) frente a variantes IQ1_M más pequeñas.
- Servicios de visión y texto combinados: al incluir la torre de visión y el pipeline image-text-to-text, permite prototipar asistentes que interpretan imágenes junto a texto sin salir del entorno GGUF/NInfer.
- Generación de código asistida: los datos de Atomic Chat muestran un 90,3 % de acuerdo top-1 en código frente a la release, lo que hace viable su uso local para autocompletado y asistencia de programación en entornos aislados.
- Evaluación de decodificación especulativa: el drafter DSpark en Q8_0 permite medir latencias en verde y calidad de aceptación en hardware de gama alta.
- Despliegue en clústeres pequeños con reparto de expertos entre GPU RTX Pro 6000 o similares, aprovechando el formato NInfer v3.

## Benchmarks y rendimiento

| Prueba | Este artefacto | Release nativa (MXFP4/BF16) / comparativa | Nota |
|---|---|---|---|
| Perplejidad, texto neutro | 2,854 | 2,515 | 85,2 % acuerdo top-1; medido con llama.cpp por Atomic Chat |
| Perplejidad, código | 2,093 | 1,896 | 90,3 % acuerdo top-1; 12 ventanas de 4.096 tokens |
| Perplejidad wikitext NInfer (primeros 16 KB) | 1,848 | 2,036 (variante IQ1_M) | Comparativa interna NInfer |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repo de 147,5 GB; archivo de 137,34 GiB (el artefacto IQ1_M de 1017 ocupa 117,18 GiB y 107,0 GiB de expertos enrutados, frente a 123,0 GiB de este).
- Hardware de consumo citado en los tags: RTX 3090 y RTX 4090 (24 GB), RTX 5090 y RTX Pro 6000. Con 137,34 GiB de pesos, la ejecución requiere offload a memoria de host y al menos una GPU de 24 GB; el tamaño de la RAM del host debe cubrir el resto de los pesos.
- Opciones de despliegue: NInfer-all (rama `master`, commit `8b736a7a8` en adelante) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar y llama.cpp no consumen este archivo; la cuantización GGUF de Atomic Chat sí es compatible con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Calidad | Licencia |
|---|---|---|---|---|
| Este artefacto (1214 GSQ-RCO IQ2_XXS) | NInfer v3 GGUF | 137,34 GiB | PPL wiki NInfer 1,848; 85,2 %/90,3 % acuerdo vs. release | MIT |
| 1017 GSQ-RCO IQ1_M (WaveCut) | NInfer v3 GGUF | 117,18 GiB | PPL wiki NInfer 2,036 | MIT |
| 1214 GSQ-RCO IQ1_M (ISTA-DASLab/WaveCut) | NInfer v3 GGUF | 20 GiB menos | PPL wiki NInfer 2,036 (según model card) | MIT |
| DeepSeek-V4.1-Flash-1214 (release) | MXFP4/BF16 | no disponible | PPL 2,515 (texto) / 1,896 (código) | MIT |

## Limitaciones y advertencias

- Solo funciona con NInfer-all: las builds estándar de NInfer rechazan el archivo; hay que usar la rama `master` (commit `8b736a7a8` o posterior) o la imagen Docker específica.
- Cuantización extremadamente agresiva (hasta IQ1_M en 60 de 120 bancos de expertos): penalización de calidad medida frente a la release nativa (2,854 frente a 2,515 en texto neutro; 2,093 frente a 1,896 en código) y solo 85,2 % y 90,3 % de acuerdo top-1.
- El encoder de la versión 1214 difiere del de 1017: los tokens especiales escritos dentro de un mensaje se tratan como texto plano, lo que puede afectar a plantillas y prompts heredados.
- Cada artefacto solo lee su propia tabla Engram: no es compatible con tablas de otras revisiones.
- Licencia MIT, sin restricciones comerciales conocidas; los idiomas soportados no están documentados.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release compatible de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer (upstream): https://github.com/Neroued/ninfer
- Cuantización GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Métricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Variante IQ1_M de 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Variante IQ1_M de 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
