# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all es un adaptador (overlay) publicado por WaveCut para el motor de inferencia NInfer-all. Se monta sobre los pesos del modelo base DeepSeek-V4.1-Flash-1017 (arquitectura MoE, etiquetada como `deepseek-v4.1`) y transforma su recorrido en un transformer con profundidad recurrente: los bloques 24 a 35 se ejecutan dos veces por token, de modo que la segunda pasada reentra en el núcleo desde el estado que dejó la primera.

La pieza clave es que el propio adaptador no contiene ninguno de los pesos base ni el tokenizador: es un fichero `.ninfer` de 126.009.344 bytes (0,12 GiB) que encapsula los 428 tensores en FP32 del checkpoint `v41-000060` de Jason Titus (autor del adaptador Looped DeepSeek-V4.1-Flash original), junto con su informe de conversión, un `SHA256SUMS` y un fichero `NOTICE`. Su licencia es MIT y el repositorio ocupa 0,4 GB, lo que refleja que solo contiene el adaptador y los overlays heredados.

Su relevancia es práctica: permite obtener capacidades de razonamiento recurrente (más pasadas de cómputo sobre el mismo núcleo, sin aumentar el tamaño del modelo base) sobre artefactos cuantizados de DeepSeek-V4.1-Flash ejecutados en NInfer-all, con resultados reportados en LiveCodeBench v6 donde tres pasadas con LoopCD 0,3 resuelven 48 de 53 problemas frente a 47 del modelo base, reduciendo además la longitud media de respuesta con razonamiento de 18.121 a 14.014 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (overlay) de profundidad recurrente sobre transformer MoE del modelo base DeepSeek-V4.1-Flash-1017; el bucle reejecuta los bloques 24-35 |
| Parametros totales | 31,5 millones de parámetros FP32 en el adaptador (428 tensores); los parámetros del modelo base no están disponibles |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla la activación) |
| Longitud de contexto | No disponible en la información proporcionada (el benchmark citado usa hasta 64K tokens por problema) |
| Tipos de cuantizacion | El adaptador se publica en FP32 sin cuantizar; los pesos base que consume se distribuyen en GGUF (IQ1_M, IQ2_XXS) y tabla Engram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (126.009.344 bytes, SHA-256 `5a87fcb15b41869b28ad7fb54774c2c84c2b4b8ac7ecdc8122eb82b86fa37d50`); consume pesos base en GGUF |
| Tamaño del repositorio | 0,4 GB |
| Libreria y runtime | `ninfer`; requiere NInfer-all 2026-12-17.1 o posterior |
| Fichero principal | `Looped-DeepSeek-V4.1-Flash-v41-000060-adapter-ninferall-v4.ninfer` |

## Arquitectura y entrenamiento

El adaptador convierte los bloques 24-35 del modelo base en un núcleo con profundidad recurrente: su ejecución se repite dos veces por token por defecto. La segunda pasada reentra en el núcleo desde el estado residual que dejó la primera, mediante una entrada sobre cada uno de los cuatro flujos de hiperconexión. Además, añade actualizaciones de rango 16 a las proyecciones de query, key/value y output de la atención, y al experto compartido, tanto en el núcleo como en los bloques 36 y 37. Los bloques 38 y 39 permanecen sin modificar, con los pesos del modelo base.

Según la model card, el adaptador no altera ningún experto enrutado, por lo que funciona sobre bases con expertos podados, como la build Coder IQ2_XXS. El fichero no contiene pesos base ni tokenizador: se adjunta con `--loop-adapter` al arranque de NInfer-all. Se ofrecen tres modos de uso: los valores por defecto del overlay (dos pasadas, sin LoopCD) para velocidad, chat, agentes y borradores DSpark; `--loop-passes 3 --loop-cd-omega 0.3` para problemas de programación difíciles con razonamiento largo; y `--loop-passes 1` o la omisión de `--loop-adapter` para recuperar el comportamiento del modelo base.

No se detallan en la información disponible el proceso de entrenamiento del adaptador, su conjunto de datos ni si se empleó RLHF o DPO. La model card advierte de que las mediciones se hicieron con los pesos en precisión completa del modelo base en vLLM y que la calidad de respuesta sobre artefactos cuantizados de NInfer no se midió. También se conservan en el repositorio dos overlays de checkpoints obsoletos (`r5a-000300` y `r5a-000250`, formato `ninfer-v3`) que el autor desaconseja porque, sobre pesos de baja precisión, su razonamiento puede no terminar nunca.

## Capacidades

- Generación de texto y razonamiento profundo con profundidad recurrente configurable (dos o tres pasadas sobre el núcleo) y modo LoopCD opcional.
- Razonamiento con etiquetas think (modo thinking) sobre el modelo base DeepSeek-V4.1-Flash.
- Programación y resolución de problemas de código, con resultados reportados en LiveCodeBench v6.
- Soporte de agentes y flujos multi-paso, además de borradores especulativos DSpark según los defaults del overlay.
- Capacidades multimodales heredadas del modelo base: los artefactos base incluyen el vision tower.
- Integración con tool calling y function calling: no detallado en la información disponible, aunque los casos de uso de agentes son recomendados por el autor.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas de programación competitiva: con `--loop-passes 3 --loop-cd-omega 0.3` el esquema recurrente resuelve 48 de 53 problemas de LiveCodeBench v6 frente a 47 del modelo base, y acorta el razonamiento medio a 14.014 tokens. Es el modo recomendado para tareas de código con cadena de razonamiento larga.
- Generación de código en producción con presupuesto de tokens controlado: los defaults de dos pasadas reducen las respuestas con razonamiento de 18.121 a 14.350 tokens de media, lo que abarata el coste de salida en pipelines de generación de código.
- Despliegue de agentes y chat interactivo de baja latencia: el overlay por defecto (dos pasadas, sin LoopCD) está pensado para velocidad, chat y agentes, evitando el sobrecoste de la tercera pasada.
- Borradores especulativos con DSpark: los artefactos base incluyen el drafter STQ DSpark, y el adaptador es compatible con su realización de borradores para acelerar la decodificación.
- Asistencia a la revisión de código con contexto largo: el modelo base se evaluó con entradas de hasta 64K tokens por problema, lo que permite revisar ficheros y repositorios extensos en una sola pasada.
- Análisis asistido sobre entradas multimodales: los artefactos base incorporan el vision tower, así que puede aplicarse a tareas que requieran entender imágenes junto con texto, como explicar capturas de errores o diagramas técnicos.
- Despliegue en entornos con poca memoria: el adaptador ocupa 0,12 GiB y se aplica sobre pesos GGUF IQ1_M o IQ2_XXS, lo que permite ejecutar el modelo con presupuesto muy reducido de VRAM en NInfer-all.
- Investigación en transformers recurrentes: el overlay permite comparar un mismo modelo con una, dos o tres pasadas de núcleo usando los mismos pesos base, útil para estudiar la relación entre cómputo recurrente y calidad.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a 53 problemas de LiveCodeBench v6 (hasta 64K tokens por problema, pesos en precisión completa en vLLM) y proceden de la card del modelo base Looped DeepSeek-V4.1-Flash, no de una medición del adaptador sobre pesos cuantizados:

| Configuración | Problemas resueltos (de 53) | Tokens medios con razonamiento |
|---|---|---|
| Modelo base DeepSeek-V4.1-Flash-1017 | 47 | 18.121 |
| Dos pasadas (default del overlay) | 46 | 14.350 |
| Tres pasadas con LoopCD 0.3 | 48 | 14.014 |

La model card indica explícitamente que no se midió la calidad de respuesta sobre los artefactos cuantizados de NInfer. No hay datos publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- No cabe ejecutar el adaptador por sí solo: requiere un artefacto base de DeepSeek-V4.1-Flash-1017 (MoE) y un motor NInfer-all 2026-12-17.1 o posterior.
- El adaptador añade 31,5 millones de parámetros en FP32 (0,12 GiB), coste despreciable frente a los pesos base.
- Los artefactos base recomendados están cuantizados en GGUF IQ1_M e IQ2_XXS, con tabla Engram en IQ4_NL, orientados a reducir el consumo de memoria. La VRAM total necesaria no está detallada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada. Se menciona la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y builds para Linux y Windows.
- Encaje en GPU de consumo: no disponible; la cuantización IQ1_M/IQ2_XXS sugiere que el despliegue se plantea en entornos con presupuesto limitado, pero no hay cifras publicadas.
- Opciones de despliegue: NInfer-all (con `--loop-adapter`), binarios de releases para Linux y Windows, y la imagen Docker con CUDA 13.4.
- Latencia y throughput: no disponible. El coste de las pasadas adicionales es explícito: dos o tres pasadas sobre los bloques 24-35 en lugar de una.

## Comparativa con modelos similares

| Aspecto | Looped DeepSeek-V4.1-Flash (overlay NInfer-all) | DeepSeek-V4.1-Flash-1017 (base) | Looped DeepSeek-V4.1-Flash-1214 (otra base) |
|---|---|---|---|
| Tipo | Adaptador de profundidad recurrente | Modelo MoE completo | Mismos adaptadores sobre otra build base |
| Parámetros del componente | 31,5 M (adaptador) | No disponible | No disponible |
| Longitud de contexto | No disponible | No disponible (benchmark hasta 64K) | No disponible |
| Efecto en rendimiento | 48/53 con tres pasadas y LoopCD 0,3; 46/53 con dos | 47/53 en LiveCodeBench v6 | No disponible |
| Licencia | MIT | No disponible en la información proporcionada | No disponible |
| Disponibilidad | Hugging Face (WaveCut), 272 descargas | Depende del autor original | Adaptadores propios de WaveCut |

## Limitaciones y advertencias

- Dependencia estricta del runtime: la model card indica que solo funciona con NInfer-all 2026-12-17.1 o posterior. No es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- No contiene pesos base ni tokenizador: sin un artefacto base DeepSeek-V4.1-Flash-1017 y la tabla Engram en formato IQ4_NL, el fichero no funciona.
- Calidad sobre pesos cuantizados no verificada: todas las cifras de benchmark proceden de pesos en precisión completa en vLLM; sobre IQ1_M o IQ2_XXS el comportamiento no está medido.
- Overlays obsoletos en el repositorio: con `r5a-000300` y `r5a-000250`, sobre pesos de baja precisión, el razonamiento puede entrar en bucle infinito según el autor. Si conviven varios overlays en el directorio, debe indicarse el nombre exacto del fichero en `--loop-adapter`.
- Regresión a dos pasadas: en LiveCodeBench v6 el modelo con dos pasadas resuelve menos problemas que el base (46 frente a 47), aunque con menos tokens de razonamiento.
- Idioma y sesgos: no hay datos publicados sobre idiomas soportados ni sobre sesgos del modelo base o del adaptador.
- Riesgo de alucinación: no evaluado en la información proporcionada; aplican los riesgos habituales de un modelo de razonamiento largo.
- Licencia: el adaptador es MIT, pero la licencia y los términos de uso del modelo base DeepSeek-V4.1-Flash-1017 deben verificarse aparte.
- Soporte del proyecto: no se garantiza disponibilidad a largo plazo; el autor de NInfer-all pide patrocinio para cubrir el alquiler de GPU y reconoce que no puede sostener el coste indefinidamente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-all
- Adaptador original (Looped DeepSeek-V4.1-Flash): https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Adaptadores para la base 1214: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all
- Base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Documentación técnica y mediciones: https://iamwavecut.github.io/ninfer-all/docs/looped-deepseek.html
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4
- Contacto de patrocinio: https://selit.ski/#contact
