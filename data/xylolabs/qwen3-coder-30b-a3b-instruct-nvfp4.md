# Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una cuantizacion weight-only en formato NVFP4 (`W4A16_NVFP4`) del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, publicada por Xylolabs. El objetivo es reducir el peso en disco y en memoria de 61,067 GB en BF16 a 18,094 GB (repartidos en 4 shards) manteniendo la fidelidad respecto al modelo original, medida mediante divergencia KL y acuerdo top-1 sobre ventanas de 512 tokens.

La cuantizacion aplica FP4 con grupos de 16 a los pesos lineales de atencion y de los expertos enrutados del bloque MoE, mientras que routers, embeddings, normas y `lm_head` permanecen en BF16/FP32. Se distribuye en formato safetensors de NVIDIA ModelOpt y esta pensada para servirse con vLLM usando `--quantization modelopt`, lo que la hace relevante para desplegar un modelo de codigo MoE de 30B en GPUs de 32 GB o en dispositivos con memoria unificada como NVIDIA DGX Spark.

El modelo hereda las capacidades del base (generacion de codigo, razonamiento y uso de herramientas) y la licencia Apache 2.0. La ficha se centra en los datos verificables de la cuantizacion: tamano, metricas de fidelidad, requisitos de memoria y comando de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_moe`, segun tags del repo) |
| Parametros totales | No disponible (el recuento de parametros de HF no esta verificado) |
| Parametros activos | No disponible (el nombre indica 30B-A3B, sin confirmacion en la informacion) |
| Longitud de contexto | 32K en la configuracion de ejemplo de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 weight-only (`W4A16_NVFP4`), FP4 con grupos de 16 en pesos lineales de atencion y expertos enrutados; routers, embeddings, normas y `lm_head` en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (`qwen3_moe`) orientado a generacion de codigo en modo instruct. Esta publicacion no entrena el modelo: aplica una cuantizacion weight-only NVFP4 con NVIDIA ModelOpt sobre los pesos del base `Qwen/Qwen3-Coder-30B-A3B-Instruct` (revision `b2cff646eb4b`). Los pesos lineales de atencion y de los expertos enrutados se cuantizan a FP4 con escalas por grupo de 16; las capas sensibles (routers, embeddings, normas y `lm_head`) se conservan en BF16/FP32 para limitar la degradacion.

La evaluacion de fidelidad frente a BF16 se realiza con la divergencia KL y el acuerdo top-1 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas held-out de 512 tokens, aplicando las escalas que usa vLLM. El resultado es una KL media de 0,03328 y un acuerdo top-1 del 93,16 %. En perplexidad servida en vLLM sobre DGX Spark, la version NVFP4 obtiene 14,3 en WikiText-2 y 11,9 en held-out, frente a 13,9 y 11,8 del BF16. No se detallan datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y codigo en modo instruct (conversacional), heredada del modelo base.
- Razonamiento de varios pasos y resolucion de problemas de programacion, segun la naturaleza del base Qwen3-Coder.
- Integracion con agentes de codigo mediante vLLM, con prompt de arranque incluido en la model card para que un agente lo despliegue.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Modo vision o audio: no disponible.

## Casos de uso

- Asistente de codigo en IDE o CLI: servir el modelo con vLLM en una GPU de 32 GB y exponer un endpoint compatible con OpenAI para autocompletado, refactorizacion y explicacion de codigo, aprovechando la reduccion de 61 GB a 18 GB de pesos.
- Agentes de programacion autonomos: el modelo puede ejecutarse en un nodo con DGX Spark o GPU de 32 GB y atender bucles de agente con contexto de hasta 32K tokens configurado en el ejemplo de despliegue.
- Generacion de codigo en pipelines de CI/CD: desplegar como servicio interno con vLLM y consumirlo desde jobs que generan pruebas, corrigen errores o revisan cambios, con coste de memoria muy inferior al BF16.
- Evaluacion de cuantizaciones en produccion: usar las metricas de KL y top-1 publicadas (mean KL 0,03328, top-1 93,16 %) como referencia para decidir si el modelo cuantizado cumple el umbral de calidad exigido.
- Prototipado en hardware de memoria unificada: el modelo cabe en un DGX Spark con `--gpu-memory-utilization 0.8`, lo que permite trabajar con un MoE de 30B en un equipo de sobremesa de gama alta.
- Servicio de chat tecnico con contexto largo: con 32K de contexto y 3,2 GB de cache KV, puede gestionar conversaciones multi-turno sobre bases de codigo extensas.
- Docencia e investigacion: comparar el comportamiento de un modelo de codigo cuantizado a FP4 frente al BF16 en tareas controladas usando las ventanas de evaluacion publicadas.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas por el autor (ventanas de 512 tokens, escalas aplicadas por vLLM):

| Metrica | Valor |
|---|---:|
| Tamano | 18,09 GB |
| WikiText-2 KL | 0,03263 |
| Chat KL | 0,03499 |
| Held-out KL | 0,03222 |
| Mean KL | 0,03328 |
| Top-1 agreement | 93,16 % |

Perplexidad servida en vLLM en NVIDIA DGX Spark:

| Configuracion | WikiText-2 perplexity | Held-out perplexity |
|---|---:|---:|
| Xylolabs NVFP4 (weights only) | 14,3 | 11,9 |
| BF16 | 13,9 | 11,8 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso en disco y en memoria: 18,094 GB en 4 shards safetensors (frente a 61,067 GB en BF16).
- Cache KV para un contexto de 32K: 3,2 GB; con los buffers de vLLM, el autor recomienda planificar una GPU de 32 GB.
- GPU recomendadas: una GPU NVIDIA con soporte NVFP4 (arquitectura Blackwell); el autor valida el despliegue en una NVIDIA DGX Spark. GPU concretas como A100, H100 o RTX 4090: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el formato NVFP4 y el requisito de vLLM con `--quantization modelopt` condicionan el hardware compatible.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev1031 con `--quantization modelopt`); llama.cpp, Ollama o TGI no aparecen soportados en la informacion disponible.
- Latencia y throughput: no disponibles.
- Comando de referencia: `vllm serve Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 --quantization modelopt --max-model-len 32768 --gpu-memory-utilization 0.8`.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 (W4A16) | 18,09 GB | 32K (ejemplo vLLM) | Mean KL 0,03328; top-1 93,16 % frente a BF16 | Apache 2.0 | Hugging Face, safetensors ModelOpt, vLLM |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16, base) | 61,067 GB | No disponible en esta ficha | Referencia de fidelidad | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (incluidas en BENCHMARKS.md del repo) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (referenciadas en el repo) |

## Limitaciones y advertencias

- Requiere hardware con soporte NVFP4 y vLLM con `--quantization modelopt`; no es un formato portable a llama.cpp, Ollama u otros motores en la informacion disponible.
- La cuantizacion introduce una degradacion medible: KL media de 0,03328 y un acuerdo top-1 del 93,16 % con BF16; en perplexidad, la diferencia es de 14,3 frente a 13,9 en WikiText-2.
- El autor avisa de que el 23 de diciembre de 2026 se reemplazaron los cuatro shards (las capas que vLLM fusiona comparten una unica escala); descargas anteriores deben renovarse.
- Idiomas soportados no disponibles: no hay confirmacion del cobertura multilingue de esta publicacion.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion disponible; pueden heredarse del modelo base, no evaluado en esta ficha.
- El recuento de parametros de Hugging Face no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache 2.0 con NOTICE y MANIFEST; revisar atribuciones derivadas del modelo base antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-coder-30b-a3b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
