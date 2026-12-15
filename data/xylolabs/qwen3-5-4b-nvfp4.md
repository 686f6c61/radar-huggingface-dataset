# Xylolabs/Qwen3.5-4B-NVFP4

## Resumen

Qwen3.5-4B-NVFP4 es una version cuantizada del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs. Se trata de un checkpoint multimodal de tipo image-text-to-text cuantizado a NVFP4 (FP4 E2M1) mediante la tecnica OBS/GPTQ con ModelOpt, lo que reduce el peso total del repositorio a 4,19 GB en un unico fichero `model.safetensors`.

El modelo conserva intactos los tensores del codificador de vision (297 tensores `model.visual`), `embed_tokens`, `lm_head`, las normas FP32 de linear-attention y los 15 tensores `mtp`, y solo cuantiza las 248 proyecciones lineales del decodificador de texto en sus 32 capas. La cuantizacion usa grupos de 16 en formato FP4 E2M1, con escalas por grupo (`weight_scale`, `weight_scale_2`, `input_scale`).

Es relevante porque permite ejecutar un modelo multimodal de 4B en hardware con soporte NVFP4 (principalmente GPU Blackwell de NVIDIA) con una perdida de fidelidad medida baja frente al checkpoint BF16 (KL medio de 0,024 en W4A16 y 0,070 en W4A4), y porque el autor publica variantes adicionales en GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 32 capas + codificador de vision); incluye tensor `mtp` y normas de linear-attention |
| Parametros totales | No disponible (el recuento de parametros de la ficha de HF no esta verificado; el autor no declara el numero exacto) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16) en las 248 proyecciones lineales del decodificador de texto; W4A16 y W4A4 documentados; tensores de vision, embeddings, `lm_head`, normas y `mtp` en precision original |
| Idiomas soportados | No disponible (la model card menciona un corpus de calibracion bilingue, sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4); variantes adicionales en GGUF, MLX 8/6/4/3 bits y Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-4B (revision `851bf6e806ef`) y mantiene su arquitectura multimodal: un decodificador de texto de 32 capas con proyecciones lineales y un codificador de vision con 297 tensores (`model.visual`). El modelo original incluye normas de linear-attention en FP32 y 15 tensores `mtp` (multi-token prediction), que el cuantizador deja en precision exacta.

La cuantizacion se realizo con OBS/GPTQ sobre ModelOpt en formato NVFP4 E2M1, con grupos de 16 elementos. Se cuantizaron las 248 proyecciones lineales del decodificador de texto, mientras que el codificador de vision, `embed_tokens`, `lm_head`, las normas FP32 de linear-attention y los tensores `mtp` permanecen sin cambios bit a bit. El corpus de calibracion fue bilingue, aunque no se especifica su composicion ni el numero de tokens. No se detallan datos de entrenamiento del modelo base (tokens, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprension de imagenes y texto combinados, gracias al codificador de vision conservado en precision original.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-4B, aunque no se documentan benchmarks especificos en la ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no detalladas; la calibracion fue bilingue.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Compatible con endpoints (`endpoints_compatible` en los tags de HF).

## Casos de uso

- Asistente multimodal en produccion: el modelo acepta imagen y texto y puede desplegarse con `vllm serve Xylolabs/Qwen3.5-4B-NVFP4 --quantization modelopt_fp4`, lo que permite servir un 4B multimodal en GPUs Blackwell con menor huella de memoria que el checkpoint BF16.
- Analisis de documentos con imagenes: al conservar el codificador de vision sin cuantizar, es adecuado para tareas de extraccion de informacion de capturas, formularios o diagramas combinados con texto.
- Despliegue en entornos con VRAM limitada: el peso total de 4,19 GB permite cargar el modelo en GPUs de gama media con soporte NVFP4, reduciendo costes frente a una version BF16.
- Evaluacion comparativa de cuantizacion: el autor publica metricas KL y top-1 frente a BF16 y frente a RTN NVFP4, por lo que el modelo sirve como referencia para validar pipelines de cuantizacion W4A16/W4A4.
- Prototipado de aplicaciones conversacionales multimodales: la etiqueta `conversational` y el pipeline `image-text-to-text` lo hacen apto para chatbots que reciben imagenes del usuario.
- Integracion en pipelines con vLLM: el soporte de `--quantization modelopt_fp4` facilita su inclusion en infraestructura de inferencia existente basada en vLLM.
- Uso en hardware Tenstorrent o Apple Silicon: el autor ofrece variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix para plataformas sin soporte NVFP4 nativo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 en WikiText-2, Chat y textos held-out (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4.19 GB | 0.029575 | 92.21% | 0.017307 | 94.58% | 0.025445 | 92.81% | 0.024109 | 5/7 |
| Xylolabs NVFP4 (W4A4) | 4.19 GB | 0.077390 | 87.11% | 0.054234 | 90.36% | 0.079863 | 87.08% | 0.070496 | 5/7 |
| RTN NVFP4 (W4A16) | 4.19 GB | 0.059711 | 89.01% | 0.043225 | 91.56% | 0.057976 | 88.45% | 0.053638 | - |
| RTN NVFP4 (W4A4) | 4.19 GB | 0.105790 | 84.93% | 0.081744 | 88.44% | 0.113934 | 83.89% | 0.100489 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 4,19 GB; en W4A16 el peso en memoria ronda esa cifra mas el overhead de activaciones y KV cache, no cuantificado en la ficha.
- GPU recomendadas: GPUs NVIDIA con soporte NVFP4 nativo (familia Blackwell) para ejecutar el formato sin emulacion; el autor documenta el despliegue con `vllm serve ... --quantization modelopt_fp4`.
- Cabe en consumer GPU: no disponible de forma explicita; el tamano de 4,19 GB sugiere que puede caber en GPUs consumer con 8 GB o mas, pero la ficha no lo confirma.
- Opciones de despliegue: vLLM (soporte `modelopt_fp4`), transformers; para hardware sin NVFP4 existen variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix publicadas por el mismo autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-NVFP4 | No disponible (base 4B, 32 capas) | No disponible | safetensors NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-MLX-8bit / 6bit / 4bit / 3bit | No disponible | No disponible | MLX | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix | No disponible | No disponible | Tenstorrent-Tensix | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con modelos de otros autores; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad frente al BF16: KL medio de 0,024 en W4A16 y 0,070 en W4A4, con top-1 de 92,21% y 87,11% respectivamente en WikiText-2.
- El formato NVFP4 requiere hardware con soporte nativo (Blackwell); en GPUs sin soporte habra que recurrir a variantes GGUF o MLX.
- No se documentan idiomas soportados ni evaluaciones multilingues; el corpus de calibracion fue bilingue pero sin detalle.
- No se documentan capacidades de tool calling, agentes ni modo de pensamiento; no deben asumirse en produccion sin validacion.
- Riesgo de alucinacion: no cuantificado en la ficha; es una limitacion general de los modelos generativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio, ya que el modelo deriva de Qwen/Qwen3.5-4B.
- El recuento de parametros de la ficha de HF no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene muy baja adopcion en Hugging Face (53 descargas, 1 like en el momento de la consulta), por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision upstream: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
