# Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4

## Resumen

Qwen2.5-VL-7B-Instruct-NVFP4 es una version cuantizada en NVFP4 (FP4 de NVIDIA) del modelo multimodal Qwen2.5-VL-7B-Instruct de Qwen, publicada por Xylolabs. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y esta pensado para su despliegue en vLLM, TensorRT-LLM y entornos CUDA que soporten el formato NVFP4 de 4 bits generado con NVIDIA ModelOpt.

La cuantizacion se aplica en modalidad W4A16_NVFP4: las 196 proyecciones del decodificador de lenguaje se almacenan en NVFP4 con grupo de escala de tamano 16, mientras que los 390 tensores del codificador de vision, los sesgos de atencion, los embeddings de tokens, las normas y la cabeza lm_head permanecen en BF16. El repositorio ocupa 7,2 GB. Su relevancia actual radica en que reduce el peso respecto al modelo base en BF16 manteniendo una divergencia KL media de 0,02217 y un 93,27% de acuerdo top-1 frente al BF16 de referencia.

La ficha se centra en la version cuantizada; la arquitectura, el entrenamiento y las capacidades heredadas corresponden al modelo base Qwen2.5-VL-7B-Instruct, sobre el que no se dispone de detalle adicional en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): decodificador de lenguaje + codificador de vision, cuantizado en W4A16_NVFP4 |
| Parametros totales | no disponible (recuento sin verificar; tamano de repo 7,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el arranque de vLLM del autor) |
| Tipos de cuantizacion | NVFP4 / FP4 (W4A16), grupo de escala de 16; 196 proyecciones del decodificador en NVFP4 y resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (generados con modelopt) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen2.5-VL-7B-Instruct (revision cc594898137f) realizada con NVIDIA ModelOpt en formato NVFP4 (W4A16_NVFP4). En concreto, las 196 proyecciones del decodificador de lenguaje se cuantizan a 4 bits con grupo de escala 16, y los 390 tensores del codificador de vision, los sesgos de atencion, los embeddings, las normas y lm_head se mantienen en BF16 para preservar la calidad numerica de las partes sensibles.

No se dispone en la informacion proporcionada de datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones tecnicas). La modificacion del 2026-12-23 reemplazo los pesos para que las capas que vLLM fusiona compartan una unica escala, lo que afecta a la precision numerica reportada.

## Capacidades

- Generacion de texto e imagen a texto (entrada multimodal texto + imagen, pipeline image-text-to-text).
- Conversacion multi-turno (tag conversational) con ventana de hasta 32768 tokens.
- Razonamiento multimodal basado en Qwen2.5-VL-7B-Instruct (capacidades concretas de codigo/matematicas no detalladas en la informacion disponible).
- Integracion con vLLM, TensorRT-LLM y CUDA mediante el formato NVFP4 de ModelOpt.
- Compatibilidad con el servidor vLLM (`vllm serve`) para despliegue.
- No se especifica soporte de tool calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Descripcion y extraccion de informacion de imagenes: el modelo envia entradas texto+imagen al codificador de vision en BF16 y genera texto mediante el decodificador cuantizado, adecuado para tareas de OCR y respuesta a preguntas sobre imagenes.
- Inferencia multimodal de bajo coste en GPU NVIDIA: al cuantizar en NVFP4 se reduce el tamano del peso a 7,2 GB, permitiendo servir el modelo en contextos con memoria limitada.
- Despliegue en DGX Spark y plataformas con soporte NVFP4: el autor valida el arranque con vLLM en una NVIDIA DGX Spark, lo que facilita su uso en entornos edge/CUDA modernos.
- Servicio de chat multimodal con contexto largo: con `--max-model-len 32768` encaja para conversaciones extendidas de texto e imagen.
- Evaluacion y comparacion de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, util para ingenieros que deciden el nivel de cuantizacion de produccion.
- Automatizacion de pipelines de inferencia en vLLM/TensorRT-LLM: su formato es directamente consumible por servidores de alto rendimiento de NVIDIA.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (divergencia KL y acuerdo top-1 frente a BF16):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,20 GB | 0,02004 | 0,03017 | 0,01630 | 0,02217 | 93,27% | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 14,4 | 10,6 |
| BF16, NVIDIA DGX Spark | - | 14,2 | 10,5 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: reproducible a partir del tamano del repo (7,2 GB) para los pesos, mas los tensores del codificador de vision en BF16 y la memoria de cache KV; el autor no publica una cifra exacta de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (validada por el autor con vLLM 0.35.0rc1.dev499). Se requiere soporte de NVFP4/CUDA; no se detalla la lista de GPU compatibles.
- Consumer GPU: no se especifica compatibilidad; NVFP4 requiere hardware NVIDIA con soporte fp4.
- Despliegue: vLLM (comando documentado `vllm serve Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.8`), TensorRT-LLM y CUDA.
- Latencia y throughput: no disponibles.
- Nota: en DGX Spark la opcion `--gpu-memory-utilization 0.8` deja memoria a la CPU, que comparte memoria con la GPU; en GPU con memoria propia puede omitirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 | no disponible (repo 7,2 GB) | 32768 (config. vLLM) | NVFP4 W4A16 + BF16 | apache-2.0 |
| Qwen/Qwen2.5-VL-7B-Instruct | no disponible | no disponible | BF16 | apache-2.0 |

No se detallan otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva: W4A16 NVFP4 introduce divergencia KL media de 0,02217 y reduce el acuerdo top-1 al 93,27% frente a BF16; puede degradar tareas sensibles a precision numerica.
- Requiere hardware y software con soporte NVFP4 (vLLM reciente, TensorRT-LLM o CUDA con ModelOpt); no es portable a runtimes que solo aceptan GGUF o cuantizaciones estandar.
- El tamano exacto de parametros y los idiomas soportados no estan verificados en la informacion proporcionada.
- Licencia Apache 2.0: uso comercial permitido segun la licencia, aunque el modelo base debe cumplir tambien su propia licencia.
- Riesgo de alucinacion comun a modelos generativos no mitigado en la informacion disponible.
- Cambio de pesos reciente (2026-12-23): verificar que la version descargada corresponde a la revision deseada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Guia de la Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-vl-7b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
