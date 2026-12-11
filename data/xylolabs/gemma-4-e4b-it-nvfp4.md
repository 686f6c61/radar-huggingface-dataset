# Xylolabs/gemma-4-E4B-it-NVFP4

## Resumen

gemma-4-E4B-it-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas FP8 E4M3) del modelo multimodal google/gemma-4-E4B-it, publicada por Xylolabs. El modelo base es un transformer multimodal de Google capaz de procesar imagen, texto y audio (pipeline image-text-to-text), con aproximadamente 8.000 millones de parametros totales. Esta version reduce el peso de los pesos a 10,20 GB manteniendo en BF16 exacto las torres de vision y audio, los embeddings multimodales, el token embedding y la cabeza de salida.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion agresiva a 4 bits (W4A16 y W4A4) sobre un modelo multimodal completo, con metodos de calibracion avanzados (Full-Hessian Block-OBS, GPTQ intra-bloque, refit de escalas FP8 y descenso por coordenadas) y con metricas de divergencia KL frente al checkpoint BF16 de referencia. Es un ejemplo practico de como comprimir un modelo de ~8B para despliegue en hardware con soporte FP4, sin degradar las partes sensibles del pipeline multimodal.

La licencia declarada es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en safetensors en tres shards. El modelo esta pensado para inferencia con vLLM mediante el backend de cuantizacion `modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision y audio) con 42 capas de decodificador de texto; cuantizacion NVFP4 group-16 |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) en pesos del decodificador de texto y proyeccion por capa; W4A16 y W4A4; torres de vision/audio, embeddings y lm_head en BF16 |
| Idiomas soportados | no disponible (la calibracion usa tokens bilingues, pero no se detalla el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,20 GB totales) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google que integra un decodificador de texto de 42 capas con torres de vision y audio, embeddings multimodales y una cabeza de salida. Esta version cuantizada mantiene intactos en BF16 los 1.411 tensores correspondientes a las torres de vision y audio, los embeddings multimodales, el token embedding y `lm_head`, y cuantiza a NVFP4 group-16 los 42 bloques del decodificador de texto mas la `per_layer_model_projection`.

El proceso de cuantizacion combina Full-Hessian Block-OBS, GPTQ intra-bloque con ordenacion por activaciones en columnas de 16, refit de escalas FP8 E4M3 y descenso por coordenadas con Hessiano completo, sobre 128 x 1024 tokens de calibracion bilingues limpios sin solapamiento con los textos de evaluacion. El autor reporta una reduccion del 90,61 % del error cuadratico medio (MSE) frente a RTN y una mejora del -62,31 % en KL medio W4A16 respecto a una referencia denominada "cosmicproc" con menor tamano de pesos. No se detallan en la informacion disponible los datos de preentrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`).
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento multimodal.
- Procesamiento de audio, segun la presencia de una torre de audio en el modelo base.
- Razonamiento de multiples pasos y conversacion multi-turno (heredado del modelo base instruct).
- Capacidades multilingues del modelo base (no se detalla el conjunto exacto de idiomas).
- Tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente: no confirmado en la informacion disponible.

## Casos de uso

- Asistente multimodal en produccion con requisitos de VRAM ajustados: al ocupar 10,20 GB en NVFP4, el modelo puede desplegarse en GPUs con soporte FP4 donde la version BF16 no cabria, manteniendo las torres de vision y audio en precision completa.
- Descripcion y analisis de imagenes en pipelines de documentacion: el modelo responde a preguntas sobre imagenes con la torre de vision intacta en BF16, lo que preserva la calidad de la extraccion visual.
- Transcripcion y comprension de audio en asistentes: la torre de audio en BF16 permite integrar el modelo en flujos de resumen o Q&A sobre audio sin degradacion por cuantizacion.
- Chatbot conversacional multi-turno: el decodificador de texto cuantizado a W4A16 presenta un KL medio de 0,0827 y un top-1 del 89,97 % en la evaluacion del autor, adecuado para conversacion general.
- Despliegue en vLLM con backend `modelopt_fp4`: permite servir el modelo mediante `vllm serve` con cuantizacion nativa FP4, simplificando la integracion en infraestructura existente.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia para investigadores que comparan W4A16 frente a W4A4 y metodos como RTN frente a Block-OBS/GPTQ en modelos multimodales.
- Prototipado en entornos con GPUs Blackwell o hardware compatible con FP4, donde el ahorro de memoria frente a BF16 es critico.

## Benchmarks y rendimiento

El autor publica metricas de divergencia KL y acuerdo top-1 frente al checkpoint BF16 de referencia sobre tres textos (WikiText-2, Chat y Held-out, posiciones 256..510):

| Build | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL Held-out | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,106436 | 86,57 % | 0,059273 | 91,62 % | 0,082244 | 89,97 % | 0,082651 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 10,20 GB | 0,272135 | 78,78 % | 0,170355 | 86,20 % | 0,217335 | 82,82 % | 0,219942 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 10,20 GB | 0,269891 | 78,81 % | 0,171824 | 86,08 % | 0,224545 | 83,28 % | 0,222087 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 10,20 GB | 0,442548 | 73,64 % | 0,282602 | 81,85 % | 0,350624 | 79,37 % | 0,358591 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,20 GB solo de pesos; con overhead de activaciones y cache KV, se recomienda al menos 16 GB de VRAM para W4A16.
- GPUs recomendadas: hardware con soporte nativo FP4 (por ejemplo, GPUs Blackwell como B200 o RTX 50xx) para aprovechar el backend `modelopt_fp4`; en GPUs sin soporte FP4 el rendimiento puede degradarse o requerir de-cuantizacion.
- Cabe en GPU de consumo: si el hardware soporta FP4 y dispone de al menos 16 GB de VRAM; en GPUs Ampere o anteriores no se garantiza el soporte nativo del formato.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; el autor ofrece tambien formatos GGUF y MLX (8, 6, 4 y 3 bits) en repositorios separados para llama.cpp/Ollama y Apple Silicon respectivamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-it-NVFP4 | ~8B | no disponible | NVFP4 safetensors | Apache 2.0 | Cuantizacion W4A16/W4A4 con torres multimodales en BF16 |
| google/gemma-4-E4B-it (base) | ~8B | no disponible | BF16 safetensors | Apache 2.0 | Referencia de calidad, mayor peso (~16 GB estimado) |
| Xylolabs gemma-4-E4B-it-GGUF | ~8B | no disponible | GGUF | Apache 2.0 | Variante para llama.cpp/Ollama |
| Xylolabs gemma-4-E4B-it-MLX-4bit | ~8B | no disponible | MLX | Apache 2.0 | Variante para Apple Silicon |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto al BF16: el KL medio W4A16 es 0,0827 y el W4A4 sube a 0,2199, con perdida de acuerdo top-1 (89,97 % y 82,82 % respectivamente).
- La variante W4A4 solo respondio correctamente 6 de 7 preguntas en la evaluacion del autor, frente a 7/7 de W4A16.
- Requiere hardware con soporte FP4 para un rendimiento optimo; en GPUs sin soporte nativo puede no ser desplegable directamente con vLLM `modelopt_fp4`.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma especificas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo LICENSE y NOTICE del repositorio y respetar los terminos del modelo base de Google.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta cuantizacion.
- No se confirma soporte de tool calling ni de capacidades de agente en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revision upstream: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
