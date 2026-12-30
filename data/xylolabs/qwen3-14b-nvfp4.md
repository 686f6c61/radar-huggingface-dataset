# Xylolabs/Qwen3-14B-NVFP4

## Resumen
Xylolabs/Qwen3-14B-NVFP4 es una version cuantizada en NVFP4 (FP4 E2M1 con grupos de 16) del modelo Qwen/Qwen3-14B, publicada por Xylolabs. La cuantizacion se ha realizado con ModelOpt y OBS/GPTQ sobre las 40 capas del decodificador, manteniendo embeddings, normas y `lm_head` en BF16; el resultado ocupa 10,54 GB en tres shards safetensors. El problema que resuelve es el de desplegar un modelo de 14B en GPU de 24 GB con contexto de 32K sin perder una calidad apreciable frente al BF16.

La relevancia actual del checkpoint reside en que combina el formato FP4 nativo de NVIDIA (Blackwell) con una evaluacion de fidelidad frente a BF16 documentada por el autor (KL y top-1 agreement sobre WikiText-2, chat y ventanas held-out). Se distribuye bajo licencia apache-2.0 y se carga con `transformers` o con vLLM usando `--quantization modelopt_fp4`, lo que permite servirlo en una unica NVIDIA H200 o, segun el autor, planificar para una GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 40 capas del decodificador |
| Parametros totales | No disponible (recuento del Hub sin verificar; el autor no lo declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio con vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1); pesos en 4 bits, activaciones en 4 bits en Blackwell y solo pesos (W4A16) en GPUs anteriores; embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | No disponible (heredados de Qwen/Qwen3-14B, no listados en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,544 GB) |

## Arquitectura y entrenamiento
El modelo es la arquitectura Qwen3 de 14B (transformer decoder-only, 40 capas) del checkpoint upstream Qwen/Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La cuantizacion aplica FP4 E2M1 con escalas por grupo de 16 a lo largo de todas las capas del decodificador, usando OBS/GPTQ con datos de calibracion, e integra las escalas de las capas que vLLM fusiona en una escala compartida.

No se acompana informacion sobre los datos de entrenamiento originales de Qwen3-14B ni sobre procesos de RLHF o DPO en esta ficha: el checkpoint solo aporta los pesos cuantizados. La innovacion tecnica destacable es el propio formato NVFP4 de NVIDIA para GPUs Blackwell, en el que tanto pesos como activaciones se redondean a 4 bits, mientras que en GPUs mas antiguas (H200) solo se redondean los pesos, en un esquema W4A16.

## Capacidades
- Generacion de texto y conversacion multirronda (heredado de Qwen3-14B).
- Razonamiento y modo thinking del modelo upstream (etiquetas think), no descrito especificamente en la ficha de la cuantizacion.
- Codigo y matematicas: capacidades inherentes a Qwen3-14B, no verificadas en esta ficha.
- Tool calling / function calling: no documentado en la ficha del checkpoint; depende del modelo base.
- Capacidades multilingues: no disponibles en la ficha.
- No se declaran capacidades de vision ni audio.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso
- Servicio de inferencia en vLLM sobre GPU de 24 GB o H200: el checkpoint ocupa 10,5 GB de pesos y la cache para 32K de contexto 5,4 GB; con los buffers de vLLM se planifica para 24 GB, permitiendo servir un 14B con 32K de contexto en una sola GPU consumer o de datacenter.
- Despliegue en GPUs Blackwell con activaciones en 4 bits: aprovecha el redondeo de activaciones a FP4 para reducir el ancho de banda de memoria y aumentar el throughput en tareas de generacion interactiva.
- Prototipado rapido de asistentes conversacionales: la identidad conversacional (chat template, contexto de 32.768 tokens) se mantiene del modelo base, permitiendo conversaciones largas con ejemplos few-shot y tool calling generico.
- Evaluacion de fidelidad de cuantizacion en pipelines de investigacion: el autor publica KL y top-1 agreement frente a BF16, util para decidir si el checkpoint es aceptable frente al original en un caso de uso concreto.
- Servir en entornos con memoria limitada donde no cabe Qwen3-14B en BF16 (alrededor de 28 GB de pesos), aplicando cuantizacion FP4 con perdida de perplexidad documentada (13,4 frente a 13,1 en WikiText-2 en H200).
- Integracion en pipelines con Hugging Face Inference Endpoints: el tag `endpoints_compatible` y la libreria `transformers` permiten el despliegue gestionado sin cambios de codigo respecto al modelo base.

## Benchmarks y rendimiento
Datos publicados por el autor (KL divergence y top-1 agreement frente a BF16, 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas de pesos que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,54 GB | 0,02796 | 0,02986 | 0,01973 | 0,02585 | 93,99% |
| Xylolabs NVFP4 (W4A4) | 10,54 GB | 0,06980 | 0,06866 | 0,05868 | 0,06571 | 89,91% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 13,4 | 10,3 |
| BF16, NVIDIA H200 | - | 13,1 | 10,3 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 13,7 | 10,4 |
| BF16, NVIDIA DGX Spark | - | 13,1 | 10,3 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint; solo las metricas de fidelidad de cuantizacion anteriores.

## Requisitos de hardware
- VRAM estimada: 10,5 GB de pesos en FP4, mas 5,4 GB de cache para un contexto de 32K; con los buffers de vLLM el autor recomienda planificar para una GPU de 24 GB.
- GPU recomendadas: NVIDIA H200 (GPU de referencia del autor) y NVIDIA DGX Spark (donde activa el redondeo de activaciones a 4 bits); tambien compatible con GPUs Blackwell para el modo W4A4.
- GPUs consumer: cabe en GPUs de 24 GB en VRAM por tamano de pesos, pero el autor solo valida y recomienda 24 GB o mas para servir con vLLM.
- Opciones de despliegue: vLLM 0.35.0 (comando documentado `vllm serve Xylolabs/Qwen3-14B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`); `transformers`; text-generation-inference y endpoints compatibles segun los tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-NVFP4 | 14B (Qwen3-14B, no verificado) | 32.768 | NVFP4 ModelOpt (FP4 E2M1), safetensors | apache-2.0 | Hugging Face | Perplejidad 13,4 WikiText-2 (H200, W4A16) |
| Qwen/Qwen3-14B | 14B | No disponible en esta ficha | BF16, safetensors | apache-2.0 | Hugging Face | Perplejidad 13,1 WikiText-2 |
| Otras cuantizaciones de Qwen3-14B (GGUF, AWQ, GPTQ) | 14B | Depende de la implementacion | GGUF / INT4 | apache-2.0 | Amplia | No disponibles en esta ficha |

No se dispone de datos de comparacion con modelos de la misma categoria distintos de Qwen3-14B y sus cuantizaciones; no disponibles otras alternativas verificables.

## Limitaciones y advertencias
- La cuantizacion FP4 introduce degradacion medible: KL media de 0,026 en W4A16 y 0,066 en W4A4, con top-1 agreement del 94,0% y 89,9% respectivamente. En GPUs Blackwell, donde se activan W4A4, la perdida es mayor.
- No se documentan sesgos conocidos, riesgos de alucinacion ni idiomas soportados en esta ficha; hay que remitirse a la model card de Qwen/Qwen3-14B para conocerlos.
- El ejemplo de servicio solo cubre un contexto de 32K con vLLM 0.35.0; el comportamiento en contextos mayores o con otras librerias no esta verificado.
- Los tres shards se reemplazaron el 2026-12-23; descargas anteriores deben renovarse por incompatibilidad de escalas en capas fusionadas.
- Licencia apache-2.0 heredada del modelo base; no hay restricciones adicionales declaradas, pero conviene verificar el NOTICE del repositorio antes de un uso comercial en produccion.
- El recuento de parametros del Hub no esta verificado, por lo que cualquier estimacion de tamano debe basarse en el peso del repositorio (10,6 GB) y no en ese recuento.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-14b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de assets/codigo Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-14B-NVFP4/blob/main/accuracy-by-size.csv
