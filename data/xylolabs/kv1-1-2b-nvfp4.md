# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es la version cuantizada en formato NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo klein-ml/KV1-1.2B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de aproximadamente 1.200 millones de parametros, construido sobre la arquitectura lfm2 (familia de transformers con atencion hibrida) y orientado a conversacion y texto general. La cuantizacion se ha realizado con ModelOpt mediante GPTQ/OBS en grupos de 16 pesos, con escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un modelo de 1.2B en precision de 4 bits con calidad cercana al modelo original en BF16: el autor reporta una divergencia de solo 8 y 0 tokens coincidentes en dos prompts greedy frente a BF16, y una media de KL de 0,0327 en W4A16 (frente a 0,0417 de un Q4_K_M estandar de llama.cpp). El checkpoint pesa 0,851 GB, lo que permite desplegarlo en GPUs de consumo y en entornos con VRAM limitada.

La licencia es "other" y hereda la del modelo base fijado en la revision upstream 56695c436711; no se especifican idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (transformer de la familia LFM2, segun tag de la model card) |
| Parametros totales | 1.2B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, pesos en grupos de 16 con escalas globales compartidas); W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de klein-ml/KV1-1.2B en la revision 56695c436711) |
| Formato de pesos | safetensors (repo de 0,9 GB; checkpoint cuantizado de 0,851 GB) |

## Arquitectura y entrenamiento

El modelo base es klein-ml/KV1-1.2B, etiquetado como `lfm2`, una arquitectura de transformer de la familia LFM2 de 1.2B parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion: Xylolabs aplica ModelOpt NVFP4 con GPTQ/OBS en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten sus escalas FP4 globales. El autor evalua dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas de entrada calibradas). La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper se ejecuta con `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16. En vLLM 0.34.0 sobre Hopper el modelo genero texto coherente en dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir del BF16.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento y generacion de texto general a escala 1.2B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.
- Compatible con endpoints (`endpoints_compatible`) y con el pipeline `text-generation` de transformers.

## Casos de uso

- Despliegue en GPUs de consumo: con 0,851 GB de pesos en NVFP4, el modelo cabe en tarjetas de 8 GB o menos y permite servir generacion de texto en local con vLLM (`--quantization modelopt_fp4`) o mediante conversiones a GGUF.
- Asistentes conversacionales ligeros: el tag `conversational` y el formato de chat indican uso en dialogos multi-turno; su tamano permite ejecutarlo en portatiles con GPU dedicada o en servidores de bajo coste.
- Evaluacion de cuantizacion en pipelines de investigacion: el checkpoint incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio reproducible para comparar NVFP4 con Q4_K_M y otras cuantizaciones.
- Servido con vLLM en produccion: el ejemplo oficial `vllm serve Xylolabs/KV1-1.2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024` permite integrarlo como endpoint compatible con la API de OpenAI en infraestructura Hopper o Blackwell.
- Prototipado de aplicaciones de texto en entornos con VRAM restringida: al ocupar menos de 1 GB en pesos, deja espacio para cache KV y otros componentes en la misma GPU.
- Benchmarking de kernels FP4: util para validar `HummingNvFp4LinearKernel` en Hopper y la aceleracion W4A4 nativa en Blackwell antes de migrar modelos mayores.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (la media da igual peso a WikiText-2, chat y texto held-out; W4A4 usa activaciones FP4 simuladas con escalas calibradas):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 0,851 GB | 0,032148 | 90,55% | 0,030247 | 91,93% | 0,035745 | 90,17% | 0,032713 | 20/33 |
| Xylolabs NVFP4-W4A4 | 0,851 GB | 0,104894 | 83,11% | 0,076077 | 86,94% | 0,107665 | 83,61% | 0,096212 | 21/33 |

Comparacion reportada: W4A16 obtiene 20/33 con Mean KL 0,032713, frente a llama.cpp Q4_K_M con 21/33 y Mean KL 0,041715. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB solo en pesos; con cache KV y overhead de runtime, el consumo real depende de la longitud de contexto configurada (el ejemplo usa `--max-model-len 1024`).
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion W4A4 nativa.
- Cabe en GPU de consumo: si, dado el tamano de 0,851 GB, es compatible con tarjetas de 8 GB o menos (por ejemplo RTX 3060, RTX 4060, RTX 4070), siempre que se disponga de un runtime que soporte NVFP4 o se convierta a GGUF.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (verificado por el autor); llama.cpp mediante conversion a GGUF (el autor compara con Q4_K_M); Ollama y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponible; solo se reporta coherencia en dos prompts greedy con 8 y 0 tokens coincidentes antes de divergir del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-NVFP4 | 1.2B | no disponible (ejemplo con 1024) | Mean KL 0,0327 (W4A16), 20/33 greedy | other | Hugging Face, vLLM 0.34.0 |
| klein-ml/KV1-1.2B (base BF16) | 1.2B | no disponible | Referencia BF16 del autor | other | Hugging Face |
| llama.cpp Q4_K_M del mismo modelo | 1.2B | no disponible | Mean KL 0,0417, 21/33 greedy | other | GGUF via llama.cpp |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y se hereda de klein-ml/KV1-1.2B en la revision 56695c436711; debe revisarse el texto completo antes de cualquier uso comercial.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper solo se dispone de W4A16 con `HummingNvFp4LinearKernel`.
- La variante W4A4 pierde calidad de forma notable frente a W4A16 (Mean KL 0,0962 frente a 0,0327; top-1 de 83,1% frente a 90,6% en WikiText-2).
- En la evaluacion greedy, el modelo diverge del BF16 tras 8 y 0 tokens en dos prompts, lo que indica que la cuantizacion puede alterar salidas en generacion determinista.
- No se especifican idiomas soportados ni tamano de contexto oficial; el ejemplo de despliegue limita el contexto a 1024 tokens.
- El recuento de parametros de 1.2B procede del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos o VRAM.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El modelo base es de 1.2B parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Revision upstream fijada: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Model card upstream: https://huggingface.co/klein-ml/KV1-1.2B/blob/56695c436711cd6af059b84aa9d63cf0cc80866c/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/kv1-1.2b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
