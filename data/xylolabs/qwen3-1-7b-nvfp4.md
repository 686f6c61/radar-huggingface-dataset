# Xylolabs/Qwen3-1.7B-NVFP4

## Resumen

Qwen3-1.7B-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs. Se trata de un checkpoint derivado que aplica cuantizacion de pesos en grupos de 16 mediante OBS/GPTQ con ModelOpt, manteniendo las activaciones en BF16 (modo W4A16) o simulando FP4 tambien en activaciones (W4A4). El objetivo es reducir el peso del modelo a aproximadamente 2 GB para facilitar su despliegue en GPUs con memoria limitada, especialmente en hardware Blackwell donde la aceleracion nativa FP4 esta disponible.

El modelo base Qwen3-1.7B es un transformer decoder-only de la familia Qwen3, disenado para generacion de texto, razonamiento, codigo y conversacion multilingue. Esta variante cuantizada preserva la licencia Apache 2.0 del modelo original y esta pensada para servir mediante vLLM con el backend `modelopt_fp4`.

La relevancia de esta ficha radica en que permite evaluar rapidamente si un modelo de 1.7B cuantizado a 4 bits es suficiente para un caso de uso concreto, con datos de degradacion medidos (KL divergence y top-1 agreement) frente al modelo en BF16 y frente a cuantizaciones GGUF convencionales como Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.7B (segun el modelo base; recuento del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa max-model-len 1024) |
| Tipos de cuantizacion | NVFP4 W4A16 y W4A4 (grupos de 16 pesos, OBS/GPTQ, ModelOpt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder-only con atencion causal estandar. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento (PTQ) de los pesos a FP4 en bloques de 16 pesos usando OBS/GPTQ con la herramienta ModelOpt de NVIDIA. El checkpoint se genero a partir de la revision fija `70d244cc86cc` del repositorio upstream de Qwen.

La innovacion principal es el formato NVFP4, que permite aceleracion nativa de GEMM en FP4 en GPUs Blackwell, mientras que en Hopper se ejecuta como weight-only FP4 GEMM con activaciones BF16 mediante el kernel `HummingNvFp4LinearKernel`. La model card reporta dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas calibradas). No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO en la informacion proporcionada, ya que estos corresponden al modelo base y no se detallan aqui.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredadas del modelo base Qwen3-1.7B.
- Razonamiento y generacion de codigo (capacidades del modelo base; no verificadas especificamente en esta cuantizacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.
- La model card confirma generacion de texto coherente en dos prompts greedy, con divergencia respecto a BF16 tras 8 y 0 tokens respectivamente.

## Casos de uso

- Despliegue en GPUs Blackwell con aceleracion FP4: el checkpoint esta disenado para aprovechar GEMM nativo en FP4, lo que reduce el coste computacional por token en inferencia de baja latencia.
- Servicio de chat ligero en produccion: con aproximadamente 2 GB de pesos, cabe en GPUs consumer de gama media y permite servir conversaciones multi-turno con vLLM usando `--quantization modelopt_fp4`.
- Prototipado rapido en entornos con VRAM limitada: permite cargar un modelo de 1.7B en GPUs de 8 GB o menos, dejando margen para KV cache y overhead del runtime.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion (KL y top-1) frente a BF16 y frente a GGUF Q4_K_M en un pipeline de seleccion de checkpoint.
- Generacion de texto en batch offline: el bajo peso del checkpoint facilita ejecutar varias instancias en una sola GPU para tareas de clasificacion, resumen o extraccion.
- Base para fine-tuning con QLoRA o adaptadores: al ser un modelo pequeno y cuantizado, sirve como punto de partida para experimentos de adaptacion con recursos modestos (requiere verificar compatibilidad del formato NVFP4 con el framework de entrenamiento).

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente al modelo en BF16 (KL divergence y top-1 agreement) sobre WikiText-2, chat y texto held-out:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 2.038 GB | 0.053752 | 91.24% | 0.057591 | 91.23% | 0.061798 | 89.05% | 0.057714 | 28/33 + 5/7 |
| NVFP4-W4A4 | 2.038 GB | 0.142102 | 84.75% | 0.157808 | 85.74% | 0.178925 | 82.39% | 0.159611 | 26/33 + 4/7 |

Comparativa reportada por el autor: W4A16 obtuvo 33/40 con KL media de 0.057714, frente a llama.cpp Q4_K_M con 31/40 y KL media de 0.100385. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB solo para pesos; anadir KV cache y overhead del runtime (depende de la longitud de contexto configurada).
- GPU recomendadas: NVIDIA Blackwell para aceleracion nativa W4A4; NVIDIA Hopper (H100) para weight-only FP4 GEMM con activaciones BF16 mediante `HummingNvFp4LinearKernel`.
- Cabe en GPU consumer: si, dado el tamano de pesos (~2 GB); modelos como RTX 4090 o inferiores con suficiente VRAM pueden alojarlo, aunque la aceleracion FP4 nativa requiere Blackwell.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (comando verificado en la model card). Otros backends (llama.cpp, Ollama, TGI) no estan confirmados para este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-NVFP4 | 1.7B | no disponible | NVFP4 W4A16/W4A4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (BF16) | 1.7B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B en GGUF Q4_K_M (llama.cpp) | 1.7B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

La comparativa de fidelidad reportada por el autor situa a W4A16 por encima de Q4_K_M en respuestas greedy (33/40 frente a 31/40) y en KL media (0.057714 frente a 0.100385). No se dispone de comparativas con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la variante W4A4 cae a 82-86% de top-1 agreement y KL media de 0.159611, notablemente peor que W4A16.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper solo se ejecuta como weight-only FP4 con activaciones BF16.
- El ejemplo de despliegue de la model card usa `--max-model-len 1024`; no se confirma la longitud de contexto maxima soportada tras la cuantizacion.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas especificas de esta cuantizacion; hereda las del modelo base Qwen3-1.7B.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones del modelo upstream y de Xylolabs incluidas en el repositorio.
- Compatibilidad con otros backends distintos de vLLM no confirmada; verificar antes de integrar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision fija del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Model card upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: no disponible como URL directa en la informacion proporcionada (referenciado en la model card)
