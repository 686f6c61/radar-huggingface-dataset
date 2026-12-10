# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3-8B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. No se trata de un modelo nuevo, sino de una redistribucion optimizada del Qwen3-8B original en formato GGUF, con una bateria de cuantizaciones que va desde Q8_0 (8,71 GB) hasta IQ1_S (2,116 GB), pasando por variantes K-quant e i-quant, incluyendo ficheros con imatrix.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros desarrollado por el equipo Qwen (Alibaba), disenado para generacion de texto, razonamiento y conversacion. Esta version GGUF anade valor al facilitar el despliegue en hardware de consumo y estaciones de trabajo sin GPU de datacenter, con mediciones de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia para cada cuantizacion.

La relevancia actual de esta ficha radica en que permite ejecutar un modelo de 8B con licencia Apache 2.0 en GPUs consumer (RTX 3090, RTX 4090, RTX 5090) y en equipos con memoria unificada (Mac Studio, DGX Spark), con contexto de hasta 32K segun la tabla de hardware del autor. La informacion disponible sobre el modelo base es limitada en esta ficha; los datos de arquitectura y entrenamiento se detallan solo en la medida en que la model card los menciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor (contexto nativo del base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q2_K, IQ4_XS, IQ4_XS-imat, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: redistribuye el Qwen3-8B original en formato GGUF. El modelo base es un transformer denso de 8.190.735.360 parametros. La model card no detalla la arquitectura interna del base (numero de capas, dimension de atencion, tipo de atencion, etc.), por lo que esos datos se consideran no disponibles en la informacion proporcionada.

El trabajo tecnico de Xylolabs consiste en la cuantizacion del modelo BF16 de referencia a multiples formatos GGUF, incluyendo ficheros con imatrix (Qwen3-8B-2m.imatrix y Qwen3-8B-imat.imatrix) y una variante IQ4_XS-imat. El autor publica mediciones de divergencia KL y acuerdo top-1 frente a los pesos BF16 en WikiText-2 y en un conjunto de chat, lo que permite evaluar la perdida de calidad de cada cuantizacion. No se detallan en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que se consideran no disponibles.

## Capacidades

- Generacion de texto conversacional y de un solo turno, heredada del modelo base Qwen3-8B.
- Razonamiento y matematicas: capacidades propias del base Qwen3-8B (sin datos de benchmark en esta ficha).
- Generacion de codigo: el modelo base Qwen3-8B incluye capacidades de codigo; no se aportan metricas especificas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantizacion; depende del soporte del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: los metadatos del repo declaran en y ko; el modelo base Qwen3-8B soporta mas idiomas, pero esta cuantizacion solo declara esos dos.
- Modo thinking: la model card no lo menciona explicitamente para esta cuantizacion; el base Qwen3-8B lo incorpora, pero no se confirma aqui.
- Compatibilidad con endpoints: el tag endpoints_compatible sugiere integracion con infraestructura de inferencia tipo endpoint.

## Casos de uso

- Despliegue local en estacion de trabajo con RTX 4090 o RTX 3090 (24 GB): usar Qwen3-8B-Q8_0.gguf (8,71 GB) con contexto de 32K para asistentes de codigo y chat tecnico sin depender de la nube.
- Prototipado rapido en portatil con GPU consumer de gama media: emplear Qwen3-8B-Q4_K_M.gguf (5,028 GB) o IQ4_XS (4,593 GB) para mantener calidad cercana al BF16 (93,4 % top-1 en WikiText-2) con huella de memoria reducida.
- Inferencia en CPU o equipos con poca VRAM: usar Qwen3-8B-Q2_K.gguf (3,282 GB) o variantes IQ2/IQ1 para entornos con menos de 4 GB de memoria disponible, aceptando la perdida de calidad documentada (82,5 % top-1 en WikiText-2 para Q2_K).
- Servicio de generacion de texto en llama-server: desplegar Qwen3-8B-Q5_K_M.gguf (5,851 GB) detras de llama-server con la flag --jinja para plantillas de chat, ofreciendo una API compatible con OpenAI en hardware modesto.
- Evaluacion comparativa de cuantizaciones: usar las tablas de KL y top-1 del autor para seleccionar el punto de equilibrio entre tamano y calidad en funcion del caso (por ejemplo, Q6_K para 96,7 % top-1 con 6,726 GB).
- Procesamiento por lotes en Mac Studio o DGX Spark con memoria unificada: ejecutar Q8_0 con contexto de 32K para tareas de resumen y extraccion de informacion sobre documentos largos.
- Integracion en pipelines de CI/CD para revision de codigo: el formato GGUF y la compatibilidad con llama.cpp permiten incorporar el modelo en contenedores ligeros sin GPU dedicada, usando cuantizaciones Q4_K_M o IQ4_XS.

## Benchmarks y rendimiento

La model card proporciona mediciones de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos publicados.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001430 | 98,235 % | 0,001289 | 98,431 % |
| Q6_K | 6,726 GB | 0,004610 | 96,735 % | 0,004184 | 97,343 % |
| Q5_K_M | 5,851 GB | 0,007599 | 96,255 % | 0,005816 | 96,804 % |
| Q4_K_M | 5,028 GB | 0,025368 | 93,402 % | 0,023066 | 93,833 % |
| IQ4_XS | 4,581 GB | 0,027581 | 93,039 % | 0,024024 | 93,765 % |
| IQ4_XS-imat | 4,562 GB | 0,035033 | 92,353 % | 0,032134 | 92,863 % |
| Q2_K | 3,282 GB | 0,194131 | 82,554 % | 0,184509 | 83,667 % |

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001321 | 98,696 % |
| Q6_K | 6,726 GB | 0,004262 | 97,902 % |
| Q4_K_M | 5,028 GB | 0,023227 | 95,157 % |
| Q2_K | 3,282 GB | 0,287853 | 84,363 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el fichero GGUF elegido): Q8_0 8,71 GB; Q6_K 6,726 GB; Q5_K_M 5,851 GB; Q4_K_M 5,028 GB; IQ4_XS 4,593 GB; Q2_K 3,282 GB; IQ1_S 2,116 GB. A estas cifras hay que sumar la memoria para el contexto KV, que crece con la longitud de contexto.
- GPU recomendadas por el autor: RTX 4090 / RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB) con Q8_0 y 32K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 32K; H100 (80 GB) con Q8_0 y 32K; RTX PRO 6000 Blackwell (96 GB) con Q8_0 y 32K.
- Cabe en GPU consumer: si. RTX 3090/4090 (24 GB) ejecutan Q8_0 con 32K de contexto; GPUs con 8-12 GB pueden usar Q4_K_M o IQ4_XS con contextos menores.
- Memoria unificada: DGX Spark (128 GB) y Mac Studio M5 Max (128 GB) con Q8_0 y 32K.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en la revision cd959bae99ff4bed22bef2604f45241c09bbb8c8 o superior; compilacion con -DGGML_CUDA=ON para NVIDIA. El tag endpoints_compatible sugiere compatibilidad con infraestructura de endpoints, pero no se detalla en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19 B | 32K (segun tabla de hardware) | GGUF | Apache 2.0 | Cuantizaciones multiples con mediciones KL/top-1 |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la informacion proporcionada | safetensors (BF16) | Apache 2.0 | Modelo original; referencia de calidad |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19 B | no disponible | GGUF | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: Q2_K baja a 82,5 % de acuerdo top-1 en WikiText-2 y 84,4 % en chat, con KL de 0,194 y 0,288 respectivamente. No recomendable para tareas sensibles a la precision.
- Las variantes IQ1 e IQ2 tienen una degradacion esperada mayor; el autor las etiqueta como "for memory-limited use".
- Los metadatos del repo solo declaran idiomas en y ko; el rendimiento en castellano no esta documentado en esta cuantizacion.
- Riesgo de alucinacion inherente al modelo base; no se aportan datos especificos de mitigacion en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-8B por si hubiera condiciones adicionales no reflejadas aqui.
- Los ficheros marcados como "pending" en la model card (Q4_K_S, IQ4_NL, Q3_K_M, IQ2_M, IQ2_S, IQ3_M, IQ3_S, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S) pueden no estar disponibles o estar en proceso de publicacion; verificar antes de usarlos en produccion.
- El contexto de 32K indicado en la tabla de hardware es una recomendacion de despliegue, no necesariamente el maximo nativo del modelo base.
- No se proporcionan datos de latencia ni throughput, por lo que la planificacion de capacidad en produccion requiere medicion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/LICENSE
- Codigo llama.cpp (revision recomendada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de KL media por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1 por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/resolve/main/accuracy-top1-dark.png
