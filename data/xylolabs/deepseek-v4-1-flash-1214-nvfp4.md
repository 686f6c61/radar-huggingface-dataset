# Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen
DeepSeek-V4.1-Flash-1214-NVFP4 es una cuantizacion en formato NVFP4 (ModelOpt, con tablas Engram en MXFP4) del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por Xylolabs. El modelo original es una variante "Flash" de la familia DeepSeek V4.1, disenada para obtener rendimiento comparable a modelos open source de varios veces su tamano, con soporte multimodal image-text-to-text y pipeline conversacional.

La cuantizacion reduce el repositorio de 510,30 GB del upstream a 428,99 GB repartidos en 48 shards: los expertos enrutados del backbone se transcodifican sin perdida de MXFP4 a NVFP4 de ModelOpt, las tablas Engram usan MXFP4 de bloque 32 y el resto de componentes (atencion, expertos compartidos, las 3 capas MTP, encoder de vision, embeddings y head) se mantienen identicos byte a byte al upstream. Es relevante ahora porque permite desplegar el modelo en vLLM 0.35.0 con pesos de 4 bits en GPU Blackwell/Hopper, manteniendo una fidelidad de ~92,3% de acuerdo top-1 frente al original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), capas MTP, tablas Engram y encoder de vision; familia deepseek_v41 |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; la card reporta una cache de 3,0 GB para un contexto de 32K |
| Tipos de cuantizacion | NVFP4 (ModelOpt) en expertos enrutados; MXFP4 bloque 32 en tablas Engram; fp8/8-bit en partes no cuantizadas segun tags |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB); versiones alternativas en GGUF y MLX 4-bit/3-bit |

## Arquitectura y entrenamiento
El checkpoint base es un transformer con capa de expertos enrutados (MoE), tres capas MTP (multi-token prediction), un encoder de vision y tablas Engram (memoria n-gram de 104,8 GB en memoria de host). La model card del upstream no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO; solo indica que la version 1214 es una actualizacion sistematica sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 que corrige limitaciones previas.

En esta cuantizacion de Xylolabs, los expertos enrutados se transcodifican sin perdida de MXFP4 a ModelOpt NVFP4, con una divergencia KL media de 0,0587 frente al checkpoint original y un 92,34% de acuerdo top-1 sobre WikiText-2, chat y texto retenido. La atencion, los expertos compartidos, las tres capas MTP, el encoder de vision, los embeddings y la head permanecen byte-identicos, lo que limita la degradacion al bloque de expertos y a las tablas Engram.

## Capacidades
- Generacion de texto conversacional y razonamiento de multiples pasos.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Prediccion multi-token (MTP) integrada en la arquitectura.
- Memoria n-gram segmentada (Engram) que en vLLM se aloja en memoria de host.
- Compatibilidad con agentes y pipelines de codigo (la card sugiere integrarla en agentes de programacion via llama.cpp).
- Generacion de codigo y matematicas: no confirmada de forma explicita en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso
- Inferencia conversacional multimodal en servidores: el pipeline image-text-to-text permite construir asistentes que reciben imagenes y texto, ejecutando el modelo con vLLM 0.35.0 sobre cuatro H200.
- Despliegue en produccion con vLLM: los pesos NVFP4 de ModelOpt estan pensados para el loader de DeepSeek V4.1 de vLLM 0.35.0; la descarga se realiza con `hf download` a un directorio local.
- Evaluacion comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con KL, acuerdo top-1 y perplejidad frente al upstream, util como referencia para elegir entre NVFP4, GGUF, MLX-4bit y MLX-3bit.
- Ejecucion con llama.cpp: la card indica que los ficheros GGUF de la familia (256GB) caben en dos H200 con 155 GiB de GPU y la tabla Engram en RAM de host, usando `llama-server -hf ... -ngl 99 -fa on`.
- Experimentacion en hardware Apple via MLX: existen variantes MLX 4-bit y 3-bit para prototipos sobre silicio de Apple.
- Integracion en flujos de agentes de programacion: la card propone prompts que instruyen a un agente de codigo para arrancar el modelo en llama.cpp y seguir la guia de inicio rapido.
- Analisis de documentos con imagen y texto en entornos de investigacion donde la licencia MIT permite redistribucion y modificacion.

## Benchmarks y rendimiento
La informacion disponible solo incluye metricas de fidelidad de cuantizacion (medidas en 2x NVIDIA H200, PyTorch 2.15.0+cu132, 8.176 tokens por split), no benchmarks de tareas como MMLU o HumanEval.

| Split | KL vs upstream | Acuerdo top-1 | Perplejidad | Perplejidad upstream |
|---|---:|---:|---:|---:|
| WikiText-2 | 0,085909 | 91,72% | 3,2216 | 3,1291 |
| Chat | 0,033501 | 93,43% | 6,4055 | 6,4227 |
| Retenido | 0,056709 | 91,88% | 8,2318 | 8,1447 |
| Media | 0,058706 | 92,34% | - | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 324,2 GB en GPU y la cache para un contexto de 32K ocupa 3,0 GB adicionales; la tabla n-gram Engram (104,8 GB) se gestiona en memoria de host con vLLM.
- GPU recomendadas: cuatro NVIDIA H200 de 141 GB para la configuracion NVFP4 con vLLM; dos H200 con la variante GGUF (155 GiB en GPU) en llama.cpp.
- Encaje en GPU de consumo: no es viable en ninguna GPU consumer segun los requisitos de memoria reportados.
- Opciones de despliegue: vLLM 0.35.0 (loader de DeepSeek V4.1), llama.cpp/llama-server; existen ademas formatos GGUF, MLX-4bit y MLX-3bit para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Formato | Tamano en disco | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4 | NVFP4 + MXFP4 | 428,99 GB (48 shards) | MIT | Hugging Face |
| Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF | GGUF | no disponible (variante 256GB mencionada) | MIT | Hugging Face |
| Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit | MLX 4-bit | no disponible | MIT | Hugging Face |
| Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit | MLX 3-bit | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (upstream) | safetensors (sin cuantizacion NVFP4) | 510,30 GB | MIT | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion introduce degradacion medible: perplejidad de 3,2216 frente a 3,1291 en WikiText-2 y acuerdo top-1 del 91,72% en ese split.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- El modelo upstream admite que aun queda por detras de los principales modelos propietarios en rendimiento agregado.
- No se documentan sesgos, comportamiento multilingue ni riesgo de alucinacion especifico en la informacion disponible.
- Requiere vLLM 0.35.0 (o superior con el loader de DeepSeek V4.1) o llama.cpp; versiones anteriores pueden no cargar correctamente los pesos NVFP4.
- La tabla Engram de 104,8 GB en memoria de host anade requisitos de RAM del servidor no cuantificados en la card.
- Licencia MIT: permite uso comercial y modificacion, siempre conservando el aviso de copyright y la licencia.
- Los ficheros GGUF son la ruta recomendada por el autor para llama.cpp; no mezclar formatos en un mismo despliegue.

## Enlaces
- Repositorio NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Tensix de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (dentro del repositorio de Hugging Face)
- Upstream DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Upstream DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Chat de DeepSeek: https://chat.deepseek.com/
