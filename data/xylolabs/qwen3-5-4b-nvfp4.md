# Xylolabs/Qwen3.5-4B-NVFP4

## Resumen

Xylolabs/Qwen3.5-4B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de NVIDIA) de los pesos del modelo multimodal Qwen3.5-4B de Qwen (Alibaba). Lo publica Xylolabs, que aplica su propio pipeline de cuantizacion (repo tensix-bfp-gptq) y distribuye los pesos en formato safetensors compatibles con Hugging Face Transformers y vLLM, manteniendo la licencia Apache-2.0 del modelo base.

El modelo base Qwen3.5-4B es un modelo causal con codificador de vision de 4B parametros, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuerta, 32 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. La cuantizacion reduce el tamano de los pesos a 4,19 GB, lo que permite servir el modelo en GPU de 12 GB de VRAM con una ventana de 32K, y esta pensada para despliegues en hardware Blackwell como la NVIDIA DGX Spark.

Es relevante ahora porque permite ejecutar un modelo multimodal de 4B con contexto largo en hardware de consumo o estaciones compactas con vLLM, con una perdida de precision medida y documentada: KL media de 0,02987 frente a BF16 y un 92,10 % de acuerdo en top-1 sobre ventanas de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida Gated DeltaNet + Gated Attention con FFN, 32 capas |
| Parametros totales | 4B (segun model card del modelo base) |
| Parametros activos | no disponible (la model card no detalla si es MoE ni el numero de activos) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | NVFP4 (W4A16, solo pesos), 8-bit (tag), modelopt |
| Idiomas soportados | no disponibles (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4,2 GB en repo) |

## Arquitectura y entrenamiento

El modelo base emplea un diseno hibrido: 8 bloques compuestos por 3 iteraciones de (Gated DeltaNet → FFN) seguidas de 1 iteracion de (Gated Attention → FFN). El Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 2560, la dimension intermedia de la FFN es 9216 y el embedding de tokens es de 248.320 entradas (con padding), atado a la salida LM. Tambien incorpora MTP (multi-token prediction) entrenado con multiples pasos.

Segun la model card del modelo base, el entrenamiento usa fusion temprana de tokens multimodales (vision-lenguaje unificada), un proceso de RL escalado a entornos con millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a solo texto. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset ni si hubo RLHF/DPO especifico.

La cuantizacion de Xylolabs es de tipo weight-only NVFP4 (W4A16), con escalas compartidas en las capas que vLLM fusiona, aplicada con modelopt. La model card indica que los pesos se actualizaron el 2026-12-23 para unificar escalas en capas fusionadas por vLLM.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas segun las capacidades del modelo base Qwen3.5-4B.
- Comprension de imagenes y texto (pipeline image-text-to-text, con codificador de vision).
- Soporte de tool calling / function calling y uso en modo conversacional.
- Uso en agentes y razonamiento multi-paso (el modelo base se entreno con RL a escala de agentes).
- Capacidades multilingues amplias (el modelo base declara 201 idiomas y dialectos).
- Contexto muy largo (262K nativo, hasta 1M extendido), util para documentos extensos y conversaciones largas.
- Compatibilidad con vLLM (`--quantization modelopt_fp4`), Transformers, SGLang y KTransformers segun la model card.
- No se documentan capacidades de audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 32K tokens de contexto servidos en 12 GB de VRAM, aprovechando el contexto nativo de 262K para hilos largos y documentacion adjunta.
- Analisis de documentos e imagenes: al combinar codificador de vision y contexto largo, permite extraer informacion de PDFs escaneados, capturas o facturas en un solo pipeline de image-text-to-text.
- Asistente de codigo en estaciones locales: el modelo base rinde en generacion de codigo y el formato NVFP4 permite servirlo en DGX Spark o GPUs de 12 GB con vLLM para autocompletado y revision de parches.
- Agentes autonomos en entornos acotados: la combinacion de tool calling y ventanas de contexto largas permite orquestar tareas de varios pasos con herramientras externas en un hardware de gama media.
- Investigacion sobre cuantizacion NVFP4: el repo incluye metricas de KL y perplexidad frente a BF16, lo que lo hace util como referencia para estudios de compresion en modelos multimodales pequenos.
- Despliegue en el borde (edge) con DGX Spark: la model card documenta explicitamente un run en DGX Spark con vLLM 0.35.0rc1, pensado para entornos de desarrollo compactos con inferencia multimodal.
- Traduccion y procesamiento multilingue: el modelo base cubre 201 idiomas, adecuado para tareas de traduccion y normalizacion de texto en contextos con mezcla de idiomas.

## Benchmarks y rendimiento

Datos de la model card de Xylolabs (KL y top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,19 GB | 0,02678 | 0,02914 | 0,03368 | 0,02987 | 92,10 % |

Perplexidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplexidad WikiText-2 | Perplexidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 14,6 | 18,8 |
| BF16 | - | 14,0 | 18,3 |

La model card indica ademas que, con activaciones FP4, la perplexidad en DGX Spark fue 15,3 y 19,8. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card del modelo base referencia una figura de resultados que no puede leerse en los datos proporcionados.

## Requisitos de hardware

- Pesos: 4,2 GB en disco (4,19 GB segun la tabla de precision); el repo completo ocupa 4,2 GB.
- Cache para contexto de 32K: 1,1 GB adicionales; con los buffers de vLLM, la model card recomienda planificar una GPU de 12 GB.
- GPU recomendadas: NVIDIA DGX Spark (validada en la model card con vLLM 0.35.0rc1), GPUs Blackwell para NVFP4 nativo; otras GPUs pueden requerir conversion o emulacion segun soporte de modelopt_fp4 en vLLM.
- En consumer GPU: cabe en GPUs de 12 GB (p. ej. RTX 3060 12GB, RTX 4070, RTX 4080) siempre que el backend soporte NVFP4; en GPUs sin soporte nativo de NVFP4 el rendimiento puede degradarse.
- Despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`; la model card tambien menciona compatibilidad con Transformers, SGLang y KTransformers. No se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3.5-4B-NVFP4 | 4B | 262.144 (hasta 1M) | NVFP4 W4A16 | Apache-2.0 | HF, vLLM |
| Qwen/Qwen3.5-4B (BF16 base) | 4B | 262.144 (hasta 1M) | BF16 | Apache-2.0 | HF, Transformers, vLLM |
| Alternativas cuantizadas de Qwen3.5-4B (otros formatos GGUF/AWQ) | 4B | igual | GGUF, AWQ | Apache-2.0 | no verificado en la informacion |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (tamano o tarea); la comparacion disponible se limita al modelo base BF16 y sus metricas de precision en la seccion anterior.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision: KL media de 0,02987 frente a BF16 y 92,10 % de acuerdo top-1; puede afectar tareas sensibles a logits finos.
- Requiere backend con soporte de `modelopt_fp4` en vLLM; en GPUs sin NVFP4 nativo el rendimiento o la precision pueden degradarse.
- La model card advierte que `model.safetensors` se reemplazo el 2026-12-23 (escalas unificadas en capas fusionadas); descargas anteriores al 2026-12-23 deben rehacerse.
- El modelo base puede alucinar y hereda los sesgos de sus datos de entrenamiento; no se documentan evaluaciones de seguridad en la informacion disponible.
- El contexto nativo es de 262.144 tokens, pero el quickstart de Xylolabs limita `--max-model-len` a 32768 por la cache de 1,1 GB y la memoria disponible en 12 GB; para contextos mayores hay que planificar mas VRAM.
- La model card de Qwen3.5-4B indica que el `model.safetensors` no incluye datos de benchmarks clave legibles; no hay benchmarks academicos publicados en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene revisar los notices del modelo base y del pipeline modelopt antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.5-4b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4/blob/main/accuracy-by-size.csv
