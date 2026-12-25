# OrtariaCore/Glimmer-3090-GGUF

## Resumen

Glimmer-3090-GGUF es un repositorio de cuantizaciones GGUF del modelo Muse-Glimmer-1.5-30B (desarrollado por Meta) preparado por OrtariaCore para ejecutarse en una única GPU RTX 3090. No se trata de un modelo nuevo ni de una cuantización propia: los archivos GGUF son copias sin modificar de las versiones publicadas por Unsloth (modelo y drafter) y por Meta (proyector de visión), alojadas aquí para garantizar la disponibilidad de los archivos exactos utilizados en las pruebas del motor Glimmer-3090.

El valor diferencial del repositorio es el motor de inferencia asociado, disponible en GitHub, que combina decodificación especulativa con DFlash2, una caché KV cuantizada a Q4_1 en las capas globales y un micro-batch de 2048, logrando incrementos de velocidad de generación del 14-26 % y de prefill del 41-69 % frente a llama.cpp estándar sobre el mismo hardware.

El modelo base tiene 27.854.794.240 parámetros (aproximadamente 30B), soporta visión mediante un proyector multimodal y alcanza contextos de hasta 1M de tokens, lo que lo sitúa como una opción interesante para despliegues locales de largo contexto en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (probado hasta 128K en el motor) |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo), Q4_K_M (drafter DFlash2), INT4 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (transformer, MoE, híbrida, etc.), ni los datos de entrenamiento, número de tokens, composición del dataset o si hubo RLHF/DPO. El repositorio se centra exclusivamente en el despliegue optimizado del modelo ya entrenado.

La innovación técnica destacable está en el motor Glimmer-3090, que aplica decodificación especulativa con un drafter DFlash2 de 1,88 GB (Q4_K_M), caché KV cuantizada a Q4_1 en las capas globales, atención INT8 aproximada y un micro-batch de 2048 tokens. El cargador usa hasta 4 hilos lectores (nunca más de la mitad de los núcleos lógicos), reduciendo el tiempo de carga en frío de 25,4 s a 12,3 s. El modelo soporta entrada de imagen mediante un proyector de visión INT4 de 1,66 GB.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 1M de tokens).
- Capacidad multimodal de visión: procesa imágenes mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` (probado con tablas, gráficos, logos y múltiples imágenes simultáneas).
- Decodificación especulativa integrada mediante DFlash2, acelerando la generación sin cambiar los pesos del modelo.
- Generación de código, prosa, JSON y matemáticas (evaluado en las pruebas de rendimiento del motor).
- Endpoints compatibles (`endpoints_compatible`) para integración con servidores de inferencia.
- Capacidades de agente, tool calling y modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos extensos en local: con hasta 1M de tokens de contexto y ~22,3 GB de VRAM a 128K, el modelo puede procesar contratos, informes o bases de código completas en una sola pasada sobre una RTX 3090.
- Generación de código asistida con contexto de repositorio: la ventana de 128K permite incluir múltiples archivos y dependencias, manteniendo una velocidad de generación de ~108-124 tok/s.
- Procesamiento de capturas y gráficos: el proyector de visión permite extraer datos de tablas, gráficos y logos, útil para digitalización de documentos o automatización de informes.
- Servidor de inferencia personal de bajo coste: el motor Glimmer-3090 ofrece prefill de ~2.000-2.400 tok/s, adecuado para uso interactivo individual o pequeños equipos sobre hardware de consumo.
- Generación de JSON estructurado en pipelines: aunque la ganancia en JSON es menor (-1 % a +8 % según contexto), el modelo mantiene la funcionalidad para salidas estructuradas en integraciones de API.
- Investigación y evaluación de decodificación especulativa: el repositorio incluye resultados reproducibles (16 ejecuciones de páginas web, benchmarks de generación y prefill) útiles para estudiar el impacto de DFlash2 y la cuantización de KV.
- Despliegue en entornos con restricciones de memoria: las cuantizaciones Q4_K_XL (15,7 GB) y Q4_K_M del drafter (1,9 GB) permiten ejecutar un modelo de 30B en 24 GB de VRAM.

## Benchmarks y rendimiento

Rendimiento del motor Glimmer-3090 frente a llama.cpp baseline sobre una RTX 3090, con los mismos archivos GGUF y DFlash2 en ambos lados (temperatura 1, top_p 0.95, top_k 64):

| Generacion (tok/s) | llama.cpp baseline | Glimmer-3090 | Ganancia mediana |
|---|---:|---:|---:|
| 512 | 96,7 | 111,3 | +26 % |
| 8K | 86,7 | 107,9 | +26 % |
| 32K | 79,5 | 112,4 | +21 % |
| 128K (un texto, 2 muestras) | 108,7 | 124,4 | +14 % |

| Prefill (tok/s) | llama.cpp baseline | Glimmer-3090 | Ganancia |
|---|---:|---:|---:|
| 512 | 1.407 | 1.988 | +41 % |
| 8K | 1.537 | 2.408 | +57 % |
| 32K | 1.458 | 2.321 | +59 % |
| 128K | 1.176 | 1.982 | +69 % |

Notas metodológicas: hasta 32K se usaron 12 textos (código, prosa, JSON, matemáticas), 2 muestras cada uno, 384 tokens generados; Glimmer-3090 fue más rápido en 68 de 72 ejecuciones. La configuración no es idéntica: el baseline usa caché KV F16 y `-ub 512`, mientras Glimmer-3090 usa KV Q4_1 en capas globales y `-ub 2048`, por lo que parte de la ganancia de prefill proviene del micro-batch mayor.

Tiempos de carga:

| Arranque hasta servidor listo | Memory-mapped | 4 hilos lectores |
|---|---:|---:|
| Archivo fuera de caché de página (2 ejecuciones) | 25,4 s | 12,3 s |
| Archivo ya en caché (3 ejecuciones, mediana) | 4,6 s | 3,9 s |

En generación de páginas web (4 prompts, 2 semillas), Glimmer-3090 obtuvo mayor tok/s en las 8 páginas y un 12 % menos de tiempo por cada 1.000 tokens.

## Requisitos de hardware

- VRAM estimada: ~22,3 GB con contexto de 128K y proyector de visión activo; el modelo Q4_K_XL ocupa 15,7 GB, el drafter 1,9 GB y el proyector de visión 1,66 GB.
- GPU recomendada: RTX 3090 (24 GB), único hardware probado según el autor.
- Cabe en GPU de consumo: sí, en RTX 3090; otras GPUs no han sido probadas.
- Opciones de despliegue: llama.cpp (base de las pruebas, commit `79513e8`), motor Glimmer-3090 (script `glimmer/serve.sh`), endpoints compatibles. vLLM, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: generación de 108-124 tok/s y prefill de ~2.000-2.400 tok/s según longitud de contexto, en una RTX 3090.
- Carga: 3,9-12,3 s según caché de página, con hasta 4 hilos lectores configurables mediante `LLAMA_LOAD_THREADS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (GGUF Unsloth) | ~30B | hasta 1M | Apache 2.0 | Hugging Face | Mismos pesos sin modificar; baseline de referencia |
| Muse-Glimmer-1.5-30B (GGUF Meta) | ~30B | hasta 1M | Apache 2.0 | Hugging Face | Incluye proyector de visión |
| Glimmer-3090-GGUF (este repo) | ~30B | hasta 1M | Apache 2.0 | Hugging Face | Copias de los anteriores + motor optimizado |

No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, otros 30B cuantizados) en la información proporcionada.

## Limitaciones y advertencias

- Contexto de 1M: en una prueba se recuperaron 14/16 códigos frente a 15/16 con ajustes anteriores; en otra, 5/6 con `--spec-draft-n-max 7` y 6/6 con 15. Para usar kernels antiguos por encima de 262.144 tokens hay que definir `GGML_CUDA_G256_MAX_KV=262144` y `GGML_CUDA_FATTN_INT8_MAX_KV=262144`.
- No es sin pérdidas: la caché KV está cuantizada y la atención INT8 es aproximada. A 128K, la divergencia KL respecto a atención exacta pasó de 0,0715 a 0,0553 en un documento.
- La ganancia en JSON es escasa: -1 % a 512, +8 % a 8K y +12 % a 32K.
- Solo probado en una RTX 3090 bajo Linux; otras GPUs, Windows, vídeo y peticiones en paralelo no han sido evaluadas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse por separado en el modelo base.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe sin verificar el modelo base.
- Licencia Apache 2.0 heredada del modelo original, sujeta además a la política de uso de Meta; revisar antes de uso comercial.
- Los archivos GGUF no son cuantizaciones propias del autor del repositorio: cualquier problema de calidad de los pesos debe reportarse a Unsloth o Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrtariaCore/Glimmer-3090-GGUF
- Motor Glimmer-3090 (GitHub): https://github.com/OrtariaCore/Glimmer-3090
- Instrucciones de compilación y arranque: https://github.com/OrtariaCore/Glimmer-3090#quick-start
- Resultados de páginas web (16 ejecuciones): https://github.com/OrtariaCore/Glimmer-3090/blob/main/glimmer/results/pages.jsonl
- GGUF de Unsloth (modelo y drafter): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de Meta (proyector de visión): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Proyecto Strata: https://github.com/Niko1221/Strata
