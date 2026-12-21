# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Qwen3.5-2B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de peso) del modelo multimodal Qwen/Qwen3.5-2B, publicada por Xylolabs. El checkpoint emplea pesos ModelOpt NVFP4 obtenidos mediante cuantizacion OBS/GPTQ en grupos de 16 pesos, manteniendo los pesos de vision y el proyector en precision BF16. El resultado es un repositorio de 2,6 GB que reduce el espacio de almacenamiento del modelo base y permite ejecutar inferencia con aceleracion FP4 nativa en GPU NVIDIA Blackwell, o con kernel weight-only FP4 sobre Hopper.

La relevancia de esta ficha radica en que documenta una cuantizacion agresiva de un modelo de 2B parametros con capacidad image-text-to-text, algo poco comun en el ecosistema de checkpoints NVFP4. El autor publica metricas de divergencia respecto al modelo BF16 (KL y top-1 en WikiText-2, chat y texto held-out), lo que permite evaluar el coste de precision de la cuantizacion antes de desplegarlo. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

No obstante, conviene senalar que la model card reporta coherencia limitada en generacion greedy (divergencia tras 1 y 4 tokens en dos prompts de prueba), por lo que el checkpoint debe tratarse como experimental y validarse en la tarea concreta antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.5-2B; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base se denomina 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (4 bits) con pesos cuantizados en grupos de 16; pesos de vision y proyector en BF16; soporte W4A16 y W4A4 (simulado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de la revision fijada del modelo base) |
| Formato de pesos | safetensors (ModelOpt NVFP4), libreria transformers |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen/Qwen3.5-2B en la revision `15852e8c1636`. La cuantizacion se realizo con ModelOpt NVFP4 usando OBS/GPTQ en grupos de 16 pesos, y los pesos del codificador de vision y del proyector se mantienen en BF16 para preservar la calidad multimodal. El modelo base es un transformer multimodal con pipeline `image-text-to-text`, aunque la model card no detalla el numero de capas, dimensiones ni datos de entrenamiento del modelo original.

La innovacion tecnica principal es el formato NVFP4 con kernel `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16 en NVIDIA Hopper, mientras que la aceleracion W4A4 nativa requiere NVIDIA Blackwell. El autor reporta que vLLM 0.34.0 ejecuto el checkpoint en Hopper y genero texto coherente en dos prompts greedy, con divergencia respecto a BF16 tras 1 y 4 tokens respectivamente. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con pesos de vision y proyector en BF16.
- Cuantizacion NVFP4 con soporte de inferencia W4A16 en Hopper y W4A4 nativo en Blackwell.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue via vLLM con `--quantization modelopt_fp4`.
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de bajo consumo de memoria en GPU Blackwell: el checkpoint ocupa 2,575 GB en disco y aprovecha la aceleracion W4A4 nativa de NVFP4, adecuado para servir un modelo multimodal de 2B en entornos con VRAM limitada.
- Prototipado de aplicaciones image-text-to-text: permite experimentar con entrada de imagen y texto en transformers o vLLM sin cargar el modelo base en BF16, util en entornos de desarrollo con una sola GPU.
- Servicio de generacion de texto conversacional en vLLM: la model card documenta el arranque con `vllm serve Xylolabs/Qwen3.5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`, lo que facilita integrarlo en endpoints compatibles con la API de OpenAI.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16 y frente a llama.cpp Q4_K_M, por lo que el checkpoint sirve como referencia para estudiar el impacto de NVFP4 en modelos pequenos.
- Investigacion sobre cuantizacion W4A16 frente a W4A4: la model card ofrece resultados simulados de W4A4 con escalas de entrada calibradas, util para analizar el coste de precision de activaciones en FP4.
- Despliegue en pipelines de CI/CD para pruebas de regresion de modelos cuantizados: al ser un repo de 2,6 GB con licencia Apache 2.0, puede descargarse en runners con GPU Hopper o Blackwell para validar coherencia antes de promover a produccion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad respecto al modelo BF16 (KL y top-1 en WikiText-2, chat y texto held-out), no benchmarks estandar como MMLU o HumanEval:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 2.575 GB | 0.022088 | 92.66% | 0.026934 | 91.99% | 0.030744 | 91.41% | 0.026589 | 23/33 + 5/7 |
| Xylolabs NVFP4-W4A4 | 2.575 GB | 0.076977 | 86.19% | 0.081912 | 86.47% | 0.099339 | 83.92% | 0.086076 | 23/33 + 3/7 |

El autor indica que W4A16 obtuvo 28/40 con mean KL 0.026589, frente a llama.cpp Q4_K_M con 26/40 y mean KL 0.045358. Los resultados W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,6 GB (2,575 GB segun la model card); la VRAM efectiva depende de la longitud de contexto y de las activaciones, no disponible en la informacion proporcionada.
- GPU recomendadas: NVIDIA Hopper (H100) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion W4A4 nativa.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; la model card solo menciona Hopper y Blackwell.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; transformers (libreria declarada). No se mencionan llama.cpp, Ollama ni TGI para este checkpoint NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | No disponible (base 2B) | No disponible | Mean KL 0.026589 (W4A16), 28/40 greedy | Apache 2.0 | Hugging Face, 290 descargas |
| Qwen/Qwen3.5-2B (base BF16) | 2B (segun nombre) | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M del mismo base | No disponible | No disponible | Mean KL 0.045358, 26/40 greedy | Apache 2.0 (heredada) | No disponible |

La comparativa se limita a las variantes citadas en la model card; no se dispone de datos de otros modelos de 2B multimodales para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Divergencia temprana respecto a BF16 en generacion greedy: 1 y 4 tokens en los dos prompts probados, lo que sugiere baja fidelidad en decodificacion greedy.
- La cuantizacion W4A4 solo se ha evaluado con activaciones FP4 simuladas; el rendimiento real en Blackwell no esta verificado en la informacion proporcionada.
- El checkpoint requiere kernel especifico (`HummingNvFp4LinearKernel`) y vLLM 0.34.0; no se documenta compatibilidad con otros runtimes.
- La longitud de contexto no esta especificada; el ejemplo de despliegue limita a 1024 tokens.
- Los idiomas soportados no estan documentados.
- El recuento de parametros del repo no esta verificado; no debe inferirse VRAM a partir de el.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 heredada de la revision fijada del modelo base; revisar las notas de licencia incluidas en el repo antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
