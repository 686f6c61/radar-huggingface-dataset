# WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all

## Resumen

Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all es un repositorio de adaptadores "loop" publicados por WaveCut que actúa como complemento (overlay) del modelo base DeepSeek-V4.1-Flash-1214, un modelo Mixture-of-Experts (MoE) de DeepSeek. El repositorio no contiene pesos completos del modelo, sino dos adaptadores en formato `.ninfer` (0,13 GiB cada uno) que se cargan en tiempo de ejecución sobre una build cuantizada del modelo base para ejecutar sus bloques 24-35 dos o tres veces por token, implementando un esquema de profundidad recurrente (*looped transformer*).

La innovación principal es que cada adaptador incorpora una *halting head* que decide, por token, si merece la pena iterar de nuevo los bloques superiores o conservar el estado anterior; además, se apoya en LoopCD-Hidden (una variante de deep supervision para modelos recurrentes en profundidad) y solo actúa durante la fase de razonamiento. Los adaptadores corresponden a dos autores distintos (0xMagnus y Jason Titus) y están pensados exclusivamente para **NInfer-all**, un fork de NInfer creado por el propio autor, con la lógica de inferencia modificada para soportar los pasos recursivos.

Es relevante ahora porque demuestra una técnica de escalado en profundidad en tiempo de inferencia (más cómputo por token, sin reentrenar el modelo base) aplicada a un MoE grande cuantizado en IQ2_XXS, con mediciones publicadas en una RTX 4090, lo que sitúa este tipo de adaptadores en el interés actual por *test-time compute scaling* y modelos de razonamiento eficientes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter de profundidad recurrente (looped transformer) sobre base MoE DeepSeek-V4.1-Flash-1214; bloqueado sobre bloques 24-35 |
| Parametros totales | no disponible (adapter: 0,13 GiB en FP32 por fichero; pesos base no incluidos) |
| Parametros activos | no disponible (el modelo base es MoE; no se detalla el número de activos) |
| Longitud de contexto | no disponible (ejemplo con 4.096 tokens de entrada en las mediciones publicadas) |
| Tipos de cuantizacion | Adapter en FP32 (cabezas halting en BF16 exacto); el base se usa en IQ2_XXS (y se probó IQ1_M en una prueba corta) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (adapter); la licencia del modelo base no figura en la información disponible |
| Formato de pesos | `.ninfer` (NInfer v3 overlay); no incluye pesos base ni tokenizer |

## Arquitectura y entrenamiento

El artefacto es un adaptador para *looped transformer* que se superpone al modelo base DeepSeek-V4.1-Flash-1214. En tiempo de inferencia, NInfer-all carga el adaptador con `--loop-adapter` y hace que los bloques 24-35 del modelo base se ejecuten entre dos y tres veces por token (opción `--loop-passes N`, rango 1-8; 1 equivale al modelo base sin bucle). Cada adaptador incorpora una *halting head* que estima si más pasadas mejorarían la representación del token; si la probabilidad supera el umbral (`--loop-halt-threshold`, por defecto 0,5 con valor `auto`), el token conserva su estado anterior y deja de iterar. Además, se usa LoopCD-Hidden (congruencia de capas para modelos recurrentes en profundidad) con un peso configurable (`--loop-cd-omega`, por defecto 0,3) sobre la última pasada.

Los dos adaptadores proceden de dos autores y revisiones distintas: 0xMagnus (revisión `6f869ec5`, por defecto tres pasadas, LoopCD 0,3, halting a 0,5) y Jason Titus (revisión `ff3424b7`, por defecto dos pasadas, LoopCD 0,3, con halting efectivo a partir de tres pasadas). El README indica que el bucle solo se aplica mientras el modelo "piensa" (modo thinking); una petición sin thinking se ejecuta sin LoopCD, pero NInfer-all corre las mismas pasadas para todos los tokens de la petición. No se detallan en la información disponible el volumen de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Razonamiento iterativo en profundidad sobre el modelo base, gracias a las pasadas repetidas por token en los bloques 24-35.
- Halting adaptativo por token: el modelo decide dinámicamente cuántas pasadas aplicar, con umbral configurable o automático.
- Ajuste de cómputo en inferencia: hasta 8 pasadas configurable vía `--loop-passes`.
- Control de LoopCD-Hidden con `--loop-cd-omega` (0 lo desactiva).
- Compatibilidad exclusiva con NInfer-all (fork de NInfer); no funciona en NInfer upstream.
- No incluye tokenizer ni pesos base: hereda las capacidades del modelo DeepSeek-V4.1-Flash-1214 (tool calling, agentes, multilingüismo, etc. según la model card del base, no detalladas aquí).
- Capacidad de ejecución en GPUs consumer con gestión de expertos fuera de VRAM (`--expert-residency host`).

## Casos de uso

- Razonamiento matemático y lógico en producción: usar `--loop-passes 3` con la halting head activada permite asignar más cómputo por token a problemas complejos sin reentrenar pesos, algo útil en pipelines de resolución de problemas.
- Inferencia con presupuesto de cómputo variable: en cargas mixtas (chat + razonamiento), el administrador puede fijar `--loop-passes` bajo para chat y `--loop-passes` alto para consultas difíciles, optimizando throughput frente a calidad.
- Serving con NInfer-all en un RTX 4090 48 GB: con el base en IQ2_XXS, tabla Engram en IQ4_NL y expertos en host pinned memory con una caché de 6.912 MiB, el modelo se mueve en ~28,7 tok/s de decode, adecuado para demostraciones o servidores de baja concurrencia.
- Investigación en *test-time compute scaling*: comparar 1 pasada vs 2-3 pasadas sobre el mismo base cuantizado para estudiar el efecto de la profundidad recurrente sobre la calidad de la respuesta con los dos adaptadores disponibles.
- Experimentación con técnicas de halting / early exit: la halting head proporciona un mecanismo medible (`--loop-halt-threshold`) para estudiar el trade-off entre latencia y calidad en un MoE cuantizado de gran tamaño.
- Integración en un fork/proyecto propio de NInfer-all: los adaptadores sirven como referencia reproducible (con revisiones y pesos en FP32) para desarrolladores que quieran construir overlays equivalentes para otros checkpoints 1214.
- Despliegue en entornos con GPUs Pascal/Volta: la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda12.9` está específicamente preparada para Pascal y Volta, posibilitando ejecutar estas arquitecturas en hardware más antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las mediciones publicadas son de inferencia en hardware concreto:

| Run | Input tokens | Time to first token | Prompt | Decode |
|---|---:|---:|---:|---:|
| Base model (IQ2_XXS + Engram IQ4_NL, RTX 4090 450 W 48 GB, expertos en pinned host, 6.912 MiB de caché) | 4.096 | 5,6 s | 727 tok/s | 28,7 tok/s |
| Adapter (0xMagnus, 3 pasadas) | 4.096 | no disponible | no disponible | no disponible |

La fila del adaptador no está completa en la información proporcionada (el README se corta); no se deben asumir cifras adicionales.

## Requisitos de hardware

- Aunque el adaptador pesa solo 0,13 GiB en FP32, se ejecuta sobre el modelo base DeepSeek-V4.1-Flash-1214 cuantizado en IQ2_XXS (o IQ1_M) más una tabla Engram en IQ4_NL; el requisito de memoria real depende del base y de la residencia de expertos.
- Configuración usada en las mediciones: RTX 4090 con 48 GB de VRAM (variante de 48 GB), 450 W de TDP, todos los expertos en memoria de host pinned y una caché de expertos de 6.912 MiB; sin drafts.
- El README indica que funciona en GPUs Pascal y Volta usando el Docker de CUDA 12.9, y en Ampere/Ada/Hopper con el de CUDA 13.4.
- No cabe esperar inferencia nativa en GPUs de consumo con menos VRAM sin gestionar expertos en host (`--expert-residency host`), lo que añade latencia y requiere RAM grande.
- Despliegue: NInfer-all (fork de iamwavecut/ninfer-all, rama `master`), versión `2026-12-22.4` o posterior; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9`. Upstream NInfer no soporta este artefacto.
- Latencia y throughput publicados para el base: 5,6 s hasta primer token con 4.096 tokens de entrada, 727 tok/s de prompt-prefill y 28,7 tok/s de decode en el RTX 4090 48 GB descrito.

## Comparativa con modelos similares

La categoría exacta (adapters de profundidad recurrente sobre un MoE específico) no tiene alternativas públicas claras en la información proporcionada. Como referencia, los dos adaptadores del propio repo y otras variantes del base:

| Modelo / artefacto | Tipo | Tamaño | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all (0xMagnus) | Adapter loop, 3 pasadas por defecto | 0,13 GiB FP32 | no disponible (ejemplo con 4.096 tokens) | Base: 28,7 tok/s decode en 4090 48 GB | MIT |
| Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all (Jason Titus) | Adapter loop, 2 pasadas por defecto (halting desde 3 pasadas) | 0,13 GiB FP32 | no disponible | no disponible | MIT |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (NInfer-all) | Base cuantizado MoE | no disponible | no disponible | 28,7 tok/s decode, 5,6 s TTFT | no disponible |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M (NInfer-all) | Base cuantizado MoE | no disponible | no disponible | probado con 0xMagnus en una respuesta corta | no disponible |

Otros modelos comparables de la misma familia (tamaño o tarea) no aparecen en la información disponible.

## Limitaciones y advertencias

- Dependencia crítica de NInfer-all: el artefacto no funciona con NInfer upstream; necesita la versión `2026-12-22.4` o superior del fork de WaveCut.
- No es un modelo autónomo: no incluye pesos base ni tokenizer; hay que descargar además DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS (o IQ1_M) y la tabla Engram IQ4_NL.
- Restricciones de ejecución: las pasadas se aplican a todos los tokens de una petición; aunque solo el modo thinking usa LoopCD, el coste de cómputo por token aumenta con `--loop-passes`.
- El modelo base está cuantizado en IQ2_XXS (2 bits), lo que introduce pérdida de calidad frente a pesos originales; las mediciones del README se basan en esa build.
- Riesgo de alucinación no evaluado en la información disponible; se hereda del base.
- Idiomas soportados no documentados en la información proporcionada.
- Licencia del modelo base no especificada en el README; la licencia MIT del adapter no exime de revisar los términos del base para uso comercial.
- El README pide patrocinio económico para mantener los alquileres de GPU; no es una limitación técnica, pero indica el estado de mantenimiento del proyecto (financiación propia y voluntaria).
- Sesgos conocidos no documentados en la información disponible.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adapter de 0xMagnus (fuente): https://huggingface.co/0xMagnus/Looped-DeepSeek-V4.1-Flash-1214
- Adapter de Jason Titus (fuente): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash-1214
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación de Looped DeepSeek-V4.1: https://iamwavecut.github.io/ninfer-all/docs/looped-deepseek.html#looped-deepseek-v41
- Base cuantizado GSQ-RCO IQ2_XXS (NInfer-all): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Base cuantizado GSQ-RCO IQ1_M (NInfer-all): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram IQ4_NL (NInfer-all): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
