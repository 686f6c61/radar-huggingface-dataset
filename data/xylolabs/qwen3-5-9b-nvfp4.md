# Xylolabs/Qwen3.5-9B-NVFP4

## Resumen

Xylolabs/Qwen3.5-9B-NVFP4 es una version cuantizada a NVFP4 (FP4 E2M1 con grupos de 16) del modelo multimodal Qwen3.5-9B de Alibaba Qwen. La cuantizacion se ha realizado con OBS/GPTQ y el formato ModelOpt, y afecta exclusivamente a las 248 proyecciones lineales del decodificador de texto en sus 32 capas; los 333 tensores del codificador de vision, `embed_tokens`, `lm_head`, las normas FP32 de atencion lineal y los 15 tensores MTP se mantienen sin perdida. El resultado es un checkpoint de 9,36 GB con una divergencia media de KL de 0,0205 frente al BF16 original en W4A16 y de 0,0542 en W4A4.

El modelo resuelve el problema de desplegar un modelo multimodal de 9B con requisitos de memoria y ancho de banda reducidos, manteniendo una fidelidad numerica alta respecto al checkpoint original. Es relevante ahora porque NVFP4 es el formato nativo de cuantizacion de las GPU Blackwell (B200/GB200) y esta empezando a soportarse en vLLM mediante el backend `modelopt_fp4`, lo que permite servir modelos multimodales de esta escala con pesos de 4 bits y activaciones de 4 o 16 bits.

La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 32 capas + codificador de vision), con atencion lineal y cabezas MTP; cuantizacion NVFP4 E2M1 en grupos de 16 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el repo ocupa 9,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo 16) con escalas `weight_scale`, `weight_scale_2` e `input_scale`; variantes W4A16 y W4A4; tambien disponibles GGUF, MLX 8/6/4/3 bits y Tenstorrent-Tensix |
| Idiomas soportados | No disponible (la calibracion se hizo con un corpus bilingue, pero no se enumeran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4); otras variantes en GGUF y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal con un decodificador de texto de 32 capas y un codificador de vision (`model.visual`, 333 tensores). Incluye atencion lineal con normas en FP32 (`A_log`/`norm`) y 15 tensores MTP (multi-token prediction), lo que sugiere decodificacion especulativa integrada en el modelo base. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion de Xylolabs aplica OBS/GPTQ sobre un corpus de calibracion bilingue y convierte las 248 proyecciones lineales del decodificador de texto a NVFP4 E2M1 en grupos de 16, mientras que el codificador de vision, las capas de embedding y salida, las normas de atencion lineal y los tensores MTP permanecen bit-exactos. Se ofrecen dos variantes: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). Frente a una cuantizacion RTN NVFP4 del mismo tamano, la version OBS/GPTQ reduce la KL media de 0,0459 a 0,0205 en W4A16 y de 0,0807 a 0,0542 en W4A4.

## Capacidades

- Generacion de texto conversacional multiturno (etiqueta `conversational` en el repo).
- Comprension de imagen y texto (`pipeline_tag: image-text-to-text`), con codificador de vision intacto en precision original.
- Razonamiento y matematicas heredados del modelo base Qwen3.5-9B (sin datos especificos en la informacion disponible).
- Generacion de codigo y soporte de tool calling: no confirmado en la informacion disponible.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la calibracion fue bilingue pero no se enumeran idiomas.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Despliegue multimodal en GPU Blackwell: el checkpoint NVFP4 esta pensado para servirse con vLLM (`--quantization modelopt_fp4`) en B200/GB200, donde el formato FP4 es nativo y reduce el ancho de banda de memoria frente a BF16.
- Asistentes de vision por computador en produccion: al mantener el codificador de vision sin cuantizar, el modelo puede usarse para descripcion de imagenes, extraccion de informacion de capturas o documentos y respuesta visual a preguntas sin degradar la parte visual.
- Chat conversacional de bajo coste: la variante W4A16 conserva un 95,58 % de top-1 en el conjunto Chat y un 93,00 % en WikiText-2, adecuada para atencion al cliente o asistentes internos donde el ahorro de memoria importa mas que la precision absoluta.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo publica metricas KL y top-1 frente a BF16 y frente a RTN NVFP4, por lo que sirve como referencia para investigar el impacto de OBS/GPTQ en modelos multimodales.
- Prototipado en estaciones MLX: las variantes MLX 8/6/4/3 bits permiten ejecutar el mismo modelo en Apple Silicon para pruebas de concepto antes de pasar a produccion en GPU.
- Inferencia en aceleradores Tenstorrent: la variante Tenstorrent-Tensix permite desplegar el modelo en hardware alternativo a NVIDIA dentro de pipelines de inferencia dedicados.
- Pipeline de generacion aumentada por recuperacion (RAG) multimodal: el modelo puede recibir imagenes y texto en la misma peticion, util para buscar en documentos escaneados y responder con citas.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al checkpoint BF16 en posiciones 256..510:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,36 GB | 0,028028 | 93,00 % | 0,012168 | 95,58 % | 0,021303 | 93,28 % | 0,020500 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 9,36 GB | 0,064561 | 88,73 % | 0,036281 | 92,01 % | 0,061846 | 88,81 % | 0,054229 | 6/7 |
| RTN NVFP4 (W4A16), mismo tamano | 9,36 GB | 0,050888 | 90,09 % | 0,034898 | 92,36 % | 0,052048 | 89,74 % | 0,045944 | no disponible |
| RTN NVFP4 (W4A4), mismo tamano | 9,36 GB | 0,086086 | 87,21 % | 0,059245 | 89,87 % | 0,096683 | 86,17 % | 0,080671 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 9,36 GB en NVFP4; con overhead de activaciones, KV cache y runtime se recomienda al menos 12-16 GB de VRAM para secuencias cortas y mas para contextos largos (no se publica la longitud de contexto).
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por soporte nativo de FP4; en generaciones anteriores el backend `modelopt_fp4` puede no estar disponible o emularse, con menor rendimiento.
- Compatibilidad con GPU de consumo: no confirmada; las RTX 40/50 no tienen ruta oficial documentada para NVFP4 en vLLM en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; para otras plataformas existen variantes GGUF (llama.cpp/Ollama), MLX (Apple Silicon) y Tenstorrent-Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-NVFP4 | No disponible (repo 9,4 GB) | No disponible | NVFP4, GGUF, MLX, Tenstorrent | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit/6bit/4bit/3bit | No disponible | No disponible | MLX | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision medible: la KL media sube de 0 (BF16) a 0,0205 en W4A16 y 0,0542 en W4A4; el top-1 cae hasta un 88,7 % en WikiText-2 con W4A4.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del tamano del repo.
- No se enumeran idiomas soportados; el rendimiento multilingue fuera del corpus de calibracion bilingue no esta garantizado.
- No hay datos sobre sesgos, alucinacion ni comportamiento en contextos largos.
- El soporte de NVFP4 depende del backend (vLLM `modelopt_fp4`); en hardware sin FP4 nativo el rendimiento puede degradarse o no estar soportado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no publica una evaluacion de seguridad ni de sesgos del modelo base.
- El modelo base Qwen3.5-9B tiene su propia model card; las limitaciones del original aplican tambien a esta version cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision upstream: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repo
- CSV de precision (referenciado en la model card): accuracy-by-size.csv dentro del repo
- Manifiesto (referenciado en la model card): MANIFEST dentro del repo
