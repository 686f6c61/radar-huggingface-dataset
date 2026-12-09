# Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark

## Resumen

Qwen3.8-Flash-Next NVIDIA Hybrid es un checkpoint multimodal de la familia Qwen 3.8, publicado por el usuario Shinrali como integración comunitaria sobre el modelo oficial `nvidia/Qwen3.8-Flash-Next-NVFP4`. El modelo resuelve el problema de desplegar un modelo de lenguaje y visión de gran tamaño en hardware con memoria unificada limitada, concretamente una única NVIDIA DGX Spark con 128 GB de memoria unificada (GB10). Para ello combina cuantizaciones mixtas: expertos enrutados en NVFP4 (W4A4), 300 capas lineales laterales en FP8 E4M3 por bloques y una `lm_head` en BF16.

El checkpoint tiene 118.434.281.107 parámetros reales según los safetensors, una ventana de contexto nativa de 262.144 tokens y soporte de entradas de texto, imagen y fotogramas de vídeo muestreados. No es un lanzamiento oficial de NVIDIA ni de Qwen: es una integración de terceros que requiere una versión parcheada de vLLM, ya que la versión estándar no carga este checkpoint de precisión mixta.

Su relevancia actual radica en que demuestra que un modelo de esta escala puede ejecutarse en un único nodo de memoria unificada con decodificación especulativa (MTP) y caché KV en FP8, con métricas publicadas de latencia y throughput. La model card advierte que las mediciones de velocidad y precisión más recientes corresponden a la variante con `lm_head` en FP8, no a este checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE), atención QSA y decodificación especulativa MTP; derivada de Qwen3.8-Flash-Next |
| Parametros totales | 118.434.281.107 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; perfil YaRN de 500.000 tokens en el runtime de referencia |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados), FP8 E4M3 por bloques (300 lineales GDN/QSA/shared-expert), BF16 (`lm_head`, `in_proj_ba`, normas, puertas, hiperconexiones), FP8 E4M3 para tabla PLE/n-gram con mmap en NVMe |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (repositorio de 128,9 GB); librería vLLM |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial `nvidia/Qwen3.8-Flash-Next-NVFP4` y conserva su procesador multimodal y su arquitectura, incluyendo entradas de texto, imagen y vídeo. La conversión sustituye el bloque de expertos MTP en FP8 de NVIDIA por un donante NVFP4 por experto de Inferact, convierte 300 lineales laterales GDN/QSA/shared-expert a FP8 E4M3 por bloques y mantiene la `lm_head` objetivo completa en BF16. Los expertos enrutados principales permanecen en NVFP4 W4A4, mientras que parámetros sensibles como normas, puertas, `in_proj_ba` y las hiperconexiones se conservan en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la combinación de precisión mixta con decodificación especulativa MTP: el modelo objetivo verifica cada token especulativo, con una tasa de aceptación MTP medida del 50,44 % en la variante FP8 y del 33,73 % ponderada en las pruebas de 100K de este checkpoint BF16. El runtime de referencia usa MTP 3, un vocabulario borrador reducido de 65.536 tokens, top-k determinista en QSA, caché de prefijos y estado recurrente en BF16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de 262.144 tokens.
- Comprensión de imágenes y de fotogramas de vídeo muestreados, con pipeline `image-text-to-text`.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think), aunque la model card indica que el modo de pensamiento de las pruebas no se registró.
- Decodificación especulativa MTP con verificación por el modelo objetivo.
- Caché KV en FP8 E4M3 (9 GiB) en la variante FP8-target-head, con estado recurrente en BF16.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el modelo puede ingerir contratos, informes técnicos o expedientes con figuras intercaladas gracias a su contexto de 262.144 tokens y a su entrada multimodal, resumiendo y respondiendo preguntas sobre el contenido completo en una sola pasada.
- Análisis de vídeo muestreado para moderación o catalogación: al aceptar fotogramas de vídeo junto con texto, permite describir escenas, extraer etiquetas y responder preguntas sobre secuencias sin necesidad de un pipeline separado de visión.
- Asistencia técnica sobre bases de código y manuales extensos: la ventana de contexto permite incluir repositorios o documentación completa y mantener conversaciones multi-turno con referencias cruzadas entre ficheros.
- Despliegue en un único nodo DGX Spark para prototipado: con 128 GB de memoria unificada y el runtime parcheado, un equipo puede ejecutar el modelo en local sin clúster multi-GPU, útil para laboratorios con presupuesto de infraestructura limitado.
- Evaluación de cuantización mixta en investigación: el checkpoint sirve como referencia BF16 para comparar contra la variante FP8 y medir el impacto de la precisión en la calidad, con un conjunto local de 162 casos.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la caché de prefijos y el contexto largo reducen el coste de reinyectar documentos repetidos en consultas sucesivas.
- Transcripción y descripción de capturas o paneles de interfaz: la combinación de visión y texto permite generar descripciones accesibles y documentación a partir de imágenes de producto.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden a una única DGX Spark GB10 con 128 GB de memoria unificada, vLLM parcheado, MTP 3, vocabulario borrador de 65.536 tokens, top-k determinista en QSA, KV y estado recurrente en BF16, perfil YaRN de 500.000 tokens y caché de prefijos.

| Perfil | Prefill 8K (tok/s) | Decode 8K (tok/s) | Prefill 100K (tok/s) | Decode 100K (tok/s) |
|---|---:|---:|---:|---:|
| Este checkpoint (lm_head BF16) | 2303,64 | 24,77 | 2129,24 | 25,92 |
| Derivado con lm_head FP8 | 2233,42 | 27,34 | 2141,79 | 28,11 |

En las tres ejecuciones de 100K de este checkpoint, el tiempo extremo a extremo medio fue de 66,88 s con una aceptación MTP ponderada del 33,73 %. Cargó 73,89 GiB de pesos y perfiló una reserva KV de 19,73 GiB / 721.556 tokens.

La variante FP8-target-head, con un perfil de runtime distinto (nightly fijada `0cbac6cd1305f710e12193596b27488397bcb205`, vLLM `0.30.1rc1.dev558+g0cbac6cd1`, KV FP8 E4M3 de 9 GiB), midió 42,66 tok/s en decodificación, 2,753 s de TTFT, 2.974,94 tok/s de entrada efectiva, 50,44 % de aceptación MTP y 14,733 s extremo a extremo con 8K de entrada y 512 de salida, temperatura 0 y concurrencia 1. Una prueba sintética de contexto largo alcanzó 254.140 tokens con 48/48 aciertos con el modo de pensamiento desactivado. La model card subraya que estos resultados pertenecen a la variante FP8 y no a una reevaluación de este checkpoint BF16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el checkpoint cargó 73,89 GiB de pesos en el runtime de referencia; el repositorio ocupa 128,9 GB en disco.
- Hardware validado: una NVIDIA DGX Spark GB10 con 128 GB de memoria unificada.
- GPU de consumo: no hay datos publicados sobre ejecución en RTX 4090 u otras GPU de consumo; el tamaño de pesos hace improbable su ajuste en tarjetas de 24 GB sin cuantización adicional.
- El proyecto publica además un resultado en RTX PRO 6000 bajo WSL2, pero corresponde a la variante recomendada con `lm_head` FP8, no a este checkpoint BF16.
- Despliegue: vLLM parcheado con la revisión fijada y el manifiesto de parches del repositorio de GitHub; la versión estándar de vLLM no carga el checkpoint. El repositorio incluye también una ruta para SGLang v0.5.20, sin garantía de equivalencia byte a byte entre backends.
- Caché KV: FP8 E4M3 de 9 GiB en la variante FP8-target-head; BF16 en este checkpoint, con una reserva medida de 19,73 GiB / 721.556 tokens.
- Throughput y latencia: ver la tabla de benchmarks; en decodificación se sitúa entre 24,77 y 28,11 tok/s según variante y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Shinrali, lm_head BF16) | 118,4 mil millones | 262.144 nativos | nvidia-open-model-license | Hugging Face, 30 descargas | Referencia BF16 y rollback; requiere vLLM parcheado |
| Derivado FP8 lm_head (Shinrali) | no disponible | 262.144 nativos | nvidia-open-model-license | Hugging Face | Carril rápido validado; 42,66 tok/s decode en la nightly |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | nvidia-open-model-license | Hugging Face (NVIDIA) | Checkpoint base oficial; sin las conversiones de este proyecto |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA ni de Qwen; es una integración comunitaria sin soporte de los autores originales.
- Requiere una versión parcheada de vLLM y una revisión concreta; la versión estándar no carga el checkpoint.
- Las métricas de velocidad y precisión más recientes (42,66 tok/s, 48/48 en contexto largo) corresponden a la variante FP8-target-head, no a este checkpoint BF16.
- Los resultados de los 162 casos locales no se repitieron en la nightly nueva; no hay prueba de equivalencia de calidad entre variantes.
- Una única ejecución correcta en contexto largo no demuestra ausencia de errores en ventanas de 254K tokens.
- Las mediciones son específicas del checkpoint y de la carga de trabajo; no deben extrapolarse a otro hardware.
- La licencia nvidia-open-model-license impone condiciones para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática en la documentación disponible.
- El modo de pensamiento y los recuentos de caché no se registraron en las pruebas de velocidad, lo que limita la reproducibilidad exacta.
- El repositorio ocupa 128,9 GB y requiere almacenamiento NVMe para la tabla PLE con mmap en tiempo de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark
- Checkpoint base oficial: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante FP8 lm_head: https://huggingface.co/Shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-FP8-LMHead-Single-Spark
- Repositorio fuente y runtime: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark
- Colección de releases: https://huggingface.co/collections/Shinrali/qwen38-flash-next-nvidia-hybrid-for-dgx-spark-6aa603b1e29d415b0d8d8ebd
- Informe de benchmark nightly FP8 KV: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/docs/NIGHTLY-FP8-KV-2026-10-05.md
- Receta Compose con imagen oficial y parches: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/recipes/vllm-nightly-fp8-mmap/README.md
- Export numérico saneado: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/benchmarks/nightly-fp8-kv-speed-2026-10-05.json
- Guía de compilación desde fuente: https://github.com/shinrali/Qwen3.8-Flash-Next-NVIDIA-Hybrid-Single-Spark/blob/main/docs/BUILD-FROM-SOURCE.md
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
