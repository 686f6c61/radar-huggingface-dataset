# Xylolabs/Qwen3-30B-A3B-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-NVFP4 es una version cuantizada en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-30B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la ha realizado Xylolabs mediante tecnicas OBS/GPTQ con la herramienta modelopt, aplicada a las 48 capas decoder MoE (192 lineales de atencion y 18.432 lineales de expertos), manteniendo routers, embeddings, normalizaciones y `lm_head` en BF16. El resultado ocupa 18,09 GB repartidos en 4 shards, frente al peso original en BF16.

El modelo base Qwen3-30B-A3B activa aproximadamente 3.000 millones de parametros por token sobre un total de 30.000 millones, lo que le permite ofrecer un rendimiento cercano a modelos densos de mayor tamano con un coste de inferencia mucho menor. Esta variante NVFP4 esta pensada para desplegarse en hardware Blackwell de NVIDIA (por ejemplo, una DGX Spark) usando vLLM con cuantizacion `modelopt_fp4`, reduciendo el consumo de memoria y manteniendo una divergencia KL media de 0,03130 frente al modelo en BF16 y una coincidencia top-1 del 93,50 %.

Es relevante ahora porque permite ejecutar un MoE de 30B en un unico nodo con GPU de gama profesional, con contexto de hasta 32.768 tokens, y con perdida de calidad medida y documentada. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30B (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3B (A3B, segun nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (modelopt); routers, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,094 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer decoder-only con arquitectura Mixture-of-Experts: 48 capas MoE con 192 lineales de atencion y 18.432 lineales de expertos en total. En cada token se activan aproximadamente 3.000 millones de parametros de los 30.000 millones totales, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Los detalles concretos del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta variante es la cuantizacion NVFP4 (W4A16) aplicada con OBS/GPTQ sobre las 48 capas MoE, manteniendo en BF16 los 48 routers (`mlp.gate`), los embeddings, las normalizaciones y la cabeza de salida `lm_head`. La cuantizacion se ha validado con vLLM 0.35.0rc1.dev1031 sobre una NVIDIA DGX Spark. La actualizacion del 22 de diciembre de 2026 corrigio un problema de escalas compartidas en capas que vLLM fusiona, que degradaba la precision de salida con los ficheros anteriores.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional y base.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado de Qwen3.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen3-30B-A3B.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3).
- Uso en agentes y flujos multi-paso con contexto de hasta 32.768 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos y documentacion de soporte, con un coste de inferencia reducido gracias a la activacion de solo ~3B parametros por token.
- Generacion de codigo en produccion: al soportar tool calling y heredar el modo de razonamiento de Qwen3, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores con llamadas a herramientas.
- Agentes autonomos multi-paso: la combinacion de contexto largo, tool calling y razonamiento permite construir agentes que planifican, ejecutan herramientas y verifican resultados en un unico modelo desplegado en una DGX Spark.
- Asistentes de documentacion tecnica: con 32K de contexto puede responder preguntas sobre manuales y bases de conocimiento extensas sin necesidad de recuperacion externa en muchos casos.
- Despliegue en infraestructura limitada: al ocupar 18,09 GB en NVFP4, cabe en una unica GPU profesional Blackwell, lo que lo hace adecuado para entornos on-premise con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y perplejidad frente a BF16, util para equipos que comparan formatos de cuantizacion antes de pasar a produccion.
- Prototipado de aplicaciones conversacionales: la licencia Apache 2.0 y el formato safetensors permiten integrarlo en prototipos comerciales sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo en BF16 publicadas por el autor (80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,03297 | 0,03133 | 0,02961 | 0,03130 | 93,50 % | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 12,8 | 10,2 |
| BF16, NVIDIA DGX Spark | - | 12,5 | 10,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,09 GB de pesos en NVFP4 mas overhead de KV cache y activaciones; con contexto de 32.768 tokens el consumo total depende del batch y de la configuracion de vLLM.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con vLLM 0.35.0rc1.dev1031); se requiere hardware compatible con NVFP4 (familia Blackwell de NVIDIA).
- Cabe en consumer GPU: no disponible; NVFP4 requiere soporte de hardware Blackwell, no disponible en GPUs consumer anteriores.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado: `vllm serve Xylolabs/Qwen3-30B-A3B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`). Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-NVFP4 | 30B totales / ~3B activos | 32.768 | NVFP4 W4A16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-30B-A3B (BF16) | 30B totales / ~3B activos | no disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-30B-A3B | 30B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | referenciadas en BENCHMARKS.md del repo |

Los datos de rendimiento de las alternativas no estan disponibles en la informacion proporcionada; el autor publica comparativas de KL y perplejidad en `BENCHMARKS.md` y `accuracy-by-size.csv`.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia medible frente a BF16: KL media de 0,03130 y coincidencia top-1 del 93,50 %, con perplejidad en WikiText-2 de 12,8 frente a 12,5 en BF16. Para tareas sensibles a la precision conviene validar con el modelo en BF16.
- Requiere hardware compatible con NVFP4 (Blackwell); no es desplegable en GPUs anteriores sin reconvertir los pesos.
- Los ficheros anteriores a la actualizacion del 22 de diciembre de 2026 tenian un problema de escalas en capas fusionadas por vLLM que degradaba la precision; es necesario usar la version actualizada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3-30B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una limitacion general de los modelos de lenguaje.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
