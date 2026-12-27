# Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4

## Resumen

Qwen2.5-Coder-7B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, publicada por el usuario Xylolabs. El modelo base es un transformer denso de 7.000 millones de parametros especializado en generacion de codigo, con soporte de instrucciones conversacionales y una ventana de contexto de 32.768 tokens en la configuracion de despliegue indicada.

La cuantizacion, realizada con ModelOpt en el esquema W4A16_NVFP4, reduce el peso de los archivos a 5,85 GB repartidos en dos shards, manteniendo embeddings, lm_head y layer norms en BF16. Segun la model card, la divergencia KL media frente a BF16 sobre ventanas de 512 tokens es de 0,01346, con un 94,58 % de acuerdo top-1, lo que la hace adecuada para ejecucion en hardware NVIDIA con soporte FP4 (por ejemplo, una DGX Spark con vLLM), manteniendo una fidelidad cercana al modelo original.

Su relevancia practica radica en que permite servir un modelo de codigo de 7B con una huella de memoria notablemente reducida sin perdida apreciable de calidad en generacion, algo util para despliegues locales y entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7B (segun el modelo base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el comando de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (weights 4 bits, activaciones 16 bits) con ModelOpt; embeddings, lm_head y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 5,85 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-Coder-7B-Instruct original, un transformer denso de la familia Qwen2. La cuantizacion se ha realizado con NVIDIA ModelOpt en formato NVFP4 W4A16: los pesos de las capas lineales se almacenan en 4 bits de punto flotante con escalas FP8/FP16, mientras que las activaciones se procesan en 16 bits. Las capas `embed_tokens`, `lm_head` y las layer norms permanecen en BF16 para preservar la precision en los extremos del modelo.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card incluye una evaluacion de fidelidad de la cuantizacion frente al modelo BF16: divergencia KL media de 0,01346 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con 94,58 % de acuerdo top-1. La perplexity servida en vLLM sobre WikiText-2 es de 15,2 (frente a 15,0 en BF16) y 16,6 en held-out (igual que BF16). Se indica que el 2026-12-22 se reemplazaron ambos shards para unificar escalas en capas fusionadas por vLLM.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (capacidad heredada del modelo base).
- Razonamiento sobre codigo: explicacion, depuracion, refactorizacion y generacion de tests.
- Modo conversacional con formato instruct (etiquetas de chat del modelo base).
- Relleno de codigo (fill-in-the-middle), herencia del modelo base Qwen2.5-Coder.
- Razonamiento matematico y de logica basica.
- Multiples idiomas naturales y de programacion (no se detalla la lista en la informacion proporcionada).
- Sin capacidades de vision ni audio.

## Casos de uso

- Autocompletado y asistente de codigo en IDE: servir el modelo cuantizado en vLLM sobre una GPU con soporte FP4 permite autocompletar y generar codigo en local con 32K tokens de contexto, reduciendo la memoria necesaria frente a BF16.
- Generacion de tests unitarios y documentacion: el modelo puede recibir una funcion completa y producir tests o docstrings en un solo paso, aprovechando la ventana de 32.768 tokens para incluir contexto de archivo.
- Depuracion y explicacion de errores: introduciendo el stack trace y el codigo relevante, el modelo propone correcciones y explica la causa, util en pipelines de CI donde se analizan fallos automaticamente.
- Migracion y refactorizacion de codigo: el modelo puede transformar fragmentos entre lenguajes o actualizar APIs, con el contexto amplio necesario para mantener coherencia en archivos medianos.
- Despliegue en hardware compacto (NVIDIA DGX Spark u GPUs con capacidad FP4): permite servir el modelo en un unico dispositivo con 5,85 GB de pesos y configuracion `--gpu-memory-utilization 0.8`.
- Integracion en agentes de codigo: el modelo base Qwen2.5-Coder-7B-Instruct soporta instrucciones conversacionales; puede integrarse en flujos de agente en vLLM siempre que el framework utilice las convenciones de chat del modelo base.
- Prototipado educativo y entornos sin GPU de gran VRAM: permite experimentar con un modelo de 7B especializado en codigo en equipos de memoria limitada gracias a la cuantizacion 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval ni GSM8K). La model card solo incluye metricas de fidelidad de cuantizacion:

| Metrica | NVFP4 W4A16 | BF16 (referencia) |
|---|---|---|
| Tamano | 5,85 GB | no disponible en la ficha |
| WikiText-2 KL | 0,01458 | 0 (referencia) |
| Chat KL | 0,013635 | 0 (referencia) |
| Held-out KL | 0,01217 | 0 (referencia) |
| Mean KL | 0,01346 | 0 (referencia) |
| Top-1 agreement | 94,58 % | 100 % |
| WikiText-2 perplexity (vLLM) | 15,2 | 15,0 |
| Held-out perplexity (vLLM) | 16,6 | 16,6 |
| Respuestas (7/7) | 7/7 | 7/7 |

## Requisitos de hardware

- VRAM estimada: 5,85 GB de pesos en NVFP4 W4A16, mas espacio para KV cache y activaciones BF16; con `--max-model-len 32768` la VRAM total depende del batch y de la configuracion de atencion.
- GPU recomendadas: NVIDIA DGX Spark (configuracion probada en la model card), GPUs NVIDIA con soporte NVFP4 (Blackwell y equivalentes); en GPUs sin soporte FP4 no podra ejecutarse la cuantizacion nativa.
- Cabe en GPU de consumo: no disponible (requiere soporte FP4 en hardware NVIDIA, no disponible en tarjetas consumer convencionales hasta donde indica la informacion).
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando validado en vLLM 0.35.0rc1.dev1031). No se mencionan llama.cpp, Ollama ni TGI para esta cuantizacion, y el formato NVFP4 no es compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 | 7B | 32.768 (configuracion vLLM) | NVFP4 W4A16 (5,85 GB) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 (segun modelo base) | BF16 | Apache 2.0 | Hugging Face |
| Otros quants del mismo modelo (GPTQ, AWQ, etc.) | 7B | 32.768 | 4 bits enteros | Apache 2.0 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Alucinaciones: como cualquier LLM de codigo de 7B, puede generar APIs inexistentes o fragmentos sintacticamente correctos pero logicamente erroneos.
- Requiere hardware NVIDIA con soporte FP4 para ejecutar la cuantizacion NVFP4; no es portable a CPU ni a GPUs sin dicha capacidad.
- La cuantizacion introduce una perdida minima pero medible (KL medio 0,01346, top-1 94,58 %), por lo que tareas sensibles a precisión extrema podrian requerir el modelo BF16.
- Idiomas soportados no documentados en la ficha; hereda los del modelo base, pero no se detalla la lista.
- No hay benchmarks estandar publicados (HumanEval, MMLU, etc.) para verificar rendimiento frente a alternativas.
- Los shards se reemplazaron el 2026-12-22; descargas anteriores deben renovarse para usar las escalas unificadas.
- Licencia Apache 2.0: uso comercial permitido sujeto a los terminos de la licencia y al NOTICE del repositorio.
- El soporte de despliegue validado es vLLM; otros servidores no se han probado segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Guia de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-7b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de assets referenciado: https://github.com/XylolabsInc/tensix-bfp-gptq
