# roofkid/Muse-Glimmer-1.5-30B-Ora-3.1bpw-NInfer-all

## Resumen
Muse Glimmer 1.5 30B Ora 3.1bpw NInfer-all es una conversión al runtime NInfer v4 del modelo multimodal Muse Glimmer 1.5 30B de Meta, en su versión cuantizada a precisión mixta de 3,08 bits por peso (etiquetada como 3.1bpw) elaborada por Ora Computing. El modelo original es un transformer denso de 30.000 millones de parámetros (27.900 millones en la parte de lenguaje) capaz de procesar texto, imágenes y vídeo, con una ventana de contexto muy amplia.

Esta conversión empaqueta en un único fichero `.ninfer` de 13,37 GiB el modelo de texto cuantizado, la torre de visión de Meta y un borrador DFlash2 para decodificación especulativa. El perfil de lanzamiento incluido está pensado para ejecutar peticiones sobre un contexto de hasta 262.144 tokens en una GPU NVIDIA de 16 GB de VRAM, lo que permite desplegar un modelo de 30B multimodal en hardware de consumo.

Su relevancia radica en la combinación de tres factores: la retención de precisión prácticamente íntegra respecto al modelo BF16 original según las mediciones de Ora Computing, la inclusión de visión y decodificación especulativa integradas en el mismo artefacto, y el requisito de VRAM reducido. La restricción principal es que solo funciona con el runtime NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto `MuseGlimmerForCausalLM` + visión `MuseGlimmerVisionModel` + borrador `MuseGlimmerDFlash2`) |
| Parametros totales | 30B en el modelo base; 27,9B en la parte de lenguaje cuantizada |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 262.144 tokens en el perfil incluido; `max_position_embeddings` del modelo original: 1.048.576 |
| Tipos de cuantizacion | Precisión mixta: bloques `iq3_s`, `iq3_xxs`, `iq2_s`, `q4_k`/`q5_k` con normas en FP32 (texto, 3,08 bpw); MXFP8 / NVFP4 / BF16 (visión); NVFP4 (borrador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v4 (fichero único de 13,37 GiB) |

## Arquitectura y entrenamiento
La parte de texto consta de 52 capas con tamaño oculto de 6.656 y tamaño intermedio de 19.968. El vocabulario es de 202.048 tokens (ampliado a 202.112). Usa 32 cabezas de atención y 2 cabezas KV (GQA con ratio 16:1), con dimensión de cabeza 128 y RoPE con θ = 500.000. La atención alterna tres capas con ventana deslizante de 2.048 tokens por cada capa de atención completa, un patrón diseñado para reducir el coste del KV cache en contextos largos.

La torre de visión tiene 50 capas, tamaño oculto de 1.536, tamaño intermedio de 8.960 y parches de 14x14 píxeles. El borrador DFlash2, empleado para decodificación especulativa, dispone de 5 capas, tamaño de bloque 16 y toma características de las capas de destino 2, 14, 26, 38 y 50 del modelo principal. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización de origen fue realizada por Ora Computing sobre el modelo de Meta. En la conversión a NInfer v4 se mantuvieron los pesos cuantizados de texto, mientras que la torre de visión conserva tensores MXFP8, NVFP4 y BF16, y el borrador conserva pesos NVFP4. El registro por tensor está incluido en el fichero `.conversion.json`.

## Capacidades
- Generación de texto e inferencia multimodal: acepta entradas de texto e imagen (pipeline `image-text-to-text`) y se describe como capaz de leer vídeo.
- Razonamiento y matemáticas, con modo de razonamiento configurable mediante `--reasoning-effort`.
- Generación y finalización de código, evaluada con MBPP+ y LiveCodeBench v6.
- Uso de herramientas (tool calling / function calling), evaluado con BFCL en turno único y multiturno y con tau2-bench retail.
- Seguimiento de instrucciones en contexto largo (evaluado con IFEval).
- Contextos extensos: hasta 262.144 tokens en el perfil incluido y 1.048.576 posiciones máximas en el modelo original.
- Decodificación especulativa integrada mediante el borrador DFlash2 para aumentar el rendimiento.

## Casos de uso
- Análisis de documentación con imágenes: procesar informes, facturas o páginas escaneadas combinando OCR visual y razonamiento de texto en una sola petición, aprovechando la torre de visión integrada.
- Atención al cliente automatizada: gestionar conversaciones multiturno con un contexto de hasta 262.144 tokens, lo que permite mantener historiales largos sin resumir, con soporte de function calling validado en BFCL y tau2-bench.
- Asistentes de código en IDE: finalización y generación con métricas de MBPP+ (94,2) y LiveCodeBench v6 (90,1) muy cercanas al modelo original, ejecutables en una GPU de 16 GB.
- Agentes que encadenan herramientas: el rendimiento en BFCL multiturno (63,8) habilita flujos de varios pasos con llamadas a APIs y razonamiento sobre resultados intermedios.
- Razonamiento matemático y científico: resolver problemas de competición y preguntas de GPQA Diamond en entornos con una única GPU de 16 GB, gracias al modo de razonamiento configurable.
- Análisis de vídeo e imagen en el borde: con el perfil incluido y la torre de visión en modo overlay, se pueden analizar clips o imágenes en estaciones de trabajo con GPU de 16 GB sin servidor remoto.
- Evaluación de precisión de cuantizaciones: el registro de conversión y los checksums permiten reproducir y comparar el comportamiento de la cuantización de 3,08 bpw frente a alternativas de mayor precisión.

## Benchmarks y rendimiento
Las berikutas cifras fueron medidas por Ora Computing sobre el GGUF de origen en llama.cpp y no se han repetido en NInfer. Los valores son porcentajes; cuanto mayor, mejor.

| Benchmark | Original (BF16) | Ora 3.1bpw |
|---|---:|---:|
| IFEval (prompt-level strict) | 89,5 | 91,1 |
| MBPP+ (pass@1) | 94,2 | 94,2 |
| AIME26 (avg@8) | 97,9 | 97,5 |
| GPQA Diamond (avg@8) | 90,1 | 88,5 |
| LiveCodeBench v6 (avg@4) | 89,6 | 90,1 |
| tau2-bench retail (avg@4) | 86,8 | 85,3 |
| BFCL single-turn | 79,1 | 78,7 |
| BFCL multi-turn | 62,1 | 63,8 |
| Retención de precisión media | 100% | 100,1% |

Ora indica que la retención media del 100,1% es ruido y que la única diferencia superior a dos errores estándar es GPQA Diamond (1,6 ± 0,7 puntos por debajo del original). No se han publicado resultados de benchmarks propios de NInfer en la información disponible.

## Requisitos de hardware
- VRAM: el perfil incluido está diseñado para una GPU de 16 GB, con un fichero de pesos de 13,37 GiB y KV cache en formato `rk8v4`. El estado de embeddings se aloja en host y la torre de visión se carga en modo overlay.
- Memoria de sistema: 2,5 GiB de RAM de host para la tabla de tokens, más memoria adicional si la GPU tiene menos VRAM para alojar la torre de visión.
- GPU recomendadas: cualquier NVIDIA compatible con CUDA 13.4; para GPUs Pascal y Volta existe la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda12.9`. No se detallan modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Cabida en GPU de consumo: sí, en tarjetas con 16 GB de VRAM o más. Para tarjetas con menos memoria debe ajustarse `max-context` o `kv-dtype`.
- Opciones de despliegue: exclusivamente NInfer-all (binario `ninfer` para inferencia puntual y `ninfer-serve` con fichero INI de configuración; build 2026-12-27.13 o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9`). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El perfil usa un borrador DFlash2 para decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento frente a ellos. Como referencia del propio linaje, el modelo original Muse Glimmer 1.5 30B en BF16 y su versión NVFP4 de Meta figuran como origen de los componentes de visión y del borrador, pero no se ofrecen sus métricas de VRAM ni de rendimiento.

## Limitaciones y advertencias
- Compatibilidad restringida: el artefacto solo funciona con NInfer-all y un build concreto (2026-12-27.13 o posterior). No se puede cargar en motores de inferencia estándar.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base de Meta y de la cuantización de Ora Computing, ya que el artefacto hereda de ambos.
- Precisión: la cuantización a 3,08 bits por peso introduce degradación medible en GPQA Diamond (1,6 puntos menos que BF16). Las tareas de razonamiento científico son las más sensibles.
- Contexto: el máximo de 262.144 tokens corresponde al perfil de lanzamiento; ampliarlo a los 1.048.576 del modelo original exige más VRAM y no está validado en este artefacto.
- Idiomas: no se especifican los idiomas soportados; no hay garantía de calidad multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o tasas de alucinación en la información disponible.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Rendimiento: las cifras de benchmarks proceden de llama.cpp sobre el GGUF de origen y no se han reproducido en NInfer, por lo que el rendimiento real en este runtime puede diferir.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el 27 de diciembre de 2026; se trata de un artefacto reciente sin validación comunitaria. Los checksums y el registro de conversión permiten verificar la integridad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-Ora-3.1bpw-NInfer-all
- Pesos NInfer v4: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-Ora-3.1bpw-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-Ora-3.1bpw-ninferall-v4.ninfer
- Registro de conversión: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-Ora-3.1bpw-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-Ora-3.1bpw-ninferall-v4.ninfer.conversion.json
- Checksums: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-Ora-3.1bpw-NInfer-all/blob/main/SHA256SUMS
- GGUF de origen (Ora Computing): https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
