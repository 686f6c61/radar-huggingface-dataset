# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

MedGemma-2-26B-A4B-it-NVFP4 es una version cuantizada en formato NVFP4 del modelo multimodal medico `google/medgemma-2-26B-A4B-it` de Google, publicada por Xylolabs (identificador `Xylolabs/medgemma-2-26B-A4B-it-NVFP4`). El modelo base es un transformer multimodal de tipo mixture-of-experts (MoE, segun la nomenclatura A4B del identificador) orientado a tareas de imagen-texto-a-texto en el ambito sanitario. La cuantizacion permite ejecutar el modelo en vLLM con pesos de 4 bits en los expertos y BF16 en el resto de componentes, reduciendo el espacio en disco a 18,79 GB.

La ficha corresponde a una cuantizacion comunitaria, no a un modelo nuevo: el autor de la variante es Xylolabs, mientras que el modelo original pertenece a Google. Es relevante porque permite desplegar un modelo medico de 26B parametros (con activacion parcial tipo MoE) en una unica GPU de 32 GB, como una NVIDIA DGX Spark, manteniendo una fidelidad del 96,2 % en coincidencia top-1 respecto al modelo original en BF16 y una divergencia KL media de 0,0114.

La licencia aplicada es la de Google Health AI Developer Foundations Terms of Use, con restricciones de uso en la seccion 3.2 y una politica de usos prohibidos asociada. El modelo fue creado el 13 de diciembre de 2026 y actualizado el 30 de diciembre de 2026; el autor advierte que los pesos se reemplazaron en esa ultima fecha por una version mas precisa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mixture-of-experts, tag `gemma4` |
| Parametros totales | No disponible de forma verificada; el recuento del identificador (26B, A4B) no esta verificado y no debe usarse para inferir tamano de pesos o VRAM |
| Parametros activos | No disponible de forma verificada (nomenclatura A4B sugiere activacion parcial, dato no confirmado) |
| Longitud de contexto | 32.768 tokens (max-model-len en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (W4A16): expertos en 4 bits, resto de pesos y activaciones en BF16; tambien existen variantes GGUF y MLX (8, 6, 4 y 3 bits) publicadas por el mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Health AI Developer Foundations (Google), con restricciones de uso en la seccion 3.2 y politica de usos prohibidos |
| Formato de pesos | safetensors (cuantizacion ModelOpt NVFP4), disenado para vLLM |
| Tamano de pesos | 18,79 GB (18,8 GB en el repositorio) |
| Biblioteca | modelopt |
| Modelo base | google/medgemma-2-26B-A4B-it |
| Requisito minimo de GPU | 32 GB (18,8 GB de pesos + 2,6 GB de cache KV para 32K de contexto + buffers de vLLM) |

## Arquitectura y entrenamiento

El modelo base `google/medgemma-2-26B-A4B-it` es un transformer multimodal para entrada de imagen y texto y salida de texto, con arquitectura MoE (los expertos se cuantizan por separado en 4 bits). La cuantizacion se realiza con NVIDIA ModelOpt en el formato NVFP4, con una configuracion W4A16: los expertos quedan en 4 bits y el resto de pesos (atencion, embeddings, capas moduladoras) junto con todas las activaciones permanecen en BF16. Esta variante se preparo sobre la revision `7b3cfd24a901` del modelo base.

No se han detallado en la informacion disponible los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO). La cuantizacion reportada muestra una divergencia KL media de 0,0114 respecto al BF16 en tres conjuntos (respuestas propias del modelo, WikiText-2 y texto reservado, todos en formato de chat), con una coincidencia top-1 del 96,2 %. El 30 de diciembre de 2026 los pesos se reemplazaron por una version mas precisa en la que las activaciones permanecen en BF16.

## Capacidades

- Generacion de texto y razonamiento general (pipeline tag `image-text-to-text`, etiqueta `conversational`).
- Entrada de imagen y texto con salida de texto.
- Soporte de tool calling y function calling mediante los parsers `gemma4` de vLLM (`--tool-call-parser gemma4 --enable-auto-tool-choice`).
- Soporte de razonamiento con parser especifico (`--reasoning-parser gemma4`).
- Aplicaciones sanitarias heredadas del modelo base MedGemma; el caso de uso concreto reportado por la comunidad es el cumplimiento estricto de formatos clinicos como SOAP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se reportan capacidades de audio en la informacion disponible.

## Casos de uso

- Despliegue de un asistente clinico de imagen y texto en una unica GPU de 32 GB: el modelo ocupa 18,8 GB en NVFP4 y permite contexto de 32K sin superar la VRAM de una DGX Spark.
- Generacion de informes estructurados en formato SOAP: la comunidad reporta que MedGemma 2 respeta este formato de forma estricta, lo que lo hace adecuado para documentacion clinica automatica.
- Analisis de imagenes medicas con texto asociado: el pipeline `image-text-to-text` permite pasar una imagen (por ejemplo, una radiografia) y un prompt textual para obtener una descripcion y una interpretacion.
- Integracion en agentes y pipelines con herramientas: los parsers `gemma4` de tool calling y reasoning permiten conectar el modelo a agentes que llamen a funciones (busqueda en historiales, calculos, APIs internas).
- Despliegue en hardware Tenstorrent: el mismo autor publica una variante para Tenstorrent Tensix (Blackhole/Wormhole) que permite ejecutar el modelo fuera de NVIDIA si el entorno lo requiere.
- Inferencia local para investigacion y evaluacion: con vLLM 0.34.0 y un prompt de 2.048 tokens, el modelo genera 30,2 tokens/s para una peticion y 178,5 tokens/s para ocho peticiones concurrentes en una DGX Spark.
- Uso en entornos con requisitos de formato GGUF: la variante GGUF del mismo autor permite ejecutar el modelo en llama.cpp u Ollama como alternativa a vLLM.

## Benchmarks y rendimiento

La unica metrica publicada por el autor de la cuantizacion es de fidelidad respecto al BF16 (no de rendimiento en tareas).

| Metrica | Valor |
|---|---|
| Tamano | 18,79 GB |
| KL respuestas propias | 0,0105 |
| KL WikiText-2 | 0,0132 |
| KL texto reservado | 0,0105 |
| KL media | 0,0114 |
| Top-1 agreement | 96,2 % |

Metrica de velocidad en NVIDIA DGX Spark (vLLM 0.34.0, `--gpu-memory-utilization 0.25 --kv-cache-memory-bytes 4294967296`):

| Escenario | Rendimiento |
|---|---|
| Lectura de prompt (2.048 tokens) | 5.914 tokens/s |
| Generacion, 1 peticion | 30,2 tokens/s |
| Generacion, 8 peticiones concurrentes | 178,5 tokens/s |

No se han publicado resultados de benchmarks en la informacion disponible relativos a MMLU, HumanEval, GSM8K ni metricas especificas de tareas medicas.

## Requisitos de hardware

- VRAM estimada: 18,8 GB de pesos + 2,6 GB de cache KV para un contexto de 32K; con los buffers de vLLM, el autor recomienda prever una GPU de 32 GB.
- GPU recomendadas: NVIDIA DGX Spark (32 GB) es el entorno medido por el autor; tambien deberia funcionar en cualquier GPU NVIDIA de 32 GB o mas con soporte de NVFP4 (Blackwell y posteriores) usada por vLLM. No se ha verificado el rendimiento en A100, H100 ni RTX 4090 en la informacion proporcionada.
- Consumer GPU: cabe en una GPU de 32 GB como mucho; en GPUs de 24 GB deberia recortarse el contexto o usar la variante GGUF de menor cuantizacion.
- Despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`, parsers `gemma4` de reasoning y tool calling. Existen variantes GGUF y MLX (8, 6, 4 y 3 bits) para llama.cpp y entornos Apple, y una variante para Tenstorrent Tensix.
- Latencia y throughput: 5.914 tokens/s de prefill y 30,2 tokens/s de generacion en una peticion, 178,5 tokens/s con ocho peticiones concurrentes sobre DGX Spark.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs NVFP4 (W4A16) | 18,79 GB | 32K | ModelOpt NVFP4, safetensors | Health AI Developer Foundations | Variante objeto de esta ficha |
| Xylolabs GGUF | No disponible | No disponible | GGUF | Health AI Developer Foundations | Misma base; pensada para llama.cpp/Ollama |
| Xylolabs MLX (8, 6, 4 y 3 bits) | No disponible | No disponible | MLX | Health AI Developer Foundations | Pensada para Apple Silicon |
| Xylolabs Tenstorrent Tensix | No disponible | No disponible | Tensix | Health AI Developer Foundations | Pensada para Blackhole/Wormhole |
| google/medgemma-2-26B-A4B-it (BF16) | No disponible | No disponible | safetensors | Health AI Developer Foundations | Modelo base completo en BF16 |
| MedGemma 1.5 | No disponible | No disponible | No disponible | No disponible | Referencia de la generacion anterior citada en la comunidad |

No se dispone de datos de otros modelos de 26B o medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso medico: es una cuantizacion comunitaria de un modelo medico; no se han publicado evaluaciones clinicas ni benchmarks de tareas medicas para esta variante. No debe usarse como sustituto de criterio medico profesional.
- Licencia restrictiva: aplica la seccion 3.2 de las Health AI Developer Foundations Terms of Use y una politica de usos prohibidos; estas restricciones vinculan tambien a quien redistribuya los pesos. Es necesario revisar los terminos antes de cualquier uso comercial o sanitario.
- Alucinacion: el modelo base puede generar afirmaciones incorrectas; la cuantizacion introduce una divergencia adicional respecto al BF16 (KL media 0,0114, top-1 del 96,2 %), por lo que el 3,8 % restante de tokenizaciones de primer nivel difieren.
- Idiomas: no se han publicado los idiomas soportados; no debe asumirse cobertura multilingue sin evaluarla.
- Versionado: los pesos cambiaron el 30 de diciembre de 2026 (las activaciones pasaron a BF16); las copias descargadas antes de esa fecha no coinciden con la version actual.
- Requisito de hardware: la cuantizacion NVFP4 depende de vLLM con soporte ModelOpt FP4 y de GPUs NVIDIA compatibles; en hardware anterior a Blackwell el rendimiento puede degradarse o no estar soportado.
- Marcas y afiliacion: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las referencias a Tensix, Blackhole y Wormhole son marcas de terceros.
- No se ha verificado el recuento de parametros ni el tamano real de activacion, por lo que las estimaciones de VRAM a partir del nombre (26B/A4B) no deben tomarse como datos firmes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos (archivo del repositorio): PROHIBITED_USE_POLICY.md
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Variantes MLX: https://huggingface.co/models?search=Xylolabs/medgemma-2-26B-A4B-it-MLX
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Metodologia de benchmarks (archivo del repositorio): BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Hilo de referencia sobre modelos locales (diciembre de 2026): https://www.reddit.com/r/LocalLLaMA/comments/1ywjlws/best_local_llms_december_2026/
