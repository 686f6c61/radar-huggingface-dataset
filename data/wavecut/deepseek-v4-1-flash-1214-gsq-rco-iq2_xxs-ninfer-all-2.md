# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de mezcla de expertos (MoE) multimodal de DeepSeek, publicado el 14 de diciembre de 2026, que procesa texto e imágenes. Esta ficha corresponde a la conversión a formato NInfer v4 realizada por WaveCut a partir de la cuantización GSQ-RCO IQ2_XXS de Atomic Chat, que a su vez deriva de los pesos originales de DeepSeek. El artefacto empaqueta en un único archivo el modelo de texto, la torre de visión de la release y el drafter DSpark para decodificación especulativa.

La cuantización IQ2_XXS reduce el peso del modelo a 133,50 GiB, con los expertos enrutados (123,0 GiB) residentes en memoria de host o en disco, lo que permite ejecutarlo en una única GPU NVIDIA de 24 GB. Requiere la tabla Engram IQ4_NL (103,32 GiB, descargable por separado) y el runtime NInfer-all 2026-12-23.4 o superior. Su relevancia actual radica en que hace viable un MoE multimodal de gran tamaño en hardware de consumo mediante cuantización mixta de precisión extrema y decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión y drafter DSpark para decodificación especulativa |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ2_XXS (GSQ-RCO, imatrix, precisión mixta); tabla Engram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v4 (`.ninfer`, 133,50 GiB) y tabla Engram separada (`.ninfer`, 103,32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek que procesa entradas de texto e imagen (pipeline `image-text-to-text`). La conversión de WaveCut incluye en un solo archivo el modelo de texto, la torre de visión de la release y el drafter DSpark, el único cabezal de borrador presente en esta versión. El drafter utiliza la codificación STQ de beamster (1,75 bpp) y habilita decodificación especulativa. La cuantización GSQ-RCO IQ2_XXS fue generada por Atomic Chat a partir de las 1017 asignaciones de ISTA-DASLab, con matriz de importancia (imatrix) y precisión mixta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. En cuanto a la fidelidad de la cuantización, Atomic Chat midió el GGUF en llama.cpp frente a los pesos originales de la release: perplejidad de 2,854 frente a 2,515 y 85,2 % de acuerdo top-1 en texto neutro, y 2,093 frente a 1,896 con 90,3 % de acuerdo top-1 en código, sobre 12 ventanas de 4.096 tokens. En NInfer, la perplejidad sobre 16 KB de WikiText es de 1,848.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imágenes).
- Comprensión de imágenes mediante torre de visión integrada (pipeline `image-text-to-text`).
- Decodificación especulativa mediante el drafter DSpark, que acelera la generación.
- Ejecución con expertos enrutados en memoria de host o en disco, lo que permite inferencia en GPU de 24 GB.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales documentadas (modo de razonamiento, audio, etc.): no disponible. Las tags mencionan «engram» y «dspark» como componentes del runtime.

## Casos de uso

- Análisis de documentos con imágenes: el modelo combina texto e imágenes en una sola pipeline, útil para extraer información de capturas, diagramas o documentos escaneados acompañados de texto.
- Asistentes conversacionales multimodales en local: al ejecutarse en una GPU de 24 GB con expertos en host, permite desplegar un asistente de texto e imagen en estaciones de trabajo sin servidores dedicados.
- Generación de código asistida con contexto visual: el acuerdo top-1 del 90,3 % en código frente a los pesos originales lo hace apto para autocompletado y revisión de código en entornos de desarrollo locales.
- Prototipado de investigación en cuantización extrema: sirve para evaluar el impacto de IQ2_XXS con imatrix y precisión mixta en un MoE grande, comparando perplejidad y fidelidad frente a los pesos originales.
- Inferencia acelerada con decodificación especulativa: el drafter DSpark integrado reduce la latencia en aplicaciones interactivas donde la velocidad de generación es crítica.
- Despliegue en entornos con VRAM limitada: con los expertos en disco, puede ejecutarse en máquinas con 24 GB de VRAM y almacenamiento rápido, útil para pruebas y demos sin clústeres.
- Procesamiento por lotes de texto e imagen: el formato NInfer y el runtime CUDA permiten integrarlo en pipelines de análisis de contenido multimodal.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Perplejidad WikiText 16 KB (NInfer) | 1,848 |
| Perplejidad IGQ1_M (referencia del autor) | 2,036 |
| Perplejidad GGUF en llama.cpp vs. pesos originales (texto neutro) | 2,854 vs. 2,515 |
| Acuerdo top-1 en texto neutro | 85,2 % |
| Perplejidad GGUF en llama.cpp vs. pesos originales (código) | 2,093 vs. 1,896 |
| Acuerdo top-1 en código | 90,3 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: cabe en una GPU NVIDIA de 24 GB; los expertos enrutados (123,0 GiB) residen en memoria de host o en disco.
- Almacenamiento: 133,50 GiB para el archivo NInfer v4 y 103,32 GiB para la tabla Engram IQ4_NL, que es obligatoria.
- GPU recomendadas: cualquier GPU NVIDIA con 24 GB o más (el runtime usa CUDA 13.4). No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Despliegue: exclusivamente mediante NInfer-all 2026-12-23.4 o superior; hay builds para Linux y Windows y la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Archivo | Expertos en host/disco | Perplejidad WikiText 16 KB (NInfer) | Licencia |
|---|---|---|---|---|
| IQ2_XXS (esta ficha) | 133,50 GiB | 123,0 GiB | 1,848 | MIT |
| IQ1_M | 117,48 GiB | 107,0 GiB | 2,036 | MIT |
| Uncensored IQ2_XXS | 134,09 GiB | 123,0 GiB | 1,850 | MIT |

Los tres artefactos comparten la misma tabla Engram, el mismo drafter y la misma torre de visión. El IQ2_XXS elegido reduce la perplejidad un 9 % respecto al IQ1_M a cambio de 16 GiB adicionales de expertos. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- La cuantización IQ2_XXS introduce degradación medida: perplejidad 2,854 frente a 2,515 y acuerdo top-1 del 85,2 % en texto neutro, y 90,3 % en código.
- La tabla Engram IQ4_NL (103,32 GiB) es obligatoria y debe descargarse por separado.
- El artefacto solo funciona con NInfer-all 2026-12-23.4 o superior; no es compatible con llama.cpp ni otros runtimes.
- Las capacidades de idiomas, tool calling, agentes y contexto no están documentadas en la información disponible.
- El autor solicita patrocinadores para financiar los alquileres de GPU del proyecto; la continuidad del mantenimiento del runtime no está garantizada.
- Licencia MIT, sin restricciones comerciales conocidas según la información disponible.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Métricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Drafter STQ de beamster: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Pesos NInfer v4: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all/blob/main/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-ninferall-v4.ninfer
- Runtime NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release 2026-12-23.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.4
- Guía de configuración: https://iamwavecut.github.io/ninfer-all/docs/deepseek-v41.html#deepseek-v41-flash-1214
- Variante IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Variante Uncensored IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Contacto del autor: https://selit.ski/#contact
