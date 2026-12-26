# Xylolabs/Hy4.1-flash-Strata

## Resumen

Hy4.1-flash-Strata es una cuantización en formato GGUF del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs. El modelo original es un transformador híbrido denso/MoE de 220.000 millones de parámetros totales (incluidos 64.000 millones de parámetros Engram) con unos 12.000 millones de parámetros activos por token, que acepta de forma nativa entradas de texto e imagen y genera texto con una ventana de contexto de hasta 1 millón de tokens.

La ficha se centra en la variante cuantizada Strata de Xylolabs, disponible en dos tamaños: Q4_K_M (160,9 GB) e IQ2_AH (124,8 GB). Ambos archivos son más pequeños que los equivalentes de AngelSlim para el mismo esquema de cuantización y presentan una divergencia KL menor respecto a los pesos BF16 originales de Tencent.

El interés de esta publicación radica en que permite desplegar un modelo de 220B con capacidades de visión y contexto largo en hardware de gama alta (H200 o configuraciones multi-GPU con unos 60-94 GiB de VRAM), manteniendo un rendimiento de generación de 109-117 tokens por segundo con decodificación especulativa mediante el borrador DFly2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso/MoE: 42 capas de backbone lingüístico, 1 capa feed-forward densa y 41 capas MoE con Hyper-Connections de identidad (iHC); acepta texto e imagen |
| Parametros totales | 218.938.353.741 (220B, incluidos 64B de parámetros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Q4_K_M (160,9 GB) e IQ2_AH (124,8 GB) en formato Strata GGUF |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | GGUF (variante Strata) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash presenta un backbone lingüístico de 42 capas compuesto por una capa feed-forward densa y 41 capas MoE, con Hyper-Connections de identidad (iHC) como mecanismo de conexión entre capas. El total de parámetros asciende a 220B, de los cuales 64B corresponden a parámetros Engram (una tabla de 63,4 GB incluida en los archivos de cuantización y compartida sin cambios en la variante IQ2_AH). Solo 12B parámetros están activos por token, lo que reduce el coste computacional por paso de decodificación.

La model card del modelo base menciona mejoras en tres áreas: trabajo de conocimiento cotidiano, desarrollo frontend y computer use. Hy4.1-flash incorpora además el borrador DFly2.1 para decodificación especulativa, que aumenta la tasa de generación de 75 a 109-117 tokens por segundo en un único H200. Los detalles sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multiturno con soporte de ventana de hasta 1M tokens.
- Entrada de imágenes y texto (pipeline image-text-to-text): el modelo acepta fotografías y las integra en la conversación.
- Razonamiento y trabajo de conocimiento cotidiano, según las mejoras destacadas por Tencent.
- Desarrollo frontend: generación de código y componentes de interfaz.
- Computer use: interacción con entornos informáticos (capacidad destacada en la model card del modelo base).
- Idiomas: inglés y chino.
- Integración con agentes: la model card incluye un prompt de inicio rápido para agentes de programación.
- Compatible con endpoints OpenAI (`/v1`) a través del servidor Strata.
- Decodificación especulativa mediante el borrador DFly2.1, que acelera la inferencia.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con hasta 1M tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncamiento.
- Generación de código en producción: su enfoque en desarrollo frontend y su compatibilidad con una API estilo OpenAI permiten integrarlo en pipelines de CI/CD para generar y revisar componentes de interfaz.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con consultas en inglés o chino.
- Agentes de computer use: el modelo puede actuar como núcleo de agentes que interpretan pantallas y ejecutan acciones sobre entornos informáticos, con el borrador DFly2.1 para reducir la latencia en bucles de razonamiento.
- Asistentes bilingües inglés-chino: para equipos con usuarios en ambos idiomas que necesitan respuestas coherentes en una misma interfaz.
- Procesamiento de contexto masivo: análisis de repositorios completos, libros o corpus extensos en una sola pasada gracias a la ventana de 1M tokens.
- Despliegue en servidores H200 con cuantización Q4_K_M: 94 GiB de VRAM y 117 tok/s con decodificación especulativa, adecuado para servicios de chat con imágenes a escala moderada.
- Recherche y experimentación con cuantización: las variantes IQ2_AH reducen la huella a 60 GiB de VRAM, útil para entornos con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

Los únicos datos cuantitativos disponibles son las métricas de fidelidad de la cuantización frente a los pesos BF16 originales de Tencent:

| Cuantizacion | Tamano | Mean KL | Top-1 (%) |
|---|---|---|---|
| Xylolabs Q4_K_M | 160,9 GB | 0,0208 | 97,55 |
| AngelSlim Q4_K_M | 168,3 GB | 0,0269 | 96,98 |
| Xylolabs IQ2_AH | 124,8 GB | 0,2119 | 91,16 |
| AngelSlim IQ2_AH | 135,0 GB | 0,2869 | 89,25 |
| AngelSlim IQ2_CH | 126,1 GB | 0,3164 | 88,62 |

La divergencia KL se mide respecto a los pesos BF16 de Tencent (0 es idéntico). Los tamaños incluyen la tabla Engram de 63,4 GB, que es el archivo de AngelSlim sin cambios.

Rendimiento en un único NVIDIA H200 con el borrador DFly2.1:

| Cuantizacion | Velocidad con DFly2.1 | Velocidad sin DFly2.1 |
|---|---|---|
| Q4_K_M | 117 tok/s | 77 tok/s |
| IQ2_AH | 109 tok/s | 75 tok/s |

Los resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) están en el archivo BENCHMARKS.md del repositorio; no se han incluido en la información disponible.

## Requisitos de hardware

- VRAM estimada y uso real documentado:
  - Q4_K_M: 94 GiB de GPU y 93 GiB de RAM en un H200; descarga de 163 GB.
  - IQ2_AH: 60 GiB de GPU y 58 GiB de RAM en un H200; descarga de 127 GB.
- GPU recomendadas: NVIDIA H200 como referencia documentada. Otras GPU de gama alta (H100, B200) no tienen datos proporcionados, aunque el uso de memoria indicado sugiere que ninguna GPU consumer (RTX 4090, 24 GB) puede albergar ninguno de los dos archivos en un solo dispositivo.
- Despliegue: el repositorio incluye `serve.sh`, que descarga el modelo, el proyector de imagen, el borrador DFly2.1 y Strata v0.2.44, y levanta un servidor en `http://127.0.0.1:8080/` con API OpenAI en `/v1`. Requiere Linux x86-64, GPU NVIDIA y CUDA 13.
- Frameworks alternativos: no se han detallado en la información disponible para esta variante Strata; el modelo base menciona vLLM, SGLang, Transformers y API compatible con OpenAI.
- Latencia: la primera imagen tras un arranque tarda aproximadamente un minuto.
- Throughput: 117 tok/s (Q4_K_M) y 109 tok/s (IQ2_AH) con DFly2.1 en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Strata (Xylolabs) | 220B totales, 12B activos | 1M tokens | Tencent Hy License 1.0 | GGUF Strata (Q4_K_M, IQ2_AH) | Hugging Face |
| Hy4.1-flash (Tencent) | 220B totales, 12B activos | 1M tokens | Tencent Hy License 1.0 | BF16 (base) | Hugging Face, ModelScope, AtomGit |
| Hy4.1-flash cuantizado (AngelSlim) | 220B totales, 12B activos | 1M tokens | Tencent Hy License 1.0 | GGUF (Q4_K_M, IQ2_AH, IQ2_CH) | En la comparativa de la model card |

No se dispone de comparativas con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay información disponible sobre sesgos evaluados. El modelo está entrenado principalmente para inglés y chino, por lo que su rendimiento en castellano no está documentado.
- Alucinación: la cuantización IQ2_AH presenta una divergencia KL de 0,2119 y un Top-1 del 91,16 %, inferior al Q4_K_M (0,0208 y 97,55 %); en tareas sensibles a la precisión, el Q4_K_M es la opción recomendada.
- Idiomas: solo se declaran inglés y chino; no se proporcionan datos de calidad para otros idiomas.
- Licencia: Tencent Hy License, Version 1.0 (license: other). Las restricciones concretas de uso comercial no se detallan en la información proporcionada; consulte el archivo LICENSE y NOTICE del repositorio.
- Memoria: ningún archivo cabe en GPU consumer; el despliegue requiere al menos 60 GiB de VRAM (IQ2_AH) o 94 GiB (Q4_K_M) según los datos en H200.
- Hardware y SO: el script de arranque requiere Linux x86-64, GPU NVIDIA y CUDA 13.
- Latencia inicial: la primera petición de imagen tras un arranque tarda alrededor de un minuto.
- Repositorio recién publicado: 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Modelo base (README en chino): https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Sitio oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub de Tencent: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Strata v0.2.44 (release): https://github.com/Niko1221/Strata/releases/tag/v0.2.44
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Otras variantes de Hy4.1-flash de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF · https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4 · https://huggingface.co/Xylolabs/Hy4.1-flash-INT4 · https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt · https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw · https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit · https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit · https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit · https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw · https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw · https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Benchmark file: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata/blob/main/BENCHMARKS.md
