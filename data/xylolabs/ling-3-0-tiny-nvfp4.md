# Xylolabs/Ling-3.0-tiny-NVFP4

## Resumen

Ling-3.0-tiny-NVFP4 es una version cuantizada en NVFP4 del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs como proyecto comunitario independiente. Se trata de un modelo de generacion de texto con arquitectura `bailing_hybrid`, que combina capas densas con capas MoE (mixture of experts) y proyecciones de atencion de tipo KDA/MLA. La cuantizacion se ha aplicado exclusivamente a las 8.832 proyecciones lineales de los expertos enrutados (128 expertos por capa, capas 1 a 23), manteniendo en BF16 sin perdida la capa densa 0, las proyecciones de atencion, los expertos compartidos, los routers, los embeddings y el `lm_head`.

El modelo esta pensado para servirse en vLLM y SGLang mediante el formato `compressed-tensors` (`nvfp4-pack-quantized`), con pesos en FP4 E2M1 y escalas de bloque FP8 E4M3 de grupo 16. El repositorio ocupa 5,8 GB, lo que facilita el despliegue en GPUs con poca memoria y en aceleradores como NVIDIA DGX Spark. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que demuestra que una cuantizacion FP4 calibrada con OBS/GPTQ sobre los expertos MoE conserva practicamente la calidad del checkpoint BF16 original: la perplejidad en WikiText-2 pasa de 19,2 a 19,5 en H200, con una KL media de 0,0688 frente al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformers, custom_code): capas densas + MoE con atencion KDA/MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (segun el comando de ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16); pesos BF16 en capas no cuantizadas |
| Idiomas soportados | no disponible (corpus de calibracion bilingue, idiomas no especificados) |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base, inclusionAI/Ling-3.0-tiny, emplea una arquitectura hibrida denominada `bailing_hybrid` que combina una capa densa inicial (capa 0) con capas MoE que contienen 128 expertos enrutados por capa en las capas 1 a 23. Las proyecciones de atencion son de tipo KDA/MLA, y el modelo incluye expertos compartidos y routers MoE. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de Xylolabs aplica FP4 E2M1 a las 8.832 proyecciones lineales de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`), con escalas de bloque FP8 E4M3 de grupo 16 y escalas globales por experto. Los pesos se calibraron con OBS/GPTQ sobre un corpus bilingue, con escalas globales unificadas de gate/up por experto. Todo lo demas (capa densa 0, atencion KDA/MLA, expertos compartidos, routers, embeddings y `lm_head`) permanece en BF16 sin perdida. El checkpoint se construyo a partir de la revision upstream `9a98e35f` de inclusionAI/Ling-3.0-tiny.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repo).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no documentadas explicitamente en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: el corpus de calibracion es bilingue, pero no se especifican los idiomas soportados.
- Modo de pensamiento (thinking): no documentado.
- Vision o audio: no disponible.

## Casos de uso

- Servicio de generacion de texto en produccion con vLLM: el modelo se sirve con `vllm serve Xylolabs/Ling-3.0-tiny-NVFP4 --trust-remote-code --max-model-len 32768 --max-num-seqs 64`, lo que permite atender hasta 64 secuencias concurrentes con contexto de 32K tokens en una sola GPU H200 o DGX Spark.
- Despliegue en hardware con memoria limitada: al ocupar 5,8 GB en disco y mantener calidad cercana a BF16 (perplejidad 19,5 frente a 19,2 en WikiText-2), es adecuado para entornos con GPUs de gama media o aceleradores compactos.
- Aplicaciones conversacionales multi-turno: el modelo esta etiquetado como `conversational` y soporta ventanas de 32.768 tokens, suficiente para dialogos largos con historial extenso.
- Evaluacion de tecnicas de cuantizacion FP4: el repositorio incluye graficas y CSV de precision por tamano (`accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`) que lo convierten en referencia para comparar NVFP4 calibrado con OBS/GPTQ frente a RTN.
- Integracion en pipelines de inferencia con SGLang: el formato `compressed-tensors` `nvfp4-pack-quantized` esta soportado tanto en vLLM como en SGLang, lo que facilita su inclusion en infraestructuras existentes.
- Experimentacion academica con arquitecturas MoE hibridas: al mantener los routers y expertos compartidos en BF16, permite estudiar el impacto de cuantizar solo las proyecciones de expertos enrutados.

## Benchmarks y rendimiento

Precision frente al checkpoint BF16 (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,81 GB | 0,106748 | 93,83% | 0,036230 | 95,27% | 0,063466 | 93,97% | 0,068815 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 5,81 GB | 0,190012 | 91,77% | 0,076437 | 93,17% | 0,131580 | 91,54% | 0,132677 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 5,81 GB | 0,145944 | 92,76% | 0,057845 | 93,99% | 0,100962 | 92,66% | 0,101584 | - |
| RTN NVFP4 mismo tamano (W4A4) | 5,81 GB | 0,230691 | 90,94% | 0,094270 | 92,24% | 0,158297 | 91,09% | 0,161086 | - |

Perplejidad servida en vLLM:

| Servido en vLLM | Redondeo | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 19,5 | 17,7 |
| BF16, NVIDIA H200 | - | 19,2 | 17,6 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 20,0 | 18,2 |
| BF16, NVIDIA DGX Spark | - | 19,2 | 17,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,8 GB en disco; la VRAM necesaria sera algo superior por el estado KV y las capas en BF16, pero no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA H200 (verificado en la model card) y NVIDIA DGX Spark (verificado). No se documentan otras GPU.
- Cabe en GPU de consumo: no disponible; no se ha verificado en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (verificado con `vllm serve` en la version 0.35.0rc1.dev499) y SGLang (mencionado como soportado). No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-NVFP4 (este) | no disponible | 32.768 | PPL WikiText-2 19,5 (H200) | MIT | Hugging Face, vLLM, SGLang |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | PPL WikiText-2 19,2 (H200) | MIT (segun el repo cuantizado) | Hugging Face |
| Ling-3.0-tiny-MLX-8bit | no disponible | no disponible | no disponible | MIT | Hugging Face (formato MLX) |
| Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | no disponible | no disponible | MIT | Hugging Face (formato Tensix) |

No se dispone de datos de parametros ni de benchmarks de modelos comparables de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; debe asumirse el comportamiento tipico de un modelo de lenguaje.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 32.768 tokens; los idiomas soportados no se especifican.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales, pero debe conservarse el aviso de licencia y el NOTICE del repositorio.
- Caveats para produccion: requiere `--trust-remote-code` en vLLM por el codigo personalizado de la arquitectura `bailing_hybrid`; el soporte de cuantizacion NVFP4 depende de versiones recientes de vLLM/SGLang (verificado en vLLM 0.35.0rc1.dev499); el proyecto es comunitario e independiente, no afiliado a Tenstorrent Inc. ni a inclusionAI; la cuantizacion solo cubre las proyecciones de expertos enrutados, por lo que el resto del modelo sigue en BF16 y no se beneficia de la reduccion de precision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision upstream: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
