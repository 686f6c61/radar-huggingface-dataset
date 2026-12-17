# Xylolabs/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalado por grupos de 16, generada con NVIDIA ModelOpt) del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto de 3.000 millones de parametros no de embedding desarrollado por Nanbeige. La cuantizacion la realiza Xylolabs mediante tecnicas OBS/GPTQ y esta pensada para su despliegue en SGLang, vLLM y TensorRT-LLM sobre hardware NVIDIA con soporte de FP4.

El modelo base emplea una arquitectura Looped Transformer y esta orientado a tareas agenticas: generacion de codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento. Segun la model card, supera a todas las lineas base de 4B o menos en 41 benchmarks y compite con modelos de 9B-15B, incorporando ademas un modo Non-Thinking para flujos locales de baja latencia.

La relevancia de esta variante concreta radica en el empaquetado: reduce el peso del modelo a 3,81 GB en disco, lo que facilita su servicio en GPUs con poca memoria y en entornos de inferencia de alto rendimiento que aprovechan la dequantizacion NVFP4. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3B no de embedding (cifra declarada por el autor del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (modelopt, group-16 FP4 E2M1), con variantes W4A16 y W4A4; el autor ofrece tambien GGUF y MLX 8/6/4-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB; build NVFP4 de 3,81 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer, en la que el bloque transformer se reutiliza en varias iteraciones, lo que permite profundidad efectiva con un numero reducido de parametros (3B no de embedding). El entrenamiento incluye On-Policy Distillation (OPD) desde Nanbeige4.3-33B, aplicada entre la fase de SFT y la de RL: combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y prioriza turnos criticos, dificiles y propensos a error donde el modelo profesor destaca y el estudiante aun falla. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La variante NVFP4 no modifica la arquitectura: cuantiza los pesos del modelo base a FP4 E2M1 con escalado por grupos de 16 usando ModelOpt y metodos OBS/GPTQ. La model card publica dos configuraciones, W4A16 y W4A4, con metricas de fidelidad frente a BF16 medidas en NVIDIA H200. El modelo base cuantizado corresponde a la revision 3c941ac5 de Nanbeige/Nanbeige4.3-3B, con pesos, tokenizer y ficheros de configuracion identicos byte a byte a la revision e46ac262 empleada en la calibracion.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolucion de problemas de largo horizonte, con modo Non-Thinking para respuestas rapidas.
- Programacion y tareas de ingenieria de software, segun los benchmarks citados por el autor del modelo base (DeepSWE, Terminal-Bench 4.1).
- Uso de herramientas (tool use) y comportamiento agentico en distintos harnesses.
- Tareas de oficina profesional y de investigacion profunda (OfficeQA-Pro v2).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio: no disponibles.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue en SGLang, vLLM y TensorRT-LLM.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en una GPU de consumo o de gama media gracias a sus 3,81 GB en NVFP4, integrándose en editores o en pipelines de CI/CD para sugerencias y correccion de parches.
- Agentes de terminal y automatizacion de tareas: su rendimiento declarado en Terminal-Bench 4.1 lo hace adecuado para agentes que ejecutan comandos y encadenan pasos multi-turno en entornos controlados.
- Trabajo de oficina automatizado: generacion de documentos, resumenes y hojas de calculo en flujos empresariales, aprovechando el entrenamiento orientado a OfficeQA-Pro v2.
- Investigacion profunda asistida: sintesis de informacion y respuesta a preguntas complejas con razonamiento multi-paso, usando el modo estandar cuando la precision prima sobre la latencia.
- Atencion al cliente conversacional: gestion de dialogos multi-turno en produccion con vLLM o SGLang, donde el formato NVFP4 reduce el coste por token en GPUs NVIDIA con soporte FP4.
- Despliegue en el borde o en estaciones de trabajo: inferencia local en equipos con GPU NVIDIA Blackwell o Ada, usando el modo Non-Thinking para interacciones de baja latencia sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la degradacion de calidad (KL frente a BF16) de NVFP4 W4A16 y W4A4 en tareas reales antes de adoptar FP4 en produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con dequantizacion NVFP4 empaquetada en PyTorch CUDA:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,81 GB | 0,111586 | 87,23% | 0,078547 | 89,70% | 0,119722 | 86,32% | 0,103285 | 25/33 + 4/7 |
| Xylolabs NVFP4 (W4A4) | 3,81 GB | 0,259470 | 79,30% | 0,185738 | 83,24% | 0,339559 | 76,32% | 0,261589 | 23/33 + 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada; la model card del modelo base menciona 41 benchmarks y comparaciones con modelos de 9B-15B, pero sin cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el build NVFP4 ocupa 3,81 GB en disco; en W4A16 la memoria de pesos ronda los 3,8 GB, a los que hay que sumar cache KV y activaciones. En W4A4 las activaciones tambien se cuantizan, con menor huella pero mayor degradacion de calidad.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); en general, GPUs NVIDIA con soporte nativo de FP4 (Blackwell, serie B200/GB200) para aprovechar el formato. En GPUs sin FP4 nativo la dequantizacion se realiza en software, con menor rendimiento.
- GPU de consumo: el tamano de pesos permite teoricamente cargar el modelo en GPUs de 8 GB o mas, pero la ejecucion eficiente de NVFP4 requiere kernels especificos; para GPUs de consumo sin soporte FP4 conviene usar las variantes GGUF o MLX publicadas por el mismo autor.
- Opciones de despliegue: SGLang (`python3 -m sglang.launch_server --model-path Xylolabs/Nanbeige4.3-3B-NVFP4 --quantization modelopt_fp4`), vLLM y TensorRT-LLM. El autor ofrece GGUF, MLX 8-bit, MLX 6-bit y MLX 4-bit en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 | 3B (no embedding) | no disponible | NVFP4 (safetensors) | Apache 2.0 | Cuantizacion de Nanbeige4.3-3B por Xylolabs; 3,81 GB |
| Nanbeige4.3-3B (base) | 3B (no embedding) | no disponible | BF16 (safetensors) | Apache 2.0 | Modelo original de Nanbeige; referencia de calidad |
| Nanbeige4.3-33B | 33B | no disponible | no disponible | no disponible | Modelo profesor usado en la destilacion OPD |
| Xylolabs Nanbeige4.3-3B-GGUF / MLX | 3B (no embedding) | no disponible | GGUF / MLX 8, 6, 4-bit | Apache 2.0 | Mismas variantes del autor para CPU, Apple Silicon y GPUs sin FP4 |

No se dispone en la informacion proporcionada de comparativas cuantitativas con otros modelos de 3B-4B (por ejemplo, Qwen o Llama de tamano similar); la model card del modelo base afirma superioridad frente a lineas base de 4B o menos y liderazgo global frente a modelos de 9B-15B, pero sin cifras detalladas en el material disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible: el modo W4A4 presenta un Mean KL de 0,261589 frente a 0,103285 de W4A16, con caida de top-1 de 87,23% a 79,30% en WikiText-2. Para tareas sensibles a precision conviene W4A16 o el modelo en BF16.
- Requiere hardware y kernels con soporte NVFP4 (SGLang con `modelopt_fp4`, vLLM o TensorRT-LLM); no es un formato portable a GPUs sin FP4 sin dequantizacion en software.
- El recuento de parametros de 3B procede del autor del modelo base y no ha sido verificado de forma independiente; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible; deben consultarse en la model card del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de investigacion profunda y razonamiento de largo horizonte; se recomienda validacion humana en dominios criticos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los ficheros LICENSE y NOTICE del repositorio, que documentan la modificacion de cuantizacion y la revision upstream utilizada.
- El modelo se publico en diciembre de 2026 y cuenta con 149 descargas y 1 like en el momento de la consulta; el ecosistema de soporte y la validacion comunitaria son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Version anterior del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmark del repositorio: BENCHMARKS.md, accuracy-by-size.csv y MANIFEST (en el propio repositorio de Hugging Face)
