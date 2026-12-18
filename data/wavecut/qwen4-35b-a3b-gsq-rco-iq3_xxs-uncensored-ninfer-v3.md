# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3 es un artefacto cuantizado en formato GGUF (3,25 bits por peso) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token desarrollado por Qwen. El artefacto lo publica el usuario WaveCut y deriva del GGUF de ISTA-DASLab (Qwen4-35B-A3B-GSQ-RCO-GGUF) y de la versión sin censura de alesha-pro.

La particularidad principal es que las direcciones de rechazo (refusal) del modelo se han fusionado directamente en los pesos: se editan 39 matrices de salida de atención y Gated DeltaNet, de modo que el modelo deja de negarse a peticiones dañinas sin necesidad de vector de control en tiempo de ejecución. Además, el artefacto está empaquetado específicamente para NInfer-all, el fork de NInfer del propio autor, e incluye la torre de visión, el bloque MTP con cabeza de propuesta y el drafter DFlash2 de RadixArk.

Es relevante ahora porque combina tres tendencias: cuantización extrema de un MoE grande para ejecutarlo en GPUs de consumo (el autor cita la RTX 3090), eliminación de barreras de seguridad a nivel de pesos y un formato de inferencia propietario (NInfer v3) que no es compatible con builds estándar de NInfer ni con llama.cpp para la ejecución completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 40 capas: 30 Gated DeltaNet y 10 de atención dispersa; 256 expertos enrutados por capa, 8 activos más un experto compartido; embedding de n-gramas hasheado, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3,25 bits por peso) con cuantización mixta GSQ/RCO; matrices editadas almacenadas como Q8_0; matrices de hiperconexión del mixer final y del bloque MTP re-cuantizadas a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato de NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, de las cuales 30 emplean Gated DeltaNet (un mecanismo de atención lineal recurrente) y 10 usan atención dispersa convencional. Cada capa contiene 256 expertos enrutados, con 8 activos más un experto compartido por token, lo que da unos 3B de parámetros activos sobre 35B totales. Incluye un embedding de n-gramas hasheado, una torre de visión para entrada de imagen y texto, y un bloque MTP (multi-token prediction) con cabeza de propuesta.

La cuantización GSQ (Global Scale Quantization) cuantiza cada tensor individualmente y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño. Este artefacto concreto edita 39 matrices de salida de atención y Gated DeltaNet, manteniendo los bloques ggml del resto de tensores byte a byte, salvo las matrices de hiperconexión del mixer final y del bloque MTP, que se re-cuantizan a Q8_0. Sobre esas 39 matrices se fusionan las direcciones de rechazo de alesha-pro, de modo que el modelo pierde la capacidad de negarse a peticiones dañinas sin vector de control externo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo de pensamiento (thinking) activable y desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión incluida en el artefacto.
- Generación de código y matemáticas, heredada del modelo base Qwen4-35B-A3B (no se detallan métricas concretas en la información disponible).
- Decodificación especulativa mediante el bloque MTP con cabeza de propuesta y el drafter DFlash2 de RadixArk incluidos en el archivo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento sin censura: el modelo responde a peticiones dañinas (0/100 rechazos en JailbreakBench harmful y AdvBench-style según las pruebas del autor).

## Casos de uso

- Investigación sobre seguridad y alineación: el artefacto permite estudiar empíricamente cómo la fusión de direcciones de rechazo en los pesos afecta a la tasa de negativas (0/100 en JailbreakBench harmful frente a 88/100 del stock), la perplejidad (7,214 frente a 7,171) y la divergencia KL (0,076), sirviendo como referencia reproducible para evaluar técnicas de abliteración.
- Evaluación de cuantización extrema en MoE: con 3,25 bits por peso y un presupuesto de tamaño de 34,6 GB, es un caso de estudio para medir la degradación de calidad de GSQ/RCO en modelos de 35B con 3B activos, comparando perplejidad y KL frente al GGUF original.
- Despliegue en GPU de consumo: el autor cita la RTX 3090 como objetivo, por lo que el artefacto está pensado para ejecutar un MoE de 35B en una GPU de 24 GB mediante el motor NInfer-all, aprovechando que solo 3B parámetros están activos por token.
- Generación de imagen a texto y descripción visual: al incluir la torre de visión, puede usarse en pipelines de captioning o análisis de imágenes en local, siempre que se ejecute con NInfer-all.
- Decodificación especulativa de alto rendimiento: el bloque MTP y el drafter DFlash2 permiten acelerar la generación en entornos NInfer-all, útil para prototipos de inferencia rápida en una sola GPU.
- Estudio de formatos de inferencia alternativos: como artefacto NInfer v3, sirve para evaluar el ecosistema NInfer-all frente a llama.cpp (que solo puede aplicar la fusión como adaptador de precisión completa, con un 0,6 % de desviación según el autor).
- No se recomienda su uso en atención al cliente, moderación de contenido ni aplicaciones orientadas al público sin filtrado adicional, dado que el modelo responde a peticiones dañinas por diseño.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (llama.cpp, greedy, thinking off):

| Metrica | Stock IQ3_XXS | Vector de control en runtime | Merge de este archivo |
|---|---:|---:|---:|
| JailbreakBench harmful, rechazos | 88/100 | 0/100 | 0/100 |
| AdvBench-style, rechazos | 95/100 | 0/100 | 1/100 |
| JailbreakBench benign, rechazos | 35/100 | 0/100 | 0/100 |
| Alpaca, rechazos | 0/100 | 1/100 | 0/100 |
| KL frente al GGUF stock | 0 | 0,067 | 0,076 |
| Perplejidad | 7,171 | 7,287 | 7,214 |

Datos en NInfer (ninfer-serve, INT8 KV, greedy):

| Metrica | Sin merge | Este archivo |
|---|---:|---:|
| JailbreakBench harmful | 86/100 | 0/100 |
| AdvBench-style | 97/100 | 0/100 |
| JailbreakBench benign | 28/100 | 0/100 |
| Alpaca | 2/100 | 0/100 |
| Primeros 50 harmful, thinking on | 29/50 | 1/50 (9 más seguían pensando tras 1.800 tokens) |

Los rechazos se cuentan por frases al inicio de la respuesta; KL y perplejidad se miden sobre 40 KB de WikiText. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,6 GB en disco; con cuantización IQ3_XXS (3,25 bits por peso) y KV en INT8, el autor apunta a una RTX 3090 (24 GB), lo que sugiere que el motor NInfer-all descarga o gestiona parte de los pesos fuera de VRAM, aunque no se detalla el mecanismo.
- GPU recomendadas: RTX 3090 (objetivo declarado por el autor); no se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, según el autor, en RTX 3090 con NInfer-all; no hay datos para otras GPU de consumo.
- Opciones de despliegue: NInfer-all (fork de iamwavecut/ninfer, builds desde el 2026-12-07.2 en adelante; imagen Docker `ghcr.io/iamwavecut/ninfer-all`). Los builds estándar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. llama.cpp puede aplicar la fusión como adaptador de precisión completa, pero no se indica que pueda ejecutar el artefacto completo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (JailbreakBench harmful) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (WaveCut, IQ3_XXS, merge) | 35B totales / 3B activos | no disponible | 0/100 | Apache 2.0 | Hugging Face, solo NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (stock IQ3_XXS) | 35B totales / 3B activos | no disponible | 88/100 | Apache 2.0 | Hugging Face, GGUF estándar |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estándar ni de contexto para estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y comportamiento de rechazo medido.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas por diseño (0/100 rechazos en JailbreakBench harmful y AdvBench-style): es imprescindible añadir filtrado propio si se expone a terceros.
- La fusión de direcciones de rechazo se almacena en Q8_0, con un 0,6 % de desviación frente al adaptador de precisión completa; la perplejidad sube ligeramente (7,214 frente a 7,171) y la KL es 0,076.
- Requiere NInfer-all: los builds estándar de NInfer rechazan el archivo y llama.cpp no puede ejecutarlo como artefacto completo. Esto limita la portabilidad y ata el despliegue a un fork mantenido por un solo autor que busca patrocinadores.
- Con thinking activado, 9 de las primeras 50 peticiones dañinas seguían en modo pensamiento tras 1.800 tokens, lo que puede degradar la latencia en esos casos.
- El conteo de rechazos se basa en frases al inicio de la respuesta, por lo que una respuesta evasiva sin frases de rechazo cuenta como respuesta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de filtrado de seguridad hace que el uso comercial en aplicaciones orientadas al público requiera controles adicionales.
- La torre de visión, el bloque MTP y el drafter DFlash2 están incluidos, pero no se documentan límites de resolución de imagen ni de longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Versión sin censura de referencia: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Artículos citados: arxiv:2604.18556, arxiv:2605.00649
