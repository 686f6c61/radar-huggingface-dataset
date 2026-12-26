# Xylolabs/Qwen3-VL-4B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16, `compressed-tensors`, empaquetado `nvfp4-pack-quantized`) del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs. El modelo base es un vision-language de 4.000 millones de parametros aproximadamente que procesa imagen y texto y genera texto conversacional, con arquitectura Qwen3-VL y una torre visual (`model.visual.*`) que en esta cuantizacion se mantiene en BF16.

La relevancia de esta release es practica: reduce el peso de los pesos a 3,653 GB en un unico shard, lo que permite servir el modelo en GPUs con memoria compartida o modesta (el autor lo valida en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, y en vLLM 0.35.0rc1.dev499 con longitud de contexto de 32.768 tokens). La cuantizacion se aplica con OBS/GPTQ sobre las 36 capas del decoder, dejando embeddings, normas y `lm_head` en BF16 para preservar la fidelidad numerica.

El autor publica metricas de divergencia KL y concordancia top-1 frente a BF16, asi como variantes hermanas en GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix, lo que convierte a esta ficha en una opcion concreta para despliegues de bajo footprint sin salir del ecosistema vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language transformer; cuantizacion W4A16 sobre 36 capas del decoder) |
| Parametros totales | 4B (segun el identificador del modelo base; dato no verificado por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en el script de `vllm serve`; contexto nativo del modelo base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`, OBS/GPTQ); torre visual, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-VL-4B-Instruct) |
| Formato de pesos | safetensors (1 shard, 3,653 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-Instruct en su variante de 4B, una arquitectura multimodal que combina un codificador visual con un backbone de lenguaje tipo transformer y atiende a entradas de imagen y texto para producir respuestas conversacionales. De la informacion disponible se desprende que el decodificador tiene 36 capas y que la torre visual se identifica como `model.visual.*`.

Lo especifico de esta publicacion es el proceso de cuantizacion, no el entrenamiento. Xylolabs aplica cuantizacion OBS/GPTQ (optimizacion basada en observacion con escalares de peso) a todas las 36 capas del decodificador, con un esquema NVFP4 W4A16 empaquetado mediante `compressed-tensors`. Los pesos de vision, los embeddings, las normas y la cabeza de salida (`lm_head`) permanecen en BF16, lo que evita degradar la entrada visual y la proyeccion final de logits. La revision de pesos actual (2026-12-23) unifica los escalares de las capas que vLLM fusiona. No se detallan datos de entrenamiento (tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (`image-text-to-text`).
- Comprension de imagenes combinada con razonamiento textual; el pipeline declarado es vision-language.
- Soporte de conversacion multi-turno con plantilla de chat propia del modelo base.
- Contexto de trabajo de hasta 32.768 tokens segun la configuracion de `vllm serve` proporcionada por el autor.
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada para esta cuantizacion.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo admite entradas de imagen y texto en el mismo turno, por lo que puede atender consultas en las que el usuario envia capturas, facturas o fotos de producto, con contexto amplio de hasta 32.768 tokens.
- Extraccion de informacion de documentos escaneados: al procesar imagen y texto, sirve para transcribir o resumir recibos, formularios y etiquetas en un pipeline con `vllm serve` y peticiones `image-text-to-text`.
- Asistente de accesibilidad: descripcion de imagenes y respuestas conversacionales sobre contenido visual, desplegado en entornos con GPUs de memoria compartida como DGX Spark.
- Moderacion o etiquetado multimodal: clasificacion y anotacion de imagenes acompanadas de instrucciones de texto dentro de un flujo de procesamiento por lotes en vLLM.
- Despliegue en el borde o en estaciones de trabajo: con 3,653 GB de pesos en un unico shard, es adecuado para entornos donde no cabe un modelo multimodal en BF16 (por ejemplo, una GPU con memoria compartida CPU/GPU o una unica GPU de gama media).
- Evaluacion rapida de calidad de cuantizacion: el autor publica divergencia KL, concordancia top-1 y perplejidad frente a BF16, por lo que el modelo sirve como referencia reproducible para medir el coste de cuantizar un VLM a NVFP4.
- Integracion en pipelines de investigacion: la variante NVFP4 permite comparar el impacto de W4A16 frente a las variantes GGUF y MLX publicadas por el mismo autor con el mismo modelo base.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 publicados por el autor (80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, aplicando los escalares que utiliza vLLM):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,65 GB | 0,02969 | 0,03583 | 0,03251 | 0,03268 | 93,03 % | 6/7 (BF16: 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | weights only | 16,6 | 13,2 |
| BF16, NVIDIA DGX Spark | - | 16,0 | 12,9 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 3,653 GB en un unico shard; con la torre visual, las normas, `lm_head` y embeddings en BF16, el modelo requiere un margen adicional sobre esos 3,65 GB. El autor recomienda `--gpu-memory-utilization 0.8` en DGX Spark, dejando parte de la memoria compartida con la CPU.
- GPU recomendadas: NVIDIA DGX Spark (entorno validado por el autor con vLLM 0.35.0rc1.dev499). No se enumeran otras GPU compatibles con NVFP4 en la informacion proporcionada.
- GPU de consumo: no disponible. La informacion no confirma compatibilidad con RTX 4090 u otras tarjetas consumer para el formato NVFP4.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` y `--max-model-len 32768`. Para alternativas en otros formatos, el autor publica variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

Comando de referencia del autor:

```bash
vllm serve Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 --quantization compressed-tensors --max-model-len 32768 --gpu-memory-utilization 0.8
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 | 4B | 32.768 tokens (configuracion vLLM) | NVFP4 W4A16, safetensors, 3,653 GB | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | 4B | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX (8/6/4/3 bits) | 4B | no disponible | MLX cuantizado | Apache-2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix | 4B | no disponible | formato Tensix | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base listadas por el autor; no se dispone de datos de otros modelos de la categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: como cualquier modelo generativo, puede producir respuestas incorrectas; la cuantizacion introduce una divergencia media de KL de 0,03268 y un 93,03 % de concordancia top-1 frente a BF16, lo que implica diferencias frente al modelo de referencia.
- La cuantizacion W4A16 solo aplica al decodificador; la calidad visual depende de la torre visual en BF16 y del codificador, por lo que el perfil de error en tareas de imagen puede diferir del de generacion de texto.
- Idiomas soportados no documentados en esta ficha; la model card no especifica cobertura linguistica.
- Compatibilidad de hardware limitada al formato NVFP4: no se confirma funcionamiento en GPU consumer ni en aceleradores distintos de los validados por el autor.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Aviso del autor: proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Longitud de contexto: los 32.768 tokens corresponden a la configuracion del script de despliegue, no a un limite verificado del modelo base en esta ficha.
- El recuento de parametros no esta verificado segun la metadata de Hugging Face; no deben inferirse tamanos de VRAM a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- CSV de exactitud por tamano: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
