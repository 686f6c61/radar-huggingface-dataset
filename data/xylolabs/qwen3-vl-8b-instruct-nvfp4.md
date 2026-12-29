# Xylolabs/Qwen3-VL-8B-Instruct-NVFP4

## Resumen

Qwen3-VL-8B-Instruct-NVFP4 es una version cuantizada a NVFP4 (W4A16) del modelo vision-lenguaje Qwen3-VL-8B-Instruct de Qwen (Alibaba), publicada por Xylolabs el 13 de diciembre de 2026. El modelo mantiene la arquitectura Qwen3-VL (transformer vision-lenguaje con torre de vision y backbone de lenguaje de 8.000 millones de parametros, segun la nomenclatura del modelo base) y esta empaquetado en formato compressed-tensors para su despliegue directo en vLLM, con vision, embeddings, norms y LM head en BF16.

El problema que resuelve es el despliegue eficiente de un VLM de 8B en GPUs de 24 GB: los pesos ocupan 7,55 GB y la cache para un contexto de 32.768 tokens unos 4,8 GB, frente a los aproximadamente 16 GB en BF16 solo de pesos. El repo pesa 7,6 GB y el modelo lleva 370 descargas y 0 likes en el momento de la consulta.

Su relevancia radica en que permite servir un modelo multimodal con tool calling y razonamiento por imagen-texto en vLLM con una degradacion medida muy contenida: KL media de 0,02209 y 93,86% de top-1 frente a BF16 sobre 159 ventanas de 512 tokens (80 WikiText-2, 39 de chat y 40 held-out). La licencia Apache 2.0 heredada del base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (qwen3_vl) con torre de vision y backbone de lenguaje; cuantizacion NVFP4 W4A16 con compressed-tensors (vision, embeddings, norms y LM head en BF16) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; la nomenclatura del modelo base indica 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en vLLM; la maxima del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en FP4 de 4 bits, activaciones en 16 bits) en formato compressed-tensors; existen versiones hermanas GGUF, MLX y Tensix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | safetensors (dos shards) con metadatos compressed-tensors; tamano total 7,55 GB / repo 7,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen/Qwen3-VL-8B-Instruct (revision 0c351dd01ed8). La arquitectura subyacente es la de un transformer vision-lenguaje de la familia Qwen3-VL: una torre de vision codifica las imagenes y las proyecta como tokens en el espacio del modelo de lenguaje, que procesa texto e imagen de forma conjunta en un unico flujo autoregresivo. No es un modelo MoE ni hibrido SSM; los parametros activos coinciden con los totales. Los detalles exactos de capas, dimension oculta, cabezas de atencion y preentrenamiento del base no se recogen en la informacion disponible.

La innovacion de esta release es la cuantizacion NVFP4 (4 bits en pesos, activaciones en 16 bits) con escalas compartidas en las capas que vLLM fusiona, un detalle corregido en el changelog del 23 de diciembre de 2026 que obliga a redescargar si el snapshot es anterior. El autor reporta la divergencia KL y el acuerdo top-1 frente a BF16 cuantificados con las mismas escalas que aplica vLLM. El modelo conserva el flujo conversacional Instruct del base, aunque la model card no detalla el proceso de RLHF, DPO ni la composicion del dataset original. Tampoco se documentan tecnicas de decodificacion especulativa propias de esta release.

## Capacidades

- Generacion de texto y conversacion multiturno en modalidad image-text-to-text (entrada de imagen y texto, salida de texto).
- Comprension visual: descripcion de imagenes, lectura de texto en imagen y pregunta-respuesta sobre contenido grafico, segun el pipeline del modelo base Qwen3-VL.
- Razonamiento multimodal y respuesta a instrucciones en formato Instruct.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-VL-Instruct (la model card no lo detalla por separado).
- Uso en agentes y razonamiento de varios pasos: la model card menciona un flujo de "quickstart with agents" para lanzar el modelo en vLLM mediante un agente de codigo.
- Multilingue: no disponible (los idiomas no estan listados en la informacion proporcionada).
- Modo thinking: no disponible en la informacion proporcionada; si el modelo base lo expone, se accede mediante sus etiquetas think, pero esta release no documenta la fecha de corte ni la plantilla de chat.
- Compatibilidad directa con vLLM mediante `--quantization compressed-tensors`.

## Casos de uso

- Atencion al cliente con material visual: el modelo procesa capturas, fotos de producto o documentacion escaneada junto con el texto del usuario en conversaciones multiturno de hasta 32.768 tokens, lo que permite mantener el historial de la incidencia y las imagenes asociadas sin truncar.
- Revision de documentos escaneados: extraccion de datos de facturas, formularios y contratos fotografiados combinando vision y generacion de texto estructurado, con licencia Apache 2.0 que permite integrarlo en un producto comercial sin restricciones de uso.
- Automatizacion de soporte tecnico con capturas de pantalla: el VLM interpreta errores en pantalla y, mediante tool calling heredado de Qwen3-VL-Instruct, invoca endpoints de consulta de estado o creacion de tickets.
- Pipeline de moderacion de contenido multimodal: clasificacion de imagenes y pies de foto en un servicio vLLM desplegado en GPU de 24 GB, con coste de memoria reducido a 7,5 GB de pesos mas 4,8 GB de cache para 32K.
- Generacion de descripciones y alt-text a escala: procesado por lotes de catalogos de imagenes en un servidor con vLLM, aprovechando el rendimiento NVFP4 en GPUs Blackwell con soporte de FP4 nativo.
- Asistente de accesibilidad: descripcion de capturas y lectura de texto en imagen para usuarios con discapacidad visual, ejecutable en una estacion de trabajo con una RTX 4090 o similar (24 GB).
- Agente de navegacion asistida: interpretacion de pantallas y toma de decisiones en varios pasos, con la prompt de lanzamiento para agentes de codigo que documenta la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de tareas visuales). El autor publica unicamente metricas de fidelidad de la cuantizacion frente a BF16:

| Metrica | Valor |
|---|---:|
| Tamano de pesos | 7,55 GB |
| WikiText-2 KL | 0,02122 |
| Chat KL | 0,02429 |
| Held-out KL | 0,02077 |
| KL media | 0,02209 |
| Acuerdo top-1 | 93,86% |
| Perplejidad WikiText-2 (NVFP4, DGX Spark) | 12,5 |
| Perplejidad WikiText-2 (BF16, DGX Spark) | 12,3 |
| Perplejidad held-out (NVFP4, DGX Spark) | 10,5 |
| Perplejidad held-out (BF16, DGX Spark) | 10,4 |

Las metricas KL se calculan sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas de pesos que aplica vLLM.

## Requisitos de hardware

- VRAM de pesos: 7,5 GB en NVFP4 W4A16 (7,55 GB segun la tabla del autor).
- Cache KV: 4,8 GB para un contexto de 32.768 tokens.
- Planificacion recomendada: GPU de 24 GB, sumando los buffers de vLLM a pesos y cache.
- GPU de referencia del autor: NVIDIA DGX Spark (Blackwell, con soporte nativo de FP4), ejecutado con vLLM `0.35.0rc1.dev499`.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 4080 Super de 16 GB con contexto reducido); en tarjetas de 16 GB habria que bajar la longitud de contexto o `--gpu-memory-utilization`.
- Despliegue: vLLM con `--quantization compressed-tensors --max-model-len 32768 --gpu-memory-utilization 0.8`; para llama.cpp/Ollama se ofrecen versiones hermanas GGUF, y para Apple Silicon una version MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B (base Qwen3-VL-8B-Instruct) | 32.768 tokens en configuracion vLLM | Apache 2.0 | Publicado, 7,55 GB, vLLM |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible en esta ficha | Apache 2.0 | Modelo base en BF16 |
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8B (mismo base) | No disponible | Apache 2.0 | Release hermana para llama.cpp/Ollama |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX | 8B (mismo base) | No disponible | Apache 2.0 | Release hermana para Apple Silicon |
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B (mismo base) | No disponible | Apache 2.0 | Release hermana para hardware Tenstorrent |

No hay datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni de modelos comparables de otros autores en la informacion disponible; la comparativa se limita a las variantes del mismo base publicadas por Xylolabs y al checkpoint original.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no se reportan medidas especificas de fidelidad factual del base; el degradado de cuantizacion (KL media 0,02209, top-1 93,86%) implica un 6,14% de desacuerdo top-1 frente a BF16, relevante en tareas sensibles.
- La cuantizacion NVFP4 es optima en GPUs Blackwell con FP4 nativo; en arquitecturas anteriores el soporte de FP4 puede requerir emulacion y degradar el rendimiento.
- Los idiomas soportados no estan documentados en esta release; no se garantiza el rendimiento en castellano sin validacion.
- La fecha de corte de conocimiento, el proceso de alineacion (RLHF/DPO) y el dataset de entrenamiento no se detallan.
- Restricciones de licencia: Apache 2.0, sin restricciones de uso comercial conocidas; se aplica el NOTICE del modelo base.
- Caveat de version: el 23 de diciembre de 2026 se reemplazaron ambos shards de pesos para compartir escalas en capas que vLLM fusiona; descargas anteriores producen resultados incorrectos.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamano ni VRAM a partir de el.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de dicha empresa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Version GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Versiones MLX: https://huggingface.co/models?author=Xylolabs&search=Qwen3-VL-8B-Instruct-MLX
- Version Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (relativos al repo): BENCHMARKS.md (https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md) y accuracy-by-size.csv (https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4/blob/main/accuracy-by-size.csv)
