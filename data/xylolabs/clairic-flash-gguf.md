# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la version cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9B parametros desarrollado por Cloudflare como fine-tune de Qwen/Qwen3.5-9B orientado a extraccion estructurada de informacion. La conversion y cuantizacion la realiza Xylolabs, que publica el repositorio con multiples niveles de cuantizacion (desde Q2_K hasta Q8_0) junto con el proyector de vision en BF16.

El modelo esta disenado para tareas de image-text-to-text con salida estructurada: procesa imagenes y texto de entrada y devuelve JSON conforme a un esquema definido por el usuario. Es relevante porque permite desplegar en local, via llama.cpp, un modelo multimodal de 9B con soporte de esquemas JSON estrictos y contexto de hasta 256K tokens, algo poco comun en modelos de este tamano.

La cuantizacion va acompanada de un fichero imatrix (8.8 MB) para mejorar la fidelidad de los niveles bajos, y la model card publica metricas de divergencia KL y acuerdo top-1 frente a inferencia en f32 sobre pesos BF16, lo que facilita elegir el compromiso tamano/calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen/Qwen3.5-9B) con codificador de vision |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K tokens segun la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic-flash, un fine-tune de Qwen/Qwen3.5-9B especializado en extraccion estructurada. La arquitectura subyacente es un transformer multimodal con codificador de vision, que permite entrada conjunta de imagen y texto. La model card de esta version GGUF indica que Cloudflare dispone de una cabeza de extraccion tipada ("typed extraction head") y de un bloque de prediccion multi-token no utilizado en el checkpoint; ninguno de los dos se incluye en los ficheros GGUF, por lo que las capacidades de extraccion tipada nativa del modelo original no estan disponibles en esta conversion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se ha realizado con una matriz de importancia (imatrix, fichero `clairic-flash.imatrix.gguf` de 8.8 MB) y la model card reporta metricas de fidelidad (KL y top-1) frente a inferencia f32 sobre pesos BF16, lo que indica que la calibracion se hizo sobre texto mixto.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-9B.
- Entrada multimodal imagen-texto (image-text-to-text) mediante el proyector de vision incluido.
- Salida estructurada conforme a esquema JSON: soporta `response_format` con `json_schema` en llama-server y `--json-schema` en llama-cli.
- Extraccion de informacion estructurada a partir de imagenes y texto, segun la orientacion del modelo base.
- Soporte de modo thinking del modelo base, controlable mediante `--chat-template-kwargs '{"enable_thinking":false}'` en llama.cpp.
- Conversacional (tag `conversational` en el repositorio).
- Compatible con endpoints de llama.cpp (`endpoints_compatible` en los tags).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe la imagen del documento y devuelve un JSON con campos como importe, fecha, emisor y lineas de detalle, validado contra un `json_schema` en llama-server, lo que elimina post-procesado fragil.
- Digitalizacion de formularios escaneados: al soportar image-text-to-text y salida estructurada, se puede convertir un formulario en un objeto JSON tipado para insertarlo directamente en una base de datos.
- Procesamiento de tickets y albaranes en logistica: con contexto de hasta 256K tokens se pueden procesar lotes de documentos en una misma sesion y mantener coherencia entre ellos.
- Extraccion de entidades en documentos legales: identificacion de partes, clausulas y fechas en contratos escaneados, devolviendo un esquema predefinido que alimenta un pipeline de revision.
- Clasificacion y enrutado de correo con adjuntos: el modelo analiza la imagen adjunta y el cuerpo del mensaje y devuelve una categoria y metadatos en JSON, integrable en un flujo de automatizacion.
- Asistente de mesa de ayuda con capturas de pantalla: el usuario envia una captura de error y el modelo extrae el mensaje, el codigo y el contexto en un JSON estructurado para abrir un ticket.
- Despliegue en local o en edge con llama.cpp: al caber en GPUs de 24 GB o en Apple Silicon con cuantizaciones Q4_K_M (5.69 GB) o Q8_0 (9.53 GB), es adecuado para entornos con requisitos de privacidad donde no se pueden enviar documentos a la nube.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a inferencia f32 sobre pesos BF16, medidas sobre texto mixto (KL media y acuerdo top-1):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 9.53 GB | 0.0072 | 97.95% |
| Q6_K | 7.37 GB | 0.0132 | 96.94% |
| Q5_K_M | 6.50 GB | 0.0203 | 95.98% |
| Q4_K_M | 5.69 GB | 0.0293 | 94.72% |
| Q4_K_S | 5.37 GB | 0.0507 | 93.13% |
| IQ4_XS | 5.27 GB | 0.0562 | 92.61% |
| Q3_K_M | 4.69 GB | 0.1636 | 87.62% |
| IQ3_M | 4.48 GB | 0.1510 | 87.25% |
| Q2_K | 3.93 GB | 0.1670 | 86.37% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB con Q2_K, 5.7 GB con Q4_K_M, 7.4 GB con Q6_K y 9.5 GB con Q8_0, mas el proyector de vision en BF16 y la cache KV segun la longitud de contexto.
- La model card indica que el modelo cabe en GPUs de 24 GB o superiores y en Apple Silicon Macs con contexto de hasta 256K usando Q8_0 (9.5 GB de pesos).
- GPUs recomendadas: RTX 3090/4090 (24 GB) para Q8_0 con contexto amplio; A100, H100 o L40S para despliegues con mayor concurrencia; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) son suficientes para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con cuantizaciones Q4_K_M o inferiores; en 8 GB solo con cuantizaciones de 3 bits o menores y contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; requiere llama.cpp e4b620af1 o posterior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Clairic Flash GGUF (este) | 9B | hasta 256K | Si (image-text-to-text) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | no disponible |
| Cloudflare/clairic-flash (original) | 9B | no disponible | Si | Apache 2.0 | safetensors (original) |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los unicos modelos referenciados son el modelo base y el fine-tune original de Cloudflare.

## Limitaciones y advertencias

- No incluye la cabeza de extraccion tipada de Cloudflare ni el bloque de prediccion multi-token del checkpoint original; las capacidades de extraccion tipada nativa no estan disponibles en esta conversion GGUF.
- Las metricas de fidelidad publicadas (KL y top-1) se han medido sobre texto mixto, no sobre imagenes ni sobre tareas de extraccion estructurada; el comportamiento en dominios visuales puede diferir.
- En cuantizaciones de 3 bits o menos (Q3_K_M, IQ3_M, Q2_K) el acuerdo top-1 cae por debajo del 88% y la KL se multiplica por mas de 20 respecto a Q8_0, lo que desaconseja su uso en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; la evaluacion en estos aspectos queda a cargo del usuario.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B y del fine-tune original de Cloudflare.
- Requiere llama.cpp e4b620af1 o posterior; versiones anteriores pueden no cargar correctamente el proyector de vision o el chat template.
- El modo thinking debe desactivarse explicitamente con `--chat-template-kwargs '{"enable_thinking":false}'` si se busca salida directa en JSON; de lo contrario, el modelo puede emitir razonamiento previo que rompa el esquema esperado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base (fine-tune original): https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de Xylolabs con assets: https://github.com/XylolabsInc/tensix-bfp-gptq
