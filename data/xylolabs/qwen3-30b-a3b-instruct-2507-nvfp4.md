# Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantizacion weight-only en formato NVFP4 (W4A16) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por Xylolabs mediante NVIDIA ModelOpt. El modelo base es un transformer MoE de Qwen con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto conversacional e instrucciones.

La cuantizacion reduce el tamano de los pesos de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards de safetensors, lo que permite servir un MoE de 30B en GPUs Hopper o Blackwell con mucha menos memoria. Los expertos enrutados del MoE usan FP4 con grupo de 16, mientras que atencion, routers, embeddings, norms y lm_head se mantienen en BF16/FP32 para preservar precision.

Es relevante ahora porque permite desplegar un modelo de 30B con calidad cercana al original (KL media de 0,018872 y 94,54% de acuerdo top-1 frente a la referencia BF16 en H200) usando vLLM con `--quantization modelopt`, algo especialmente util en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | ~3B (segun nombre A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only W4A16 (grupo 16 en expertos MoE); atencion, routers, embeddings, norms y lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer con arquitectura Mixture-of-Experts (qwen3_moe): de los 30B parametros totales solo se activan alrededor de 3B por token, lo que reduce el coste computacional en inferencia frente a un denso equivalente. La cuantizacion aplicada es weight-only NVFP4 (W4A16) generada con NVIDIA ModelOpt: los expertos enrutados se almacenan en FP4 con granularidad de grupo 16, mientras que las capas sensibles (atencion, routers, embeddings, norms y lm_head) permanecen en BF16/FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3-30B-A3B-Instruct-2507 y no se han incluido en la informacion proporcionada. La innovacion destacable de esta ficha es la cuantizacion NVFP4 con evaluacion de divergencia KL frente a la referencia BF16 en H200.

## Capacidades

- Generacion de texto conversacional e instrucciones (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-30B-A3B-Instruct-2507.
- Arquitectura MoE con ~3B parametros activos, lo que reduce el coste por token frente a un denso de 30B.
- Compatible con endpoints (`endpoints_compatible`) y con la libreria transformers.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).

## Casos de uso

- Servicio de chat en produccion con vLLM: el modelo se sirve con `vllm serve Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 --quantization modelopt` en GPUs Hopper o Blackwell, aprovechando los 18,094 GB de pesos para reducir el numero de GPUs necesarias frente a la version BF16 de 61,067 GB.
- Despliegue en una unica GPU H200 o B200: el tamano cuantizado de 18,094 GB deja margen de VRAM para cache KV y batching, permitiendo servir un MoE de 30B en un solo acelerador de gama alta.
- Evaluacion de calidad de cuantizacion: los datos de KL (0,018872 de media) y acuerdo top-1 (94,54%) permiten comparar NVFP4 frente a otras precisiones antes de adoptarlo en produccion.
- Generacion de texto en pipelines de transformers: al mantener el formato safetensors y la libreria transformers, se integra en flujos existentes de inferencia en PyTorch.
- Reduccion de costes de inferencia: al activar solo ~3B parametros por token y almacenar los expertos en FP4, se disminuye el ancho de banda de memoria por token frente al modelo BF16.
- Prototipado y pruebas en entornos con VRAM limitada: la reduccion de 61,067 GB a 18,094 GB facilita experimentar con un modelo de 30B en estaciones de trabajo con GPUs Hopper o Blackwell.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA H200 frente a la referencia PyTorch BF16:

| Metrica | Valor |
|---|---|
| Precision | W4A16 (NVFP4) |
| Tamano (GB) | 18,094 |
| Wiki KL | 0,018934 |
| Chat KL | 0,019676 |
| Held KL | 0,018006 |
| Mean KL | 0,018872 |
| Top-1 agreement | 94,54% |
| 33-item | 32/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card remite a BENCHMARKS.md y accuracy-by-size.csv para cifras completas y comparaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,094 GB; hay que sumar cache KV y overhead de runtime, por lo que se recomienda al menos 24-32 GB de VRAM para cargar el modelo con margen.
- GPU recomendadas: NVIDIA Hopper (H100, H200) o Blackwell, segun la model card, que indica servir con vLLM en estas arquitecturas.
- Cabe en consumer GPU: no disponible de forma explicita; por tamano de pesos (18,094 GB) solo encajaria en GPUs consumer de 24 GB o mas con margen muy ajustado, dato no confirmado en la informacion.
- Opciones de despliegue: vLLM con `--quantization modelopt` (metodo indicado por el autor); compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B totales, ~3B activos | no disponible | NVFP4 W4A16, 18,094 GB | Apache 2.0 | Hugging Face (212 descargas) |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales, ~3B activos | no disponible | BF16, 61,067 GB | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (INT8, AWQ, GPTQ) | 30B totales, ~3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo base BF16 y a la propia cuantizacion NVFP4, ya que no se han proporcionado datos de alternativas cuantizadas concretas.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: KL media de 0,018872 y 94,54% de acuerdo top-1, es decir, aproximadamente un 5,5% de tokens con prediccion distinta a la referencia.
- Requiere GPU NVIDIA Hopper o Blackwell y vLLM con soporte `modelopt`; no se garantiza funcionamiento en hardware anterior ni en otros runtimes.
- Los pesos estan en formato ModelOpt safetensors; no se menciona soporte GGUF ni compatibilidad con llama.cpp u Ollama.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto no disponible en la informacion proporcionada.
- Sesgos conocidos y riesgo de alucinacion: no disponibles de forma especifica; heredados del modelo base Qwen3-30B-A3B-Instruct-2507.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse LICENSE, NOTICE y MANIFEST del repositorio.
- El recuento de parametros no esta verificado; el tamano de 30B y ~3B activos proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
