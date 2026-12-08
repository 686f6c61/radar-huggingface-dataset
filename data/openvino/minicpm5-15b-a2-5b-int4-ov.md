# OpenVINO/MiniCPM5-15B-A2.5B-int4-ov

## Resumen

MiniCPM5-15B-A2.5B-int4-ov es la conversión al formato OpenVINO IR del modelo MiniCPM5-15B-A2.5B desarrollado por OpenBMB, con los pesos comprimidos a INT4 mediante NNCF (Neural Network Compression Framework). Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, disenado para generación de texto y conversación.

El modelo original emplea un enfoque MoE que permite activar solo una fracción de los parámetros en cada paso de inferencia, reduciendo el coste computacional manteniendo una capacidad de representación propia de un modelo de mayor tamano. Esta versión cuantizada a INT4 reduce el peso del repositorio hasta los 8,4 GB, lo que facilita su despliegue en hardware de consumo y en entornos con aceleración Intel.

La relevancia de esta ficha radica en que se trata de una versión experimental (no plenamente validada con OpenVINO) que requiere versiones de desarrollo de Optimum Intel y OpenVINO GenAI, e incluye una innovación destacable: un mecanismo de prefetch de expertos (LES) que permite descargar parcialmente los pesos MoE a memoria secundaria cuando la VRAM es limitada, prediciendo qué expertos serán necesarios a continuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 15B (aproximado, segun nombre del modelo) |
| Parametros activos | 2.5B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4_ASYM (expertos enrutados y embeddings de tokens, group_size 128); INT8_ASYM (resto de capas, group_size -1); ratio 1.0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (comprimido con NNCF); incluye les_predictor.safetensors opcional |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts con 15.000 millones de parámetros totales y 2.500 millones de parámetros activos por token. La capa MoE enruta cada token hacia un subconjunto de expertos, de modo que solo una fracción de los pesos se computa en cada paso, lo que reduce el coste de inferencia en comparación con un modelo denso del mismo tamano total. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

La conversión a OpenVINO IR aplica compresión de pesos mediante `nncf.compress_weights` con cuantización asimétrica: INT4 para los expertos enrutados y los embeddings de tokens (group_size 128) e INT8 para el resto de capas (group_size -1). Adicionalmente, el repositorio incluye un predictor de prefetch de expertos (`les_predictor.safetensors`), adaptado del predictor de OpenBMB bajo licencia Apache 2.0, que permite el offload parcial de pesos MoE a memoria del sistema y su precarga anticipada en GPU, reindexando los tensores BF16 originales.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y generación de código (capacidades propias del modelo base, no detalladas en la model card de la conversión).
- Soporte de plantilla de chat (`apply_chat_template`) para formateo de mensajes con roles.
- Despliegue en CPU y GPU mediante OpenVINO GenAI y Optimum Intel.
- Prefetch de expertos (LES) para entornos con VRAM limitada, con offload parcial de pesos MoE.
- Compatibilidad con caché KV cuantizada (i8) en GPU, con cuantización por token de la caché de claves.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Despliegue en CPU sin GPU dedicada: la conversión INT4 a OpenVINO IR permite ejecutar un modelo MoE de 15B en servidores con CPU Intel mediante OpenVINO GenAI, usando el dispositivo `CPU` del pipeline, lo que resulta adecuado para entornos sin acelerador gráfico.
- Inferencia en GPU de consumo con VRAM limitada: gracias al offload de expertos con LES y `OFFLOAD_RATIO=50`, se puede ejecutar el modelo en GPUs con memoria insuficiente para alojar los 8,4 GB de pesos completos, precargando los expertos predichos.
- Asistentes conversacionales en inglés y chino: el modelo soporta plantillas de chat con roles y generación multi-turno, adecuado para chatbots bilingües en esos dos idiomas.
- Prototipado rápido con Optimum Intel: la integración con `OVModelForCausalLM` permite cargar el modelo con la API de Transformers y generar texto con pocas líneas de código, útil para validación de ideas.
- Evaluación de cuantización INT4 en MoE: investigadores pueden comparar el comportamiento de esta versión INT4 frente al modelo base BF16 para estudiar el impacto de la compresión asimétrica en expertos enrutados.
- Integración en pipelines de generación de código o texto sobre infraestructura Intel: el formato OpenVINO IR facilita el despliegue en entornos con CPUs Intel y GPUs integradas o discretas compatibles con OpenVINO.
- Experimentación con caché KV cuantizada: la configuración `KV_CACHE_PRECISION="i8"` con `KEY_CACHE_QUANT_MODE="BY_TOKEN"` permite estudiar el equilibrio entre precisión y consumo de memoria en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,4 GB en INT4; con caché KV en i8 y overhead del runtime, se estima un consumo superior a los 8,4 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la model card; el pipeline soporta el dispositivo `GPU` de OpenVINO, compatible con GPUs Intel (integradas y Arc) y potencialmente otras aceleradas por OpenVINO.
- Cabe en GPU de consumo: sí, en principio, dado el tamano de 8,4 GB en INT4, aunque no se confirma qué modelos concretos; el mecanismo LES con `OFFLOAD_RATIO=50` está pensado precisamente para GPUs con VRAM insuficiente.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`) y Optimum Intel (`OVModelForCausalLM`); requiere OpenVINO nightly 2027.0.0.dev20261202 o superior y Optimum Intel desde la rama `main`.
- CPU: soportada de forma nativa; en CPU no se soporta caché KV i8 (solo en GPU).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-int4-ov (este) | 15B | 2.5B | no disponible | apache-2.0 | OpenVINO IR INT4 | Version experimental, requiere OpenVINO nightly |
| MiniCPM5-15B-A2.5B (base) | 15B | 2.5B | no disponible | apache-2.0 | safetensors (BF16) | Modelo original de OpenBMB, sin cuantizar |
| MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF | 15B | 2.5B | no disponible | apache-2.0 | GGUF Q4_K_M | Version GGUF con predictor de prefetch de OpenBMB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como EXPERIMENTAL: no ha sido plenamente validado con OpenVINO y depende de versiones de desarrollo de Optimum Intel y OpenVINO GenAI, lo que implica riesgo de inestabilidad o cambios de API.
- Requiere OpenVINO nightly 2027.0.0.dev20261202 o superior y Optimum Intel desde la rama `main`; no funciona con versiones estables publicadas.
- En GPU, la caché KV por defecto (u4) puede hacer poco fiables las llamadas a herramientas; se recomienda usar caché i8, que no está soportada en CPU.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- La cuantización INT4 asimétrica en expertos puede degradar la calidad respecto al modelo BF16 original; no se han publicado evaluaciones cuantitativas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del artefacto y la dependencia de versiones nightly deben tenerse en cuenta en producción.
- El predictor LES se distribuye como archivo separado (`les_predictor.safetensors`) y su uso requiere la pre-release Beta2 de OpenVINO en un entorno separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-15B-A2.5B-int4-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Predictor de prefetch de OpenBMB (GGUF): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Documentación del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guía de optimización de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Documentación de inferencia con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
