# neural-nova/gemma-4-31B-it-optimized

## Resumen

`neural-nova/gemma-4-31B-it-optimized` no es un modelo de pesos, sino una receta de despliegue reproducible para servir `google/gemma-4-31B-it` con vLLM. El repositorio contiene un Dockerfile basado en `vllm/vllm-openai:v0.20.0`, un script de lanzamiento (`launch_server.sh`) y un script de benchmarking automatizado (`run_benchmark.sh`) que compara una configuracion baseline frente a una optimizada. El modelo subyacente es un transformer denso e instruction-tuned de 30,7B parametros (todos activos), 60 capas y hidden size de 5.376, con una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha reside en la receta de optimizacion: activa KV cache en FP8 (e4m3), sube `--gpu-memory-utilization` a 0,95, fija `--max-num-seqs 128` y `--max-num-batched-tokens 16384`, habilita prefix caching y chunked prefill, y desactiva los codificadores de vision y audio con `--limit-mm-per-prompt '{"image": 0, "audio": 0}'` para liberar VRAM en cargas de trabajo puramente textuales. El autor reporta, sobre 1x H100-80GB, un aumento de throughput de peticiones de 0,85 a 1,41 req/s y una reduccion del TTFT medio de 133.009,7 ms a 70.845,6 ms.

Conviene subrayar que el repositorio no aloja pesos: `vllm serve` descarga el modelo desde `google/gemma-4-31B-it` en el arranque. La licencia declarada en el frontmatter es Apache 2.0, pero la propia model card incluye un TODO advirtiendo de que debe incorporarse el valor de licencia del modelo upstream antes de publicar, por lo que la licencia efectiva del modelo servido debe verificarse en el repositorio de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, instruction-tuned, multimodal (texto, imagen y audio); 60 capas, hidden size 5.376; 32 query heads / 16 KV heads en capas de ventana deslizante y 32 query heads / 4 KV heads en capas globales |
| Parametros totales | 30,7B (modelo subyacente `google/gemma-4-31B-it`) |
| Parametros activos | No aplica (modelo denso, todos los parametros activos) |
| Longitud de contexto | 262.144 tokens nativos; los benchmarks se ejecutan con `--max-model-len 24576` |
| Tipos de cuantizacion | KV cache en FP8 (e4m3); cuantizacion de pesos no disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 declarada en el repositorio; la model card advierte de que falta incorporar la licencia del modelo upstream |
| Formato de pesos | El repositorio no contiene pesos; vLLM descarga los pesos del repositorio upstream `google/gemma-4-31B-it`. Formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo servido es un transformer denso de 60 capas con hidden size de 5.376. La atencion combina capas de ventana deslizante (32 cabezas de consulta y 16 de clave/valor) con capas globales (32 cabezas de consulta y 4 de clave/valor), lo que reduce el coste de memoria del KV cache en las capas locales. Es un modelo multimodal con entradas de imagen y audio, aunque la receta de servicio las desactiva explicitamente para cargas de solo texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica del repositorio no esta en el modelo, sino en la configuracion de servicio: backend de atencion FlashInfer (`VLLM_ATTENTION_BACKEND=FLASHINFER`), KV cache en FP8, prefix caching, chunked prefill, tensor-parallel size 1 y limites de concurrencia y de tokens por lote ajustados a una unica H100-80GB. La desactivacion de los codificadores multimodales libera VRAM que se reasigna al KV cache, lo que explica buena parte de la mejora en throughput y latencia.

## Capacidades

- Generacion de texto y razonamiento con instrucciones, heredados del modelo `google/gemma-4-31B-it`.
- Procesamiento multimodal nativo de imagen y audio en el modelo upstream; en esta receta ambas modalidades quedan desactivadas por configuracion.
- Ventana de contexto nativa de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Servicio compatible con la API OpenAI de vLLM (`/v1/completions`, endpoint `/health` para comprobacion de estado).
- Soporte de prefix caching y chunked prefill para cargas con prompts repetidos o prellenados largos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en produccion sobre una unica H100-80GB: la receta optimizada ofrece 1,41 req/s y 365,6 tokens de salida por segundo con concurrencia 128, lo que permite servir un modelo de 30,7B en un solo nodo sin escalado horizontal.
- Analisis de documentos largos: con 262.144 tokens de contexto nativo y prefix caching activado, es adecuado para resumir o consultar expedientes, contratos o bases de conocimiento donde el mismo prefijo se reutiliza entre peticiones.
- Chatbots de atencion al cliente multi-turno: el TTFT medio de 70,8 s con prompts de hasta 3.686 tokens y concurrencia 128 debe evaluarse frente a los requisitos de latencia interactiva; resulta mas apropiado para colas asincronas o generacion por lotes que para respuesta en tiempo real estricta.
- Generacion de codigo por lotes: el throughput de 3.341,8 tokens totales por segundo permite procesar grandes volumenes de tareas de completado o refactorizacion en pipelines offline.
- Evaluacion y benchmarking reproducible: `run_benchmark.sh both` automatiza el arranque de los servidores baseline y optimizado, ejecuta `vllm bench serve` con 1.000 prompts y deja los JSON y logs en `/workspace`, lo que facilita comparar configuraciones antes de fijar una receta de produccion.
- Base para recetas de servicio en otros aceleradores: los parametros de concurrencia, cuota de memoria y tamano de lote por tokens sirven como punto de partida ajustable para GPUs con menos VRAM, reduciendo `--max-num-seqs` o `--max-model-len`.
- Entornos con requisitos de trazabilidad: la imagen Docker fija la version de vLLM (`v0.20.0`) y Transformers (5.x), lo que permite reproducir el entorno exacto de evaluacion.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1x NVIDIA H100-80GB con vLLM v0.20.0, `vllm bench serve`, dataset sintetico `random`, 1.000 prompts medidos, 10 de calentamiento descartados, longitud de entrada 409–3.686 tokens (nominal 2.048) y de salida 51–460 tokens (nominal 256), tasa de peticiones ilimitada y concurrencia 128:

| Metrica | Baseline | Optimizado |
|---|---|---|
| Throughput de peticiones (req/s) | 0,85 | 1,41 |
| Tokens de salida por segundo | 220,3 | 365,6 |
| Tokens totales por segundo | 2.013,7 | 3.341,8 |
| TTFT medio (ms) | 133.009,7 | 70.845,6 |
| TTFT p99 (ms) | 155.345,7 | 81.829,6 |
| TPOT medio | No disponible (la tabla de la model card aparece truncada) | No disponible (la tabla de la model card aparece truncada) |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden exclusivamente rendimiento de servicio.

## Requisitos de hardware

- VRAM: la receta esta validada en 1x H100-80GB con `--gpu-memory-utilization 0.95` y KV cache en FP8. No se especifica la VRAM minima para otras configuraciones.
- GPUs recomendadas: NVIDIA H100-80GB (unica configuracion probada). Para A100-80GB seria previsible un comportamiento similar, pero no esta validado en la informacion disponible.
- GPU de consumo: no hay datos que confirmen que un modelo denso de 30,7B con contexto de 24.576 tokens quepa en GPUs de consumo tipo RTX 4090 (24 GB) con esta receta; requeriria cuantizacion de pesos y reduccion de contexto, no documentadas aqui.
- Despliegue: vLLM v0.20.0 sobre la imagen `vllm/vllm-openai:v0.20.0`, con FlashInfer como backend de atencion, prefix caching, chunked prefill y tensor-parallel size 1. Otros motores (llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: 1,41 req/s, 365,6 tokens de salida por segundo y TTFT medio de 70,8 s con la carga de benchmark descrita; el TPOT no esta disponible porque la tabla de la model card aparece truncada.
- Almacenamiento y red: los pesos se descargan del repositorio upstream en el arranque y se cachean; se recomienda montar `~/.cache/huggingface` como volumen para evitar descargas repetidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos alternativos de tamano o tarea comparable, ni cifras de calidad que permitan una comparacion rigurosa. La unica comparacion documentada es interna, entre la configuracion baseline y la optimizada de esta misma receta.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de la disponibilidad y de las condiciones de acceso del repositorio `google/gemma-4-31B-it`. Si el modelo upstream esta sujeto a aceptacion de licencia, es necesario pasar `HF_TOKEN`.
- La licencia Apache 2.0 del frontmatter puede no reflejar la licencia del modelo servido; la propia model card marca como pendiente incorporar la licencia upstream. Verificar antes de cualquier uso comercial.
- La receta desactiva vision y audio (`--limit-mm-per-prompt '{"image": 0, "audio": 0}'`); las capacidades multimodales del modelo no estan disponibles en esta configuracion.
- El contexto de servicio esta limitado a 24.576 tokens (`--max-model-len`), muy por debajo de los 262.144 tokens nativos del modelo.
- Las cifras de rendimiento proceden de un unico entorno (1x H100-80GB, vLLM v0.20.0) y de un dataset sintetico; no deben extrapolarse a otras GPUs, versiones de vLLM o distribuciones de longitud reales.
- El TTFT medio de 70,8 s con concurrencia 128 hace esta configuracion poco adecuada para interaccion en tiempo real sin reducir concurrencia o acortar prompts.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo subyacente en la documentacion disponible.
- El repositorio registra 0 descargas y 0 likes, y la tabla de resultados aparece truncada en el TPOT; conviene reproducir el benchmark antes de adoptar las cifras como referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neural-nova/gemma-4-31B-it-optimized
- Modelo upstream: https://huggingface.co/google/gemma-4-31B-it
- Documentacion de vLLM: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
