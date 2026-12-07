# Xylolabs/KV1-1.2B-GGUF

## Resumen

KV1-1.2B-GGUF es la conversion al formato GGUF del modelo klein-ml/KV1-1.2B, un transformer derivado de LiquidAI/LFM2.5-1.2B-Instruct al que se ha aplicado entrenamiento con reconocimiento de cuantizacion (QAT) sobre la cache KV para operar con una cache de 2 bits. El modelo original lo desarrolla klein-ml y esta version cuantizada la publica Xylolabs, que se encarga de la conversion a GGUF y de generar sus propios ficheros con matriz de importancia (imatrix) propia.

El modelo resuelve un problema concreto: reducir de forma agresiva el coste de memoria de la cache KV, que es el cuello de botella habitual al servir contextos largos en produccion. Con 1.170.340.608 parametros y una ventana de contexto de 32K tokens, el modelo esta pensado para despliegues en hardware modesto (GPU de consumo, equipos con memoria unificada) manteniendo una calidad aceptable.

La relevancia de esta ficha es doble. Por un lado, ofrece diez ficheros de cuantizacion con metricas de divergencia KL y acuerdo top-1 medidas contra el BF16, lo que permite elegir el compromiso tamano/calidad con datos. Por otro, advierte de una limitacion importante: llama.cpp estandar no implementa la cache de 2 bits del checkpoint original, por lo que ejecuta los pesos con sus propios tipos de cache soportados, perdiendo parte de la ventaja del entrenamiento QAT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LFM2.5-1.2B-Instruct, tag lfm2) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | BF16, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licenciante: Liquid AI, Inc.; uso comercial solo si los ingresos anuales son inferiores a 10 millones de dolares) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1,2B parametros derivado de LiquidAI/LFM2.5-1.2B-Instruct (familia LFM2). La innovacion tecnica principal es el entrenamiento con reconocimiento de cuantizacion sobre la cache KV para un cache de 2 bits: el modelo se entrena asumiendo que la cache se almacenara con 2 bits por elemento, lo que reduce drasticamente la memoria necesaria para contextos largos. Esta caracteristica es la que da nombre al modelo (KV1).

Xylolabs no entrena el modelo: convierte los pesos a GGUF y genera las cuantizaciones no-BF16 con su propia matriz de importancia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. Un caveat tecnico relevante: llama.cpp estandar no implementa la cache de 2 bits del checkpoint, por lo que ejecuta los pesos con sus tipos de cache habituales; para aprovechar la cache entrenada hay que usar el runtime que menciona la model card de klein-ml.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades propias de la familia LFM2.5-1.2B-Instruct, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Capacidad especial: cache KV de 2 bits por entrenamiento QAT, pensada para contextos largos con bajo coste de memoria. Solo se aprovecha con el runtime especifico del modelo original.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: con ficheros de 0,48 GB (Q2_K) a 2,34 GB (BF16), el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB y permite reservar el resto de VRAM para la cache KV de 32K tokens.
- Servicio de chat con contexto largo en un solo equipo: la ventana de 32K y la cache de 2 bits (con el runtime adecuado) permiten mantener conversaciones multi-turno extensas sin agotar memoria.
- Prototipado rapido en portatiles y equipos Apple Silicon: los ficheros Q4_K_M (0,73 GB) o Q5_K_M (0,84 GB) se ejecutan en llama.cpp sobre memoria unificada de Mac Studio o DGX Spark, segun la tabla de hardware del autor.
- Experimentacion con cuantizacion: la tabla de divergencia KL y acuerdo top-1 por fichero permite estudiar el impacto de cada nivel de cuantizacion en un modelo pequeno con datos reproducibles (WikiText-2, chat y texto reservado).
- Generacion de texto en entornos con restricciones de memoria: el fichero Q2_K de 0,48 GB es viable en dispositivos muy limitados, aceptando la perdida de calidad (65,6% de acuerdo top-1 en WikiText-2).
- Fine-tuning o evaluacion de referencia: el BF16 sin cuantizar (2,34 GB) sirve como linea base para comparar variantes cuantizadas o para experimentos que requieran maxima fidelidad.
- Educacion e investigacion: modelo pequeno y abierto (con restricciones de licencia) para estudiar tecnicas de QAT sobre cache KV en un entorno controlado.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1) medidas contra el BF16 en fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado. No se publican resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 2,343 GB | 0,000045 | 99,598% | 0,000032 | 99,725% | 0,000038 | 99,745% |
| Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |

## Requisitos de hardware

- VRAM para inferencia: desde 0,48 GB (Q2_K) hasta 2,34 GB (BF16) solo para pesos; hay que sumar la memoria de la cache KV para 32K tokens, que depende del runtime y del tipo de cache.
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con BF16 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 8 GB o mas puede ejecutar las cuantizaciones Q4 o Q5 con contexto razonable; el BF16 requiere alrededor de 24 GB para el contexto completo.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256/512 GB) segun la tabla del autor.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM2); Ollama y otros derivados de llama.cpp no se mencionan explicitamente. vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KV1-1.2B-GGUF (este) | 1,17B | 32K | LFM Open 1.0 (comercial < 10M USD) | GGUF | Cache KV 2 bits por QAT |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | LFM Open 1.0 | safetensors | Modelo base de la familia |
| klein-ml/KV1-1.2B | 1,17B | 32K | LFM Open 1.0 | no disponible | Checkpoint original con cache 2 bits |
| Otros modelos ~1B (p. ej. Llama 3.2 1B, Qwen2.5 1.5B) | 1-1,5B | variable | variable | safetensors/GGUF | Alternativas genericas; datos de rendimiento no disponibles en esta ficha |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento de tarea para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cache KV de 2 bits del checkpoint no esta implementada en llama.cpp estandar: al ejecutar con llama.cpp se pierde parte de la ventaja del entrenamiento QAT y hay que usar el runtime especifico del modelo original para aprovecharla.
- La cuantizacion Q2_K degrada mucho la calidad: 65,6% de acuerdo top-1 en WikiText-2 y divergencia KL de 0,489. No es recomendable para produccion que requiera fidelidad.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingue adecuado.
- Licencia LFM Open 1.0: el uso comercial solo esta permitido si los ingresos anuales de la entidad son inferiores a 10 millones de dolares. Revisar LICENSE y NOTICE antes de desplegar.
- El modelo es pequeno (1,17B); su capacidad de razonamiento y codigo sera limitada en comparacion con modelos de mayor tamano, aunque no se aportan benchmarks de tarea.
- El repositorio tiene 0 likes y 1599 descargas en el momento de la consulta; es un modelo reciente (creado el 2026-12-03) con poca validacion externa.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas en produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo original de la familia: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/NOTICE
- Benchmarks completos: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
