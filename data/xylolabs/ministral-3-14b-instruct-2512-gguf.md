# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512-GGUF es una conversión a formato GGUF del modelo Ministral-3-14B-Instruct-2512-BF16 publicado por Mistral AI, realizada por Xylolabs y optimizada para su uso con llama.cpp en CUDA, Metal o CPU. El modelo original tiene 13.506.073.600 parámetros (aproximadamente 13,5 mil millones) y está orientado a generación de texto conversacional, con soporte de plantilla de chat mediante `--jinja`.

La relevancia de esta versión radica en que empaqueta los pesos en cuantizaciones calibradas con un fichero imatrix (14,84 MB), lo que permite ejecutar el modelo en GPUs de 12 GB o más y en Macs con Apple Silicon manteniendo contextos de hasta 64K tokens, con una divergencia KL media de 0,011683 frente al BF16 original sobre WikiText-2 y un 94,529% de acuerdo top-1. El repositorio ocupa 7,4 GB y la cuantización principal IQ4_XS-imat pesa 7,411 GB.

La ficha se centra en la versión GGUF distribuida por Xylolabs bajo licencia Apache 2.0, que hereda la licencia del modelo base de Mistral AI. El modelo está etiquetado como text-only y declara soporte para inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la informacion disponible) |
| Parametros totales | 13.506.073.600 (aproximadamente 13,5B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 64K tokens segun la model card (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; cuantizacion destacada IQ4_XS-imat (7,411 GB); existen mas variantes en BENCHMARKS.md |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); modelo base en BF16 |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 |
| Pipeline | text-generation |
| Tamano del repositorio | 7,4 GB |
| Descargas | 3.172 |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion GGUF del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16. La model card de Xylolabs no documenta la arquitectura interna, el numero de capas, la dimension de atencion ni la composicion del dataset de entrenamiento del modelo original; unicamente indica que se convirtieron los pesos a GGUF y se cuantizaron, generando un fichero imatrix de 14,84 MB que actua como sidecar para la calibracion.

La innovacion tecnica de esta distribucion es la cuantizacion calibrada con imatrix: segun la tabla de precision frente a BF16, la variante IQ4_XS-imat obtiene una divergencia KL de 0,011683 en WikiText-2 con un 94,529% de acuerdo top-1, y en un conjunto held-out de 0,011220 KL con 94,784% top-1. El repositorio permite ejecutar la plantilla de chat con `--jinja` y ofrece un script de inicio con `llama-cli -m Ministral-3-14B-Instruct-2512-IQ4_XS-imat.gguf --jinja -c 8192 -ngl 99`, compatible con `llama-server`.

No se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento (numero de tokens, composicion), tecnicas de alineacion como RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat aplicable mediante `--jinja` en llama.cpp.
- Inferencia local en CUDA, Metal y CPU a traves de llama.cpp y `llama-server`.
- Ejecucion con contextos de hasta 64K tokens segun la model card (ejemplo de 8K en el quickstart).
- Soporte multilingue limitado a los idiomas declarados: ingles y coreano.
- Modelo text-only: no se declaran capacidades de vision, audio ni multimodalidad.
- Etiquetado como compatible con endpoints (`endpoints_compatible`), lo que permite su exposicion mediante API.
- No se documentan explicitamente capacidades de tool calling, function calling, agentes ni razonamiento de multiples pasos o modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede gestionarse con llama.cpp y `--jinja` para mantener conversaciones multi-turno y encaja en GPUs de 12 GB con la cuantizacion IQ4_XS-imat.
- Despliegue en Mac con Apple Silicon: la model card indica compatibilidad con Metal y modelos de Apple Silicon, ideal para desarrollo sin GPU dedicada.
- Prototipado de APIs de texto mediante `llama-server`, exponiendo el modelo como endpoint HTTP compatible con las herramientas de llama.cpp.
- Generacion de texto en ingles y coreano en entornos donde se requiera privacidad de datos, al ejecutarse completamente en local.
- Desarrollo de agentes y asistentes en memoria limitada: el peso de 7,4 GB en IQ4_XS permite cargar el modelo en la misma GPU que otras cargas de trabajo, aunque no se documentan capacidades especificas de agentes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 que permiten seleccionar la variante adecuada segun la calidad tolerada y la VRAM disponible.
- Flujos de generacion de texto integrados en plataformas de inferencia que aceptan GGUF (llama.cpp, `llama-server`), sin requerir infraestructura de servidores propietaria.

## Benchmarks y rendimiento

La model card proporciona datos de calidad de cuantizacion frente a BF16 original:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS-imat | 7,411 GB | 0,011683 | 94,529% | 0,011220 | 94,784% |

Los datos de benchmarks de tareas (por ejemplo MMLU, HumanEval o GSM8K) no se han publicado en la informacion disponible. Existen graficas de KL media y acuerdo top-1 frente al tamano del fichero en la model card, y un fichero `BENCHMARKS.md` con todas las variantes y competidores, pero sus valores numericos no estan incluidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica que la cuantizacion IQ4_XS-imat (7,4 GB) cabe en GPUs de 12 GB o mas y en Macs con Apple Silicon, con contextos de hasta 64K tokens.
- GPU recomendadas: compatibles CUDA (por ejemplo, cualquier GPU NVIDIA con 12 GB o mas para la variante IQ4_XS-imat); no se listan modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Consumer GPUs: si, en GPUs de 12 GB o superiores; la model card no detalla una lista concreta.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-cli` y `llama-server`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-GGUF (Xylolabs) | 13,5B | Hasta 64K | Apache 2.0 | Repositorio GGUF en Hugging Face | Cuantizacion IQ4_XS-imat calibrada con imatrix; 7,4 GB |
| Ministral-3-14B-Instruct-2512-BF16 (Mistral AI) | 13,5B | No disponible | Apache 2.0 | Repositorio BF16 en Hugging Face | Pesos originales sin cuantizar; referencia de calidad |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma familia o tamano (por ejemplo, otros instruct de 12-14B) con datos suficientes para una comparativa rigurosa de rendimiento, disponibilidad y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo cuantizado pueden amplificarse sesgos del modelo original.
- Riesgo de alucinacion: no se proporcionan evaluaciones especificas de alucinacion; al ser un modelo generativo de texto se recomienda validacion externa en produccion.
- Idiomas: la model card declara unicamente ingles y coreano, por lo que no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: aunque se indica soporte de 64K, no hay datos publicados sobre caida de calidad en contextos largos.
- Restricciones de licencia: Apache 2.0 en la conversión GGUF y en el modelo base, lo que permite uso comercial y modificacion con las obligaciones de atribucion y notificacion habituales de la licencia.
- Calidad de cuantizacion: la variante IQ4_XS-imat supone una divergencia KL media de 0,011683 frente a BF16 sobre WikiText-2; para tareas sensibles puede requerirse una cuantizacion superior.
- Rendimiento en hardware: los requisitos concretos de GPU (modelos de NVIDIA) y el rendimiento en latencia no estan documentados.
- Compatibilidad de llama.cpp: se recomienda el commit indicado o posterior para evitar incompatibilidades con la plantilla `--jinja` y los ficheros imatrix.
- El modelo es text-only: no debe asumirse soporte multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base (Mistral AI): https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Sidecar imatrix: `Ministral-3-14B-Instruct-2512.imatrix` (14,84 MB)
