# Xylolabs/Qwen3.6-27B-NVFP4

## Resumen

Qwen3.6-27B-NVFP4 es una cuantizacion de peso NVFP4 (formato FP4 de NVIDIA) del modelo multimodal Qwen3.6-27B, publicada por Xylolabs en formato `compressed-tensors` para su uso en vLLM y en hardware CUDA. El modelo base es un modelo de imagen-texto-a-texto (pipeline `image-text-to-text`) con unos 18.519 millones de parametros de pesos completos segun los metadatos del Hub, cifra inferior a los 27B nominales del modelo original.

El paquete de pesos ocupa 21,86 GB en disco y esta pensado para despliegue en una unica GPU NVIDIA H200 con vLLM 0.35.0, con una longitud de contexto configurada de 32.768 tokens en el ejemplo de arranque. Su relevancia practica es la comparativa publicada frente a la cuantizacion NVFP4 de NVIDIA del mismo modelo base: el autor reporta una divergencia KL media de 0,0232 frente a 0,0273 de NVIDIA, con un 94,4 % de acuerdo top-1 respecto a BF16.

Es un proyecto comunitario independiente distribuido bajo licencia Apache 2.0, no afiliado a Tenstorrent ni a Qwen. El autor publica tambien formatos alternativos (GGUF, MLX de 8/6/4/3 bits y una variante para Tenstorrent Tensix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto) del family Qwen3.5/Qwen3.6; detalles de capas y atencion no disponibles |
| Parametros totales | 18.519.880.432 (metadatos de pesos completos del Hub); denominacion comercial 27B |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue de vLLM; contexto maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (FP4) en pesos con activaciones W4A16; escalas FP8; paquete `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; variantes alternativas GGUF, MLX 8/6/4/3 bits y Tenstorrent Tensix |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base ni la composicion del dataset de entrenamiento: no se indica numero de tokens, mezcla de datos, ni si hubo RLHF o DPO. El tag `qwen3_5` del repo sugiere que el checkpoint deriva de la generacion Qwen3.5 de Qwen, con soporte multimodal de imagen y texto segun el pipeline declarado. No se dispone de informacion sobre mecanismos de atencion, atencion lineal, decodificacion especulativa u otras innovaciones del modelo base.

Lo especifico de esta publicacion es el metodo de cuantizacion: pesos en FP4 con escalas en FP8 (NVFP4) y activaciones en 16 bits (W4A16), empaquetados con `compressed-tensors` para vLLM. El autor reporta 21,86 GB de pesos y una divergencia KL media de 0,0232 respecto a BF16 sobre WikiText-2, chat y texto retenido, con un acuerdo top-1 del 94,4 %. Ademas, indica que las capas que vLLM fusiona comparten una unica escala.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto-a-texto, segun el pipeline declarado.
- Procesamiento de imagenes junto con texto en una misma conversacion (entrada multimodal).
- Razonamiento y generacion de codigo: capacidad heredada del modelo base Qwen3.6-27B, sin benchmarks publicados en esta ficha.
- Tool calling y function calling: no se confirma de forma explicita en la informacion disponible.
- Uso en agentes y razonamiento multi-paso: el autor documenta un flujo de arranque orientado a agentes de codigo, pero no detalla capacidades especificas de agentes.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento: no disponible. Si la model card del modelo base menciona etiquetas think, esta ficha no recoge datos al respecto.

## Casos de uso

- Despliegue de un modelo de ~18,5B de parametros en una unica GPU de centro de datos con vLLM: arrancando con `vllm serve Xylolabs/Qwen3.6-27B-NVFP4 --dtype bfloat16 --max-model-len 32768`, el modelo cabe en H200 con 21,86 GB de pesos y ofrece una ventana de 32.768 tokens.
- Asistente multimodal sobre documentos escaneados: al aceptar imagenes y texto, puede integrarse en pipelines que reciben capturas o paginas renderizadas y devuelven texto estructurado, aprovechando la cuantizacion FP4 para reducir el coste por peticion.
- Chatbot conversacional largo en produccion: la ventana de 32.768 tokens permite mantener historiales extensos sin truncar, y el formato `compressed-tensors` funciona directamente en vLLM, lo que simplifica el servicio HTTP.
- Evaluacion de calidad de cuantizacion en investigacion: los datos de KL y acuerdo top-1 publicados permiten comparar el efecto de NVFP4 frente a BF16 y frente a la version NVFP4 de NVIDIA en la misma tarea.
- Servicio de generacion de codigo autohospedado: un modelo de 27B cuantizado a 4 bits con calidad cercana a BF16 es adecuado para autocompletado y generacion de codigo en entornos con GPU H200 o similar, evitando depender de APIs externas.
- Prototipado con agentes de codigo: el autor documenta un prompt de arranque para agentes de programacion que configuran automaticamente el despliegue en vLLM, util para equipos que quieren levantar el servicio sin ajustar configuracion manual.
- Uso en entornos con memoria limitada de acelerador: al habilitar FP4 en hardware NVIDIA Blackwell/Hopper, la huella de pesos se reduce a 21,86 GB, lo que deja margen para KV cache en tarjetas de 48-80 GB.

## Benchmarks y rendimiento

El unico benchmark publicado en la informacion disponible es la comparativa de fidelidad de cuantizacion frente a BF16, medida como divergencia KL y acuerdo top-1:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,86 GB | 0,0204 | 0,0240 | 0,0254 | 0,0232 | 94,4 % |
| NVIDIA NVFP4 (W4A16) | 21,92 GB | 0,0282 | 0,0230 | 0,0307 | 0,0273 | 93,0 % |
| NVIDIA NVFP4 (W4A4) | 21,92 GB | 0,0550 | 0,0421 | 0,0604 | 0,0525 | 90,1 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la ficha del autor indica que una unica NVIDIA H200 es suficiente para servir el modelo con vLLM 0.35.0. El paquete de pesos ocupa 21,86 GB; hay que anadir la KV cache y el overhead de vLLM, por lo que se recomienda consultar el margen en tarjetas de 48-80 GB.
- GPU recomendadas: NVIDIA H200 (unica unidad indicada por el autor). El formato NVFP4 es nativo de GPU NVIDIA Blackwell/Hopper con soporte FP4; no se confirma compatibilidad con tarjetas anteriores.
- GPU de consumo: no disponible. Ni la model card ni los metadatos indican soporte en RTX 4090 ni en tarjetas Ampere.
- Opciones de despliegue: vLLM 0.35.0 (ruta soportada oficialmente por el autor, formato `compressed-tensors`). El autor remite a su repositorio `XylolabsInc/tensix-bfp-gptq` para el metodo de cuantizacion.
- Formatos alternativos para otros backends: GGUF (llama.cpp/Ollama), MLX 8/6/4/3 bits para Apple Silicon y Tenstorrent Tensix.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad de cuantizacion | Licencia |
|---|---|---|---|---|
| Xylolabs Qwen3.6-27B-NVFP4 | 18,5B en metadatos de pesos | 32.768 en ejemplo vLLM | Media KL 0,0232; top-1 94,4 % | Apache 2.0 |
| NVIDIA Qwen3.6-27B-NVFP4 (W4A16) | ~18,5B (mismo base) | no disponible | Media KL 0,0273; top-1 93,0 % | no disponible en esta ficha |
| NVIDIA Qwen3.6-27B-NVFP4 (W4A4) | ~18,5B (mismo base) | no disponible | Media KL 0,0525; top-1 90,1 % | no disponible en esta ficha |
| Qwen3.6-27B en BF16 (base) | 27B nominales | no disponible | Referencia de calidad | Apache 2.0 |

## Limitaciones y advertencias

- Alucinacion: no hay evaluacion publicada de tasas de alucinacion; al ser una cuantizacion a 4 bits, la fidelidad frente a BF16 es del 94,4 % en acuerdo top-1, por lo que existe divergencia residual respecto al modelo completo.
- Idiomas: no se lista informacion sobre idiomas soportados.
- Hardware: el formato NVFP4 requiere GPU NVIDIA con soporte FP4 y vLLM 0.35.0; no hay evidencias de funcionamiento en GPU de consumo o en hardware AMD.
- Sesgos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y con las condiciones de la licencia; hay que revisar tambien el archivo NOTICE. El proyecto es comunitario y no cuenta con respaldo de Tenstorrent ni de Qwen.
- Produccion: el autor avisa de que el 2026-12-23 se reemplazaron los shards 1 a 4 de 5; si la copia es anterior, hay que volver a descargar.
- La etiqueta del repo es `compressed-tensors`; el soporte puede variar segun la version del runtime de vLLM.
- Los parametros de peso completos (18,5B) no coinciden con la denominacion 27B del modelo base; hay que tenerlo en cuenta al dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Cuantizacion NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.6-27B-NVFP4
- Formato GGUF: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Formato MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Formato MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Formato MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Formato MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Repositorio de metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4/blob/main/BENCHMARKS.md
