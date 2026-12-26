# Xylolabs/Qwen3-VL-8B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 es una version cuantizada a NVFP4 (W4A16, formato `compressed-tensors` / `nvfp4-pack-quantized`) del modelo vision-language Qwen3-VL-8B-Instruct, desarrollado por Qwen (Alibaba) y quantizado por Xylolabs. El objetivo es reducir el peso de los pesos a 7,55 GB (2 shards) manteniendo una divergencia KL media de 0,02209 y un 93,86 % de acuerdo top-1 respecto al original en BF16, lo que permite servir un modelo de 8B con vision en GPUs con memoria limitada, como una NVIDIA DGX Spark.

La cuantizacion se aplica con OBS/GPTQ a las 36 capas del decoder; los pesos de vision (`model.visual.*`), embeddings, normas y `lm_head` permanecen en BF16 para preservar la calidad multimodal. El modelo hereda la licencia Apache 2.0 del original y se distribuye en safetensors, listo para vLLM con el backend `compressed-tensors`.

Es relevante ahora porque combina un VLM de 8B con cuantizacion de 4 bits en formato FP4 nativo, una tendencia creciente para desplegar modelos multimodales en hardware de borde y estaciones de trabajo sin perder calidad apreciable frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL), 36 capas de decoder; cuantizacion NVFP4 W4A16 |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32 768 tokens en el ejemplo de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, W4A16); pesos de vision, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 7,55 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-VL-8B-Instruct original, un transformer vision-language con 36 capas de decoder. La cuantizacion se realizo mediante OBS/GPTQ sobre todas las capas del decoder, aplicando el esquema NVFP4 pack-quantized en formato `compressed-tensors` con activaciones en 16 bits (W4A16). Los componentes sensibles a la precision —torre de vision (`model.visual.*`), embeddings, capas de normalizacion y `lm_head`— se mantienen en BF16.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La cuantizacion fue validada con 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, midiendo divergencia KL y acuerdo top-1 frente al modelo en BF16 usando las escalas que aplica vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Comprension de imagenes y texto combinados (vision-language): descripcion de imagenes, respuesta a preguntas visuales y dialogos con imagenes.
- Razonamiento multimodal y extraccion de informacion a partir de imagenes y texto.
- Soporte de cuantizacion NVFP4 para inferencia acelerada en GPU con memoria reducida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo agente: no disponibles en la informacion proporcionada (el modelo base Qwen3-VL suele soportarlos, pero no se confirma en esta ficha).

## Casos de uso

- Analisis de documentos escaneados: el modelo procesa imagenes de facturas, formularios o recibos junto con texto para extraer campos estructurados, aprovechando la ventana de contexto de hasta 32 768 tokens para documentos largos.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas o fotos, con la ventaja de que el modelo cuantizado ocupa solo 7,55 GB y puede servirse en una unica GPU.
- Moderacion de contenido visual: clasificacion y descripcion automatica de imagenes en pipelines de moderacion, con inferencia en vLLM y latencia reducida gracias a los pesos NVFP4.
- Asistentes de accesibilidad: generacion de descripciones textuales de imagenes para usuarios con discapacidad visual, desplegable en hardware de borde como una DGX Spark.
- Automatizacion de catalogos de productos: generacion de descripciones y etiquetas a partir de fotos de producto, integrable como servicio HTTP via vLLM.
- Analisis de imagenes medicas o industriales de bajo riesgo: inspeccion visual asistida con un VLM de 8B desplegado en una estacion de trabajo con GPU consumer o de gama profesional.
- Prototipado de agentes multimodales: uso en entornos de desarrollo donde el coste de memoria es critico; el modelo se sirve con `vllm serve ... --quantization compressed-tensors`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano de pesos | 7,55 GB (2 shards) |
| KL WikiText-2 (80 ventanas, 512 tokens) | 0,02122 |
| KL Chat (39 ventanas) | 0,02429 |
| KL Held-out (40 ventanas) | 0,02077 |
| KL media | 0,02209 |
| Acuerdo top-1 con BF16 | 93,86 % |
| Respuestas correctas | 7/7 (BF16: 6/7) |
| Perplejidad WikiText-2 (NVFP4, DGX Spark) | 12,5 |
| Perplejidad WikiText-2 (BF16, DGX Spark) | 12,3 |
| Perplejidad held-out (NVFP4, DGX Spark) | 10,5 |
| Perplejidad held-out (BF16, DGX Spark) | 10,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad respecto al modelo BF16, no rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7,55 GB de pesos en NVFP4; con KV cache y overhead de vLLM, se recomienda al menos 10-12 GB de VRAM para contexto moderado y hasta 16 GB para contexto largo (32 K tokens).
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor con `--gpu-memory-utilization 0.8`); GPUs NVIDIA con soporte de FP4/compressed-tensors (arquitecturas Blackwell y superiores para NVFP4 nativo; en otras arquitecturas el backend puede emular o requerir conversion).
- GPU consumer: cabe en GPUs consumer de gama alta con 16 GB o mas (por ejemplo RTX 4080/4090/5080/5090) siempre que el backend soporte NVFP4; en GPUs sin soporte nativo de FP4 podria ser necesario usar las variantes GGUF o MLX hermanas.
- Opciones de despliegue: vLLM (probado en 0.35.0rc1.dev499) con `--quantization compressed-tensors`; variantes GGUF para llama.cpp/Ollama y variantes MLX para Apple Silicon; version para Tenstorrent Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B (no verificado) | 32 768 tokens (ejemplo vLLM) | NVFP4 W4A16, safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8B | 32 768 tokens (segun uso en vLLM) | BF16, safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8B (no verificado) | No disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit/6bit/4bit/3bit | 8B (no verificado) | No disponible | MLX | Apache 2.0 | Hugging Face |

Las variantes hermanas de Xylolabs cubren GGUF, MLX y Tenstorrent Tensix, lo que permite elegir el formato segun el hardware. Frente al BF16 original, la version NVFP4 reduce el peso de 15 GB aproximados (no confirmado en la informacion) a 7,55 GB con una KL media de 0,02209.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia respecto a BF16 (KL media 0,02209; perplejidad 12,5 frente a 12,3 en WikiText-2), por lo que tareas sensibles a la precision pueden degradarse ligeramente.
- Los pesos de vision se mantienen en BF16, por lo que el ahorro de memoria se concentra en el decoder; el modelo sigue requiriendo mas VRAM que un LLM de texto del mismo tamano.
- El recuento de parametros no ha sido verificado por el autor de la ficha; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- El formato NVFP4 requiere soporte especifico del backend y de la GPU; en hardware sin FP4 nativo puede no ejecutarse o hacerlo con menor rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B, especialmente en tareas visuales con imagenes ambiguas o de baja resolucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar LICENSE y NOTICE incluidos; el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.
- El modelo se actualizo el 2026-12-23 reemplazando los pesos (capas fusionadas por vLLM comparten una unica escala); versiones anteriores pueden presentar diferencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks y datos de precision: BENCHMARKS.md y accuracy-by-size.csv (en el repo de Hugging Face del modelo)
