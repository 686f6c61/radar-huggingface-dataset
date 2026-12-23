# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo NVIDIA Nemotron-3 Nano 30B-A3B, publicada por Xylolabs. Se trata de una cuantizacion weight-only en formato ModelOpt safetensors que reduce el peso de los 63,157 GB del checkpoint BF16 original a 19,326 GB repartidos en 5 shards, aproximadamente un 69 % menos de almacenamiento.

El modelo base es un MoE (mixture of experts) de 30.000 millones de parametros totales con 3.000 millones de parametros activos por token, lo que permite un coste de inferencia propio de un modelo de 3B manteniendo la capacidad de un 30B. La cuantizacion aplica FP4 con grupo de 16 a los expertos MoE enrutados y compartidos y a la mayoria de proyecciones Mamba-2, mientras que la atencion, los routers, los embeddings, las normalizaciones y el `lm_head` permanecen en BF16/FP32.

Su relevancia actual reside en que ofrece una alternativa de despliegue mucho mas ligera que el BF16 sin perdida apreciable de calidad: la divergencia KL media frente a la referencia BF16 es de 0,025714 y la concordancia top-1 es del 93,20 %, con una perplejidad en WikiText-2 de 11,5 frente a 11,4 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Nemotron-H, con capas Mamba-2 y atencion) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16), grupo de 16; expertos MoE y proyecciones Mamba-2 en FP4, atencion/routers/embeddings/norms/lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (formato ModelOpt, 5 shards, 19,326 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H, un diseno hibrido que combina capas Mamba-2 (modelos de espacio de estados) con capas de atencion y una mezcla de expertos (MoE). La variante cuantizada conserva la estructura del modelo original y solo modifica la precision de los pesos: los expertos MoE enrutados y compartidos, junto con la mayoria de las proyecciones Mamba-2, se almacenan en FP4 con grupo de 16, mientras que los componentes sensibles a la precision (atencion, routers, embeddings, normalizaciones y `lm_head`) se mantienen en BF16/FP32. La cuantizacion se ha generado con ModelOpt y se sirve con el backend `modelopt` de vLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card de esta variante no documenta el proceso de entrenamiento del modelo original, solo el procedimiento de cuantizacion y las mediciones de precision frente a la referencia BF16 en H200.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron-3 Nano 30B-A3B, no detalladas en la model card de esta variante.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion compatible con endpoints (`endpoints_compatible`) y con `custom_code` en transformers.

## Casos de uso

- Despliegue en produccion con vLLM: el modelo se sirve con `vllm serve ... --quantization modelopt --trust-remote-code --max-num-seqs 64`, lo que permite atender peticiones concurrentes con un checkpoint de 19,3 GB en una sola GPU H200.
- Reduccion de costes de infraestructura: al pasar de 63,157 GB en BF16 a 19,326 GB en NVFP4, se reduce el numero de GPUs necesarias o se libera VRAM para aumentar el tamano de lote y la concurrencia.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con metricas de KL y concordancia top-1, utiles para decidir entre NVFP4 y GGUF Q4_K_M en funcion de la precision exigida.
- Servicio de chat multi-turno: el modelo esta etiquetado como conversacional y su perplejidad en texto de chat (KL de 0,020997) es la mas baja de las tres categorias medidas, lo que lo hace adecuado para asistentes conversacionales.
- Inferencia de bajo coste por token: al activar solo 3B parametros por token, el coste computacional por peticion es mucho menor que el de un modelo denso de 30B, adecuado para cargas de trabajo de alto volumen.
- Integracion en pipelines de transformers: al estar en formato safetensors con `library_name: transformers` y `custom_code`, puede cargarse directamente en aplicaciones Python que ya usen la libreria.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, realizadas en una NVIDIA H200 con la referencia PyTorch BF16:

| Quant | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 19,326 | 0,026927 | 0,020997 | 0,029219 | 0,025714 | 93,20 % | 33/33 + 7/7 |
| Stock llama.cpp Q4_K_M | GGUF | 24,515 | 0,026800 | 0,022320 | 0,033280 | 0,027467 | 93,01 % | 31/33 |

Perplejidad con vLLM 0.35.0 en una H200:

| Metrica | NVFP4 | BF16 |
|---|---:|---:|
| WikiText-2 | 11,5 | 11,4 |
| Texto held-out | 20,1 | 20,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 19,326 GB en disco; en GPU hay que anadir la memoria de activaciones, cache KV y overhead del runtime de vLLM, por lo que se recomienda un margen por encima de los 20 GB.
- GPU recomendadas: NVIDIA H200, que es la plataforma donde se han realizado las mediciones oficiales.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; la cuantizacion NVFP4 requiere soporte de FP4 en hardware, por lo que no se garantiza su ejecucion en GPUs consumer.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt --trust-remote-code`; tambien es posible usar transformers por el formato safetensors. No se documenta soporte para llama.cpp, Ollama ni TGI con este formato NVFP4.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Tamano (GB) | Mean KL | Top-1 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 | 30B totales / 3B activos | W4A16 NVFP4 | 19,326 | 0,025714 | 93,20 % | nvidia-nemotron-open-model-license |
| llama.cpp Q4_K_M (mismo modelo base) | 30B totales / 3B activos | GGUF Q4_K_M | 24,515 | 0,027467 | 93,01 % | nvidia-nemotron-open-model-license |
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (modelo base) | 30B totales / 3B activos | BF16 | 63,157 | referencia | referencia | nvidia-nemotron-open-model-license |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion minima pero medible: la perplejidad en WikiText-2 sube de 11,4 a 11,5 y la concordancia top-1 es del 93,20 %, no del 100 %.
- Requiere hardware con soporte de FP4; no se documenta su funcionamiento en GPUs sin esa capacidad.
- Es necesario usar `--trust-remote-code` y el backend `modelopt` de vLLM 0.35.0 o superior; versiones anteriores no cargan correctamente el modelo.
- Si se descargo el repositorio antes del 2026-12-22, hay que obtener el nuevo `config.json`, ya que vLLM no podia cargar el modelo con el anterior.
- La licencia `nvidia-nemotron-open-model-license` no es una licencia open source estandar; es necesario revisar sus terminos antes de un uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- El recuento de parametros del nombre del modelo no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- El modelo es una cuantizacion derivada; cualquier limitacion del modelo base Nemotron-3 Nano 30B-A3B se hereda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
