# Ternii/Qwen4-35B-A3B-TR2.53-G

## Resumen

Qwen4-35B-A3B-TR2.53-G es una traduccion cuantizada del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Ternii (Wai Chung) bajo licencia Apache-2.0. No es un modelo nuevo ni un fine-tuning: es el mismo modelo base con los pesos de sus capas lineales almacenados como trits (digitos ternarios) en lugar de BF16, mediante una tecnica propietaria denominada TR Quantisation. El resultado es una representacion de aproximadamente 2,53 trits por peso de media (2,25 sin contar la tabla de embeddings n-gram), con un codigo entero pequeno sobre una rejilla simetrica de 9 o 27 niveles y una escala de 16 bits por grupo de pesos.

El modelo conserva la arquitectura MoE, el tokenizador y la plantilla de chat originales de Qwen. Segun los safetensors publicados, el checkpoint contiene 10.599.266.211 parametros, aunque el nombre comercial hace referencia a los 35B del modelo base; la discrepancia se explica porque el repo almacena los pesos empaquetados como trits y no como tensores densos. El tamano total del repositorio es de 33,3 GB, de los cuales 13,8 GB corresponden a la tabla de embeddings n-gram almacenada en un fichero aparte que el runtime lee desde el SSD.

La relevancia de esta ficha es doble: por un lado, demuestra una via de compresion agresiva de modelos MoE de gran tamano sin reentrenamiento; por otro, exige un runtime especifico (plugin `tritq-qwen38` sobre vLLM 0.32.0) y hardware con NVMe local, lo que limita su adopcion a entornos controlados. La model card reporta un rendimiento en decodificacion de 102,9 tokens/s con un usuario en una DGX Spark, inferior al de la release anterior del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura original de Qwen4-35B-A3B), con mezcladores hyper-connection y cabeza MTP |
| Parametros totales | 10.599.266.211 segun safetensors (modelo base nominal de 35B); no disponible el desglose exacto de parametros activos |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo de la model card (`--max-model-len 16384`); no disponible el maximo nativo del modelo base |
| Tipos de cuantizacion | TR Quantisation a 2,53 trits por peso de media (2,25 sin la tabla n-gram), rejilla simetrica de 9 o 27 niveles, escala de 16 bits por grupo; capas lineales calibradas con GPTQ; routers, hyper-connection weights, norms y cabeza MTP en BF16; tabla n-gram empaquetada a 3 trits por fila |
| Idiomas soportados | en (segun la model card y los tags); el modelo base Qwen4 probablemente soporta mas idiomas, pero no se declara en esta ficha |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tensores trit empaquetados) + `ngram_tq27.bin` (tabla n-gram empaquetada); existe una version GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora modulos de hyper-connection (mezcladores entre capas) y una cabeza de prediccion multi-token (MTP) usada para decodificacion especulativa. La traduccion TR2.53-G no modifica la arquitectura, el tokenizador ni la plantilla de chat: sustituye los pesos de las capas lineales por codigos trit calibrados con GPTQ, mantiene los routers, las normas, los pesos de hyper-connection y la cabeza MTP en BF16 (estos ultimos cuantizados a 8 bits al cargar), y anade una tabla de embeddings n-gram empaquetada a 3 trits por fila que el runtime lee desde disco.

No hay reentrenamiento ni fine-tuning en esta release. Los datasets listados en los tags (nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k, OpenAssistant/oasst2, CohereLabs/aya_dataset) corresponden al modelo base o al proceso de calibracion, no a un entrenamiento adicional documentado en la model card. La unica innovacion tecnica destacable es la propia cuantizacion ternaria con escalas por grupo y la integracion en vLLM mediante el plugin `tritq-qwen38`, que anade el metodo de cuantizacion `trit` y habilita decodificacion especulativa MTP con parada por confianza (vLLM PR #60068).

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y matematicas: los tags incluyen GSM8K y Hendrycks MATH como parte del linaje de datos del modelo base.
- Generacion de codigo: el tag OpenCodeInstruct sugiere entrenamiento orientado a codigo en el modelo base.
- Modo thinking desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`; los benchmarks del autor se ejecutaron con thinking off.
- Decodificacion especulativa MTP con hasta 6 tokens borrador y umbral de confianza 0,7 (configurable).
- Servicio compatible con la API OpenAI a traves de vLLM (`/v1`).
- Capacidades multilingues: la model card solo declara ingles; el modelo base Qwen4 probablemente soporta mas idiomas, pero no se documenta aqui.
- No se declara soporte de vision en esta release: el encoder visual fue eliminado del repo (solo se publica el modelo de texto).
- No se documenta tool calling ni function calling en la model card; no disponible.

## Casos de uso

- Despliegue de inferencia de texto en una unica DGX Spark: el modelo cabe en 18,11 GiB de VRAM en la configuracion servida, por lo que es viable en un nodo con GPU de 128 GB unificada y NVMe local para la tabla n-gram.
- Sustitucion de un modelo denso de 35B en produccion con restricciones de memoria: la cuantizacion ternaria reduce el peso en GPU a 18,11 GiB, lo que permite servir el modelo en GPUs donde un BF16 equivalente no cabria.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia para investigadores que comparan TR Quantisation con GPTQ, AWQ o NVFP4 en modelos MoE.
- Generacion de codigo asistida: el linaje OpenCodeInstruct del modelo base lo hace adecuado para autocompletado y generacion de fragmentos en editores, siempre que se acepte el rendimiento reducido frente a la release anterior.
- Razonamiento matematico y resolucion de problemas: el modelo base fue entrenado con GSM8K y Hendrycks MATH, por lo que puede usarse en pipelines de verificacion de soluciones paso a paso.
- Chat multi-turno con contexto de hasta 16.384 tokens: suficiente para conversaciones largas o documentos de entrada moderados, con la API OpenAI de vLLM como interfaz.
- Benchmarking de decodificacion especulativa MTP: la configuracion expone umbrales de confianza y profundidad de fallback, lo que permite medir la tasa de aceptacion de borradores en distintos workloads.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval ni GSM8K para este checkpoint. Solo incluye comparativas de velocidad y tamano frente a la release anterior del mismo autor:

| Metrica | Qwen4-35B-A3B TR2.53-G | Qwen3.6-35B-A3B TR2.25-G | Ratio |
|---|---|---|---|
| Decodificacion, 1 usuario (tokens/s) | 102,9 | 182,3 | x0,56 |
| Decodificacion, respuestas largas, 1/4/8 usuarios | 99,2 / 54,4 / 38,4 | 161,9 / 81,5 / 54,1 | x0,61 / x0,67 / x0,71 |
| Procesamiento de prompt, 2.048 tokens | ~2,9k | ~3,4k | x0,84 |
| Pesos en VRAM servidos (MTP y draft heads incluidos) | 18,11 GiB | 17,43 GiB | +0,7 GiB |
| Descarga | 33,3 GB | 18,0 GB | mayor |
| Tasa de aceptacion de borradores MTP (1 usuario) | 76 % (2,17 tokens por paso de verificacion) | 83 % (2,87 tokens por paso) | inferior |

El autor indica que la precision en los cuatro benchmarks principales y en matematicas multilingue es equivalente a la misma traduccion ejecutada con llama.cpp, sin diferencias significativas item a item. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,11 GiB de pesos en GPU en la configuracion servida, mas cache KV BF16; la configuracion de ejemplo usa `--gpu-memory-utilization 0.6`.
- GPU recomendadas: NVIDIA DGX Spark (unica plataforma validada en la model card); no se documentan otras GPUs.
- Cabe en GPU de consumo: no confirmado; el requisito de leer la tabla n-gram de 13,8 GB desde NVMe local y la necesidad del plugin `tritq-qwen38` hacen inviable un despliegue en RTX 4090 sin validacion adicional.
- Almacenamiento: imprescindible NVMe local para la tabla n-gram; el runtime la lee desde el SSD durante la inferencia.
- Opciones de despliegue: vLLM 0.32.0 con el plugin `tritq-qwen38` 0.4.1 (imagen Docker `ghcr.io/ternii-ai/tritq-qwen38:0.4.1`); existe una version GGUF para llama.cpp y Mac en repo separado.
- Latencia y throughput: 102,9 tokens/s de decodificacion con un usuario; ~2,9k tokens/s de procesamiento de prompt con 2.048 tokens; 38,4 tokens/s con 8 usuarios en respuestas largas (medido en DGX Spark, thinking off, cache KV BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B TR2.53-G (este) | 10.599.266.211 en safetensors (base nominal 35B) | 16.384 en config de ejemplo | 102,9 tok/s decodificacion (1 usuario, DGX Spark) | apache-2.0 | Hugging Face, requiere plugin vLLM |
| Qwen3.6-35B-A3B TR2.25-G | no disponible en esta ficha | no disponible | 182,3 tok/s decodificacion (1 usuario, DGX Spark) | no disponible | Hugging Face, runtime `tritq-qwen36:0.2` |
| Qwen4-35B-A3B (BF16 original) | 35B nominales | no disponible | no disponible | apache-2.0 | Hugging Face |
| Checkpoint NVFP4 de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no encontrado en Hugging Face a fecha 2026-12-07 segun el autor |

## Limitaciones y advertencias

- Requiere un runtime propietario (`tritq-qwen38` 0.4.1 o posterior) sobre vLLM 0.32.0; no funciona con vLLM estandar, llama.cpp ni Ollama en esta version.
- Necesita la tabla n-gram (13,8 GB) en NVMe local; sin ese almacenamiento el modelo no puede servirse correctamente.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado en esta ficha.
- El encoder visual fue eliminado: no hay capacidades de vision en este repo.
- Rendimiento inferior a la release anterior del mismo autor: 102,9 frente a 182,3 tokens/s con un usuario, y mayor tamano de descarga (33,3 GB frente a 18,0 GB).
- El numero de parametros reportado por safetensors (10.599.266.211) no coincide con el nominal de 35B del modelo base; conviene verificar el desglose antes de planificar capacidad.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la model card.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del plugin y del formato trit puede limitar la portabilidad a otros entornos.
- El autor indica que las causas del menor rendimiento son probables pero no perfiladas en vLLM (mayor lectura de bytes por token y menor tasa de aceptacion de borradores MTP).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G
- Version GGUF: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime: https://github.com/ternii-ai/tritq-vllm
- Imagen Docker: ghcr.io/ternii-ai/tritq-qwen38:0.4.1
- Paper o blog de TR Quantisation: no disponible en la informacion proporcionada.
