# Xylolabs/Ling-3.0-tiny-NVFP4

## Resumen

Ling-3.0-tiny-NVFP4 es una version cuantizada en formato NVFP4 del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs. Se trata de un checkpoint MoE de tipo bailing_hybrid con atencion KDA/MLA, cuantizado a FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16, pensado para servir en vLLM y SGLang. La cuantizacion afecta a las 8.832 proyecciones lineales de expertos MoE enrutados (`gate_proj`, `up_proj`, `down_proj` de 128 expertos en las capas 1 a 23), mientras que la capa densa 0, las proyecciones de atencion KDA/MLA, los expertos compartidos, los routers MoE, los embeddings y `lm_head` permanecen en BF16.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware limitado: con un peso de repositorio de 5,8 GB, ofrece perdidas de calidad medidas y acotadas frente al checkpoint BF16 original. Segun la model card, la variante W4A16 alcanza una KL media de 0,068815 y un 93,83 % de acuerdo top-1 en WikiText-2, mientras que la variante W4A4 sube a 0,132677 de KL media y 91,77 % de top-1. La licencia es MIT.

Es relevante ahora porque el soporte NVFP4 en `compressed-tensors` (formato `nvfp4-pack-quantized`) ya es consumible desde vLLM 0.35.0rc1.dev499 y SGLang, lo que permite inferencia de un MoE hibrido de contexto declarado de 32.768 tokens en una unica NVIDIA DGX Spark o en GPU con memoria dedicada, con una perdida de perplejidad pequena respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo `bailing_hybrid` con atencion KDA/MLA y capa densa inicial (capa 0) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16 y escalas globales por experto); formatos alternativos del autor: MLX 8-bit, MLX 4-bit y Tenstorrent Tensix |
| Idiomas soportados | no disponible (la calibracion se realizo sobre un corpus bilingue, sin lista explicita de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El checkpoint base, inclusionAI/Ling-3.0-tiny (revision upstream 9a98e35f), es un transformer MoE hibrido de la familia bailing: combina atencion KDA/MLA con una mezcla de expertos enrutados y expertos compartidos, mas una capa densa en la posicion 0. Xylolabs no reentrena el modelo, sino que aplica cuantizacion post-entrenamiento NVFP4 sobre las proyecciones lineales de los 128 expertos enrutados de las capas 1 a 23, es decir, 8.832 matrices en total, con calibracion OBS/GPTQ sobre un corpus bilingue y escalas globales unificadas de gate/up por experto.

La cuantizacion se expresa en el formato `nvfp4-pack-quantized` de `compressed-tensors`, con pesos FP4 E2M1, escalas de bloque FP8 E4M3 de grupo 16 y escalas globales por experto. Las partes sensibles a precision (atencion KDA/MLA, expertos compartidos, routers MoE, embeddings y `lm_head`) se dejan en BF16. No se documenta en la informacion disponible el regimen de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO), ni innovaciones adicionales de decodificacion especulativa o atencion lineal mas alla de la propia arquitectura hibrida.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`) con contexto de 32.768 tokens.
- Razonamiento multi-paso y uso como modelo base para flujos de agente: la model card incluye un prompt listo para que un agente de programacion lo arranque en vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo se indica que la calibracion uso un corpus bilingue.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Cuantizacion NVFP4 con perdida acotada frente a BF16: acuerdo top-1 del 93,83 % en WikiText-2 y 95,27 % en Chat en W4A16.
- Despliegue en dos regimenes de precision: W4A16 (solo pesos en FP4) y W4A4 (pesos y activaciones en FP4).

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con una ventana de 32.768 tokens, lo que permite adjuntar historial extenso y documentacion de producto sin truncar el contexto.
- Asistente de codigo integrado en editor: el checkpoint puede servirse en vLLM o SGLang y consumirse via API compatible con OpenAI; el prompt de la model card facilita que un agente de programacion lo levante directamente.
- Procesamiento por lotes de documentos largos: con 32.768 tokens de contexto y 5,8 GB de pesos, se puede instalar en una sola GPU o nodo y procesar resumenes, extraccion y clasificacion por lotes con `--max-num-seqs 64`.
- Despliegue en estaciones de trabajo con GPU de memoria compartida: el ejemplo oficial funciona en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, dejando memoria al CPU, lo que lo hace adecuado para prototipado local.
- Generacion aumentada por recuperacion (RAG) en entornos con presupuesto de VRAM: la cuantizacion NVFP4 reduce el peso a 5,81 GB y permite dejar memoria libre para el indice vectorial y el resto del pipeline.
- Evaluacion comparativa de cuantizaciones: los ficheros `accuracy-by-size.csv`, `BENCHMARKS.md` y `MANIFEST` permiten reproducir las metricas KL y top-1 frente a BF16 y frente a variantes RTN del mismo tamano, util para decidir entre W4A16 y W4A4 en produccion.
- Distribucion a traves de ecosistemas alternativos: el mismo modelo base se ofrece en MLX 8-bit, MLX 4-bit y Tenstorrent Tensix, lo que permite evaluar el mismo modelo en equipos Apple, GPU NVIDIA y acelerador Tensix.

## Benchmarks y rendimiento

Calidad frente al checkpoint BF16 (medida en posiciones 256..510 de WikiText-2, Chat y textos reservados):

| Build | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Reservado KL | Top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 5,81 GB | 0,106748 | 93,83 % | 0,036230 | 95,27 % | 0,063466 | 93,97 % | 0,068815 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 5,81 GB | 0,190012 | 91,77 % | 0,076437 | 93,17 % | 0,131580 | 91,54 % | 0,132677 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 5,81 GB | 0,145944 | 92,76 % | 0,057845 | 93,99 % | 0,100962 | 92,66 % | 0,101584 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 5,81 GB | 0,230691 | 90,94 % | 0,094270 | 92,24 % | 0,158297 | 91,09 % | 0,161086 | no disponible |

Perplejidad servida en vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad reservado |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 19,5 | 17,7 |
| BF16, NVIDIA H200 | no aplica | 19,2 | 17,6 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 20,0 | 18,2 |
| BF16, NVIDIA DGX Spark | no aplica | 19,2 | 17,6 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas estandar; las metricas anteriores son de fidelidad frente a BF16, no de capacidad absoluta.

## Requisitos de hardware

- Pesos cuantizados: el repositorio ocupa 5,8 GB; la build NVFP4 medida tiene 5,81 GB, por lo que el peso en memoria es del orden de 6 GB.
- VRAM total: no disponible como cifra oficial. El despliegue de referencia usa `--gpu-memory-utilization 0.8`, es decir, reserva el 80 % de la memoria de la GPU para pesos, cache KV y estados de ejecucion.
- GPU recomendadas por el autor: NVIDIA DGX Spark (con `--gpu-memory-utilization 0.8`, porque la memoria es compartida con la CPU) y NVIDIA H200. vLLM 0.35.0rc1.dev499 es la version validada.
- GPU de consumo: no disponible; no se documenta el comportamiento en RTX 4090 ni en tarjetas de 16/24 GB. Al requerir soporte NVFP4, solo seran aptas las GPU NVIDIA de ultima generacion con ese formato habilitado.
- Opciones de despliegue: vLLM (validado), SGLang (soportado segun la model card) y `transformers` con `trust_remote_code`. Para otros entornos, el autor ofrece builds MLX 8-bit, MLX 4-bit y Tenstorrent Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada. Solo se indica que el arranque de referencia usa `--max-num-seqs 64` y una longitud maxima de 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-NVFP4 (W4A16) | no disponible | 32.768 tokens | KL media 0,068815; top-1 93,83 % en WikiText-2; perplejidad 19,5 en H200 | MIT | Hugging Face, 5,81 GB |
| Xylolabs/Ling-3.0-tiny-NVFP4 (W4A4) | no disponible | 32.768 tokens | KL media 0,132677; top-1 91,77 % en WikiText-2; perplejidad 20,0 en DGX Spark | MIT | Hugging Face, 5,81 GB |
| RTN NVFP4 mismo tamano (W4A16 / W4A4) | no disponible | 32.768 tokens | KL media 0,101584 / 0,161086 | no disponible | variante de referencia de la model card |
| Xylolabs/Ling-3.0-tiny-MLX-8bit y MLX-4bit | no disponible | 32.768 tokens | no disponible | MIT (segun el modelo base) | Hugging Face |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | 32.768 tokens | no disponible | MIT (segun el modelo base) | Hugging Face |
| inclusionAI/Ling-3.0-tiny (BF16, upstream) | no disponible | 32.768 tokens | perplejidad 19,2 en Wikitext-2 y 17,6 en reservado | MIT | Hugging Face |

## Limitaciones y advertencias

- Alucinacion: es un modelo cuantizado de 5,8 GB; no hay datos publicados de evaluacion de alucinacion. La metrica 6/7 en respuestas indica que la cuantizacion degrada casos concretos frente a BF16, por lo que conviene validar la salida en produccion.
- Perdida de calidad cuantizacion: la variante W4A4 tiene una KL media casi el doble que W4A16 (0,132677 frente a 0,068815) y la perplejidad en DGX Spark sube de 19,2 a 20,0; si el presupuesto de memoria lo permite, W4A16 es la configuracion recomendada.
- Idiomas: la model card no publica lista de idiomas soportados; la calibracion fue bilingue, pero no se especifica si la cuantizacion degrada de forma desigual alguno de ellos.
- Contexto: el limite declarado en el ejemplo es de 32.768 tokens; no se documenta soporte para extensiones de contexto mayores.
- Dependencias de despliegue: requiere `trust_remote_code`, vLLM 0.35.0rc1.dev499 o SGLang, y hardware NVIDIA con soporte NVFP4. En DGX Spark la memoria GPU y CPU es compartida, por lo que `--gpu-memory-utilization 0.8` no es opcional.
- Licencia: MIT, sin restricciones declaradas para uso comercial. El autor indica que es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Parametros no verificados: el recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano ni la VRAM a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision upstream utilizada: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Detalles de benchmarks (en el repo): BENCHMARKS.md
- Resultados de precision por tamano: accuracy-by-size.csv
- Manifiesto de pesos: MANIFEST
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
