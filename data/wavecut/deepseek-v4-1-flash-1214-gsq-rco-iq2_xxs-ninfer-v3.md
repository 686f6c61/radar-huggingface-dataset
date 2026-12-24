# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3 es un artefacto cuantizado del modelo DeepSeek-V4.1-Flash-1214 (actualización del 14 de diciembre de 2026 de DeepSeek), publicado por el usuario WaveCut y empaquetado en el formato v3 de NInfer, el motor de inferencia de Neroued. Está construido a partir del GGUF GSQ-RCO IQ2_XXS de Atomic Chat y conserva sin cambios todos los bloques ggml del modelo de texto, mientras que el drafter DSpark y la torre de visión provienen de la release original.

El modelo base es una arquitectura MoE con capacidades de visión (pipeline image-text-to-text), decodificación especulativa mediante DSpark, tablas Engram y cuantización de precisión mixta con matriz de importancia (imatrix) y selección GSQ. El artefacto está optimizado para ejecutarse en GPUs de gama alta para consumo (RTX 3090, 4090, 5090) y profesionales (RTX Pro 6000), con 137,34 GiB de pesos y 147,5 GB de tamaño total de repositorio.

Su relevancia radica en que permite ejecutar un modelo de la familia DeepSeek V4.1 con visión y decodificación especulativa en hardware local, a costa de una pérdida de calidad medible (perplejidad 2,854 frente a 2,515 del original en texto neutral) y de la dependencia de un fork concreto del motor (NInfer-all), ya que las compilaciones estándar de NInfer rechazan el archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base DeepSeek-V4.1-Flash-1214; incluye torre de visión, drafter DSpark y tabla Engram |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ-RCO con precisión mixta: expertos enrutados en IQ1_M (60 de 120 bancos), IQ2_XXS (42) e IQ2_XS (18); drafter DSpark en Q8_0 con expertos enrutados MXFP4; tabla Engram en IQ4_NL; cabecera de salida seleccionada por GSQ |
| Idiomas soportados | no disponible (la model card indica "no disponibles") |
| Licencia | MIT |
| Formato de pesos | GGUF (artefacto NInfer v3), 137,34 GiB en seis shards de texto |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una mezcla de expertos (MoE) de la familia DeepSeek V4.1, con actualización publicada el 14 de diciembre de 2026. La cuantización de este artefacto parte del GGUF GSQ-RCO IQ2_XXS de Atomic Chat, que adapta las asignaciones RCO de ISTA-DASLab (originalmente calculadas sobre DeepSeek-V4.1-Flash-1017) al release 1214, con una matriz de importancia medida sobre 1214 y una cabecera de salida seleccionada mediante GSQ. Los expertos enrutados ocupan 123,0 GiB repartidos en tres niveles de cuantización y la tabla Engram es específica de 1214, con sus propias filas y digest; cada modelo solo lee la tabla de su propia release.

El encoder cambió en la release 1214: conserva los tokens de control únicamente donde la plantilla los escribe, de modo que la grafía de un token especial dentro de un mensaje se trata como texto plano. El frontend DeepSeek de NInfer renderiza los prompts del encoder 1017 (los mismos para mensajes ordinarios). Atomic Chat midió el GGUF con llama.cpp frente al release (expertos MXFP4 nativos y pesos densos en BF16), obteniendo una perplejidad de 2,854 frente a 2,515 y un 85,2 % de acuerdo top-1 en texto neutral, y 2,093 frente a 1,896 con un 90,3 % de acuerdo en código (12 ventanas de 4.096 tokens cada una). El artefacto incorpora el drafter DSpark de la release en Q8_0 con expertos MXFP4 y la torre de visión del release. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento multi-paso y resolución de problemas.
- Generación de código y matemáticas (el modelo base admite tareas de código; se midió acuerdo top-1 del 90,3 % en código frente al release).
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión incluida en el artefacto.
- Decodificación especulativa mediante el drafter DSpark, que acelera la generación en NInfer-all.
- Memoria estructurada mediante tablas Engram (tabla IQ4_NL específica de 1214).
- Soporte de contexto conversacional multi-turno (longitud exacta no disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: el modelo procesa imagen y texto en un mismo prompt (pipeline image-text-to-text) y puede responder preguntas sobre capturas, diagramas o documentos escaneados sin enviar datos a la nube, usando la torre de visión incluida en el artefacto.
- Generación de código en entornos con GPU consumer: con 123,0 GiB de expertos enrutados y cuantización IQ1_M/IQ2, se puede desplegar en una RTX 5090 o RTX Pro 6000 para autocompletado y revisión de código dentro de un flujo local tipo IDE, aceptando la pérdida de acuerdo top-1 del 90,3 % frente al modelo completo.
- Investigación sobre cuantización de precisión mixta: el artefacto sirve como referencia reproducible de GSQ-RCO con imatrix sobre un modelo MoE de 137 GiB, útil para comparar perplejidad y acuerdo top-1 frente a IQ1_M y frente al release original en BF16/MXFP4.
- Despliegue de chat conversacional con aceleración especulativa: el drafter DSpark en Q8_0 con expertos MXFP4 reduce la latencia de generación en NInfer-all, adecuado para asistentes interactivos con respuestas largas en hardware de gama alta.
- Análisis de documentos con memoria Engram: la tabla Engram específica de 1214 permite mantener información estructurada de referencia entre turnos, útil en tareas de resumen y extracción sobre corpus extensos.
- Evaluación comparativa de motores de inferencia: al requerir NInfer-all en lugar de NInfer estándar, el artefacto sirve para validar builds concretos del motor (commit 8b736a7a8 o posterior) y medir rendimiento de llama.cpp frente a NInfer en el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos disponibles son las mediciones de perplejidad y acuerdo top-1 de Atomic Chat con llama.cpp frente al release:

| Métrica | Este artefacto (GGUF cuantizado) | Release original (MXFP4 + BF16) | Acuerdo top-1 |
|---|---|---|---|
| Perplejidad en texto neutral | 2,854 | 2,515 | 85,2 % |
| Perplejidad en código | 2,093 | 1,896 | 90,3 % |
| Perplejidad en los primeros 16 KB de wikitext de NInfer | 1,848 | — | — |

Las mediciones de perplejidad y acuerdo se realizaron sobre 12 ventanas de 4.096 tokens cada una. Frente al artefacto GSQ-RCO IQ1_M de 1214 (20 GiB más pequeño, con 107,0 GiB de expertos enrutados en memoria de host), este artefacto obtiene una perplejidad menor (1,848 frente a 2,036).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 137,34 GiB (seis shards de texto) más drafter y torre de visión; los expertos enrutados ocupan 123,0 GiB de memoria de host, por lo que no cabe en GPUs consumer de 24-32 GB sin descarga parcial a RAM del sistema.
- GPUs recomendadas: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, las cuatro etiquetas explícitas del autor; se requiere un sistema con suficiente memoria de host y GPU combinada.
- Cabe en GPU consumer únicamente con offloading de expertos a RAM del sistema; las etiquetas del autor indican compatibilidad con RTX 3090, 4090 y 5090 en ese escenario.
- Opciones de despliegue: NInfer-all (fork de iamwavecut/ninfer, rama master, commit 8b736a7a8 o posterior; imagen Docker ghcr.io/iamwavecut/ninfer-all) es obligatorio, ya que las builds estándar de NInfer rechazan el archivo. Atomic Chat midió el GGUF subyacente con llama.cpp, por lo que ese motor también puede usarse con el GGUF de origen.
- Latencia y throughput estimados: no disponible en la información proporcionada; el drafter DSpark en Q8_0 con expertos MXFP4 está pensado para decodificación especulativa y reducción de latencia en NInfer-all.

## Comparativa con modelos similares

| Modelo | Cuantización | Peso en disco | Expertos enrutados | Perplejidad (wikitext 16 KB) | Licencia |
|---|---|---|---|---|---|
| Este artefacto (1214 IQ2_XXS NInfer v3) | IQ1_M/IQ2_XXS/IQ2_XS + DSpark Q8_0 | 137,34 GiB | 123,0 GiB | 1,848 | MIT |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M (ISTA-DASLab) | IQ1_M | ~20 GiB menos | 107,0 GiB | 2,036 | MIT |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO IQ1_M | IQ1_S a IQ2_S + STQ drafter | 117,18 GiB | no disponible | no disponible | MIT |
| DeepSeek-V4.1-Flash-1214 (release original) | MXFP4 expertos + BF16 densos | no disponible | no disponible | 2,515 (neutral) / 1,896 (código) | MIT |

Comparado con el IQ1_M de 1214, este artefacto es 20 GiB mayor pero obtiene mejor perplejidad (1,848 frente a 2,036). Frente al release original, la cuantización reduce el peso pero degrada la perplejidad en torno a un 13 % en texto neutral y un 10 % en código. El artefacto de 1017 usa el drafter STQ y la tabla Engram de 1017, por lo que no es intercambiable con este.

## Limitaciones y advertencias

- La perplejidad se degrada frente al release original: 2,854 frente a 2,515 en texto neutral y 2,093 frente a 1,896 en código, con un acuerdo top-1 del 85,2 % y del 90,3 % respectivamente. No cabe esperar paridad de calidad con el modelo completo.
- Requiere NInfer-all: las builds estándar de NInfer rechazan este archivo porque la familia de modelo y los formatos gguf_* solo existen en esa línea. Debe usarse el commit 8b736a7a8 o posterior, la release nativa o la imagen Docker ghcr.io/iamwavecut/ninfer-all.
- El encoder cambió en 1214: los tokens de control se conservan solo donde la plantilla los escribe y la grafía de un token especial dentro de un mensaje es texto plano. El frontend DeepSeek de NInfer renderiza los prompts del encoder 1017, lo que puede afectar a mensajes con tokens especiales.
- La tabla Engram es específica de la release 1214: cada modelo solo lee su propia tabla, por lo que no se puede mezclar con la tabla de 1017.
- La versión de Atomic Chat que contiene estos seis shards de texto incluye además una tabla Q3_K que NInfer no lee; hay que verificar que se use la tabla IQ4_NL de la revisión ba936ab8.
- Los idiomas soportados no están disponibles en la información; no se puede garantizar cobertura multilingüe más allá de lo que indique el modelo base.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada para este artefacto.
- Licencia MIT: permisiva para uso comercial, pero debe verificarse la licencia del modelo base DeepSeek-V4.1-Flash-1214 en su repositorio original.
- El autor solicita patrocinio para costear las rentas de GPU de NInfer-all; el mantenimiento del fork depende de ese apoyo.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Métricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Quantización GSQ-RCO IQ1_M de 1214 (ISTA-DASLab): https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-NInfer-all
- GSQ-RCO IQ1_M de 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Tabla Engram de 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- Tabla Engram de 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- NInfer (motor original): https://github.com/Neroued/ninfer
- NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto de patrocinio del autor: https://selit.ski/#contact
