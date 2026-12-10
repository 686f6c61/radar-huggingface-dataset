# SargeDev/Jev_Qwen3.8-27B-NVFP4-FP8

## Resumen

Jev_Qwen3.8-27B-NVFP4-FP8 es una cuantizacion de precision mixta NVFP4 + FP8 del modelo SargeDev/Jev_Qwen3.8-27B, publicado por el usuario SargeDev. El modelo base es a su vez un merge QLoRA sobre Huihui-Qwen3.8-27B-abliterated, afinado sobre el corpus de destilacion SargeDev/jev-distill-corpus-v3, orientado a la produccion de decisiones calibradas y estructuradas (juicios tipo nulo/eleccion/puntuacion). La ficha se centra en la variante cuantizada, que reduce el peso de 51 GB en bf16 a unos 28-29 GB en disco.

La relevancia de esta version es practica: emplea una receta de cuantizacion no uniforme con llm-compressor 0.14.0, manteniendo en FP8 las capas down_proj (las mas sensibles a 4 bits) y en NVFP4 W4A4 las proyecciones de atencion y gate/up_proj, con lm_head, embed_tokens y la cabeza MTP en alta precision. El autor verifica el modelo en una DGX Spark (GB10) con vLLM y el backend compressed-tensors, reportando unos 8 tok/s en generacion larga y respuestas JSON de juicio en 2-5 segundos.

Los pesos reales en safetensors suman 21.171.101.568 parametros (el nombre comercial "27B" no coincide con el recuento real del repositorio). El modelo esta etiquetado como text-classification, solo soporta ingles y se distribuye bajo licencia Apache-2.0. Esta pensado para servir con el razonamiento desactivado, ya que se entreno con thinking deshabilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8, tag qwen3_5_text) |
| Parametros totales | 21.171.101.568 (segun safetensors; el nombre indica 27B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion (el ejemplo de despliegue usa max-model-len 8192) |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1, bloque 16, escalas FP8-E4M3) en atencion y gate/up_proj; FP8_DYNAMIC en down_proj; lm_head, embed_tokens y cabeza MTP sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors en modo mixed-precision (nvfp4-pack-quantized + float-quantized) |

## Arquitectura y entrenamiento

El modelo base Jev_Qwen3.8-27B es un merge QLoRA de Huihui-Qwen3.8-27B-abliterated (una variante "abliterated" de la familia Qwen3.8), afinado sobre SargeDev/jev-distill-corpus-v3, un corpus de 740.957 filas de decisiones calibradas y tipadas (noul/choice/score) destiladas de Jev 1.13 (System One). El entrenamiento se realizo con thinking deshabilitado, de modo que el comportamiento afinado asume esa configuracion en inferencia.

La variante aqui descrita aplica una cuantizacion de precision mixta no uniforme con llm-compressor 0.14.0: NVFP4 W4A4 con escalas FP8-E4M3 y bloque de 16 en todas las proyecciones de atencion y en gate/up_proj, FP8_DYNAMIC con pesos por canal y activaciones por token en todas las down_proj, y alta precision para lm_head, embed_tokens y la cabeza MTP. La calibracion usa 512 muestras de hasta 2048 tokens: 384 prompts de juicio del propio corpus en el formato exacto de evaluacion (estado + pregunta + opciones) y 128 filas de ultrachat_200k para mantener una calibracion general de lenguaje. El resultado ocupa 28 GB frente a los 51 GB en bf16.

## Capacidades

- Generacion de texto en ingles con personalidad conversacional (el autor indica que el modelo se identifica como Qwen y mantiene su "chatty persona" tras la cuantizacion).
- Produccion de decisiones estructuradas y calibradas en JSON, en el formato de juicio estado + pregunta + opciones, con distribuciones de probabilidad intactas tras la cuantizacion.
- Clasificacion y puntuacion de opciones (pipeline text-classification), con salidas tipadas nulo/eleccion/puntuacion.
- Razonamiento de un solo paso orientado a decision (entrenado con thinking deshabilitado; no se recomienda el modo thinking para el comportamiento afinado).
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Enrutamiento y seleccion de opciones en pipelines: el modelo evalua un estado y una lista de opciones y devuelve una eleccion con puntuacion calibrada, adecuado por su entrenamiento especifico en formato noul/choice/score.
- Moderacion y juicio automatizado con salida JSON: genera veredictos estructurados que se pueden parsear directamente, con latencia de 2-5 s por respuesta en DGX Spark.
- Clasificacion de texto con umbrales calibrados: al producir distribuciones de probabilidad, permite fijar umbrales de confianza en lugar de depender de etiquetas discretas.
- Despliegue en hardware de borde o estaciones compactas: con 28 GB de pesos y cuantizacion NVFP4/FP8, encaja en una DGX Spark (GB10) con vLLM y compressed-tensors, sin necesidad de GPUs de centro de datos.
- Evaluacion de calidad y ranking de respuestas: el formato de puntuacion permite usarlo como juez en pipelines de evaluacion de otros modelos.
- Prototipado de motores de decision sin censura: la ascendencia abliterated y la etiqueta "uncensored" lo hacen util para experimentacion con contenido que otros modelos rechazan, siempre bajo revision legal y etica propia.
- Servicio de inferencia de bajo coste en ingles: la reduccion de 51 GB a 28 GB permite servir el modelo con menor huella de memoria y mayor densidad por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de despliegue en DGX Spark (GB10) con vLLM 0.28-era y `--quantization compressed-tensors`: aproximadamente 8 tok/s en generacion de un solo flujo con completaciones de mas de 200 tokens, y respuestas JSON de juicio en 2-5 segundos. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 28 GB; con cache KV y margen de servicio, el autor sugiere `--gpu-memory-utilization 0.80` en una DGX Spark (GB10), lo que implica un dispositivo con al menos 32-40 GB utilizables.
- GPU verificada: NVIDIA DGX Spark (GB10, sm_121a) con vLLM 0.28-era y backend compressed-tensors.
- GPU consumer: no se documenta compatibilidad con RTX 4090 (24 GB), que quedaria por debajo de los 28 GB de pesos; no hay datos de ejecucion en GPUs consumer en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` es la unica via documentada. No se mencionan llama.cpp, Ollama ni TGI, y el formato NVFP4/compressed-tensors no es compatible con ellos de forma directa.
- Latencia y throughput: unos 8 tok/s en un solo flujo y 2-5 s por respuesta JSON de juicio en GB10; sin datos para otras GPUs.
- Configuracion de referencia: `--max-model-len 8192`, `--gpu-memory-utilization 0.80`, thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev_Qwen3.8-27B-NVFP4-FP8 | 21,17 mil millones (reales) | no disponible (ejemplo a 8192) | NVFP4 + FP8 mixta | Apache-2.0 | Hugging Face, 21 descargas |
| SargeDev/Jev_Qwen3.8-27B (base) | no disponible (nombre 27B) | no disponible | bf16 (51 GB) | Apache-2.0 (heredada) | Hugging Face |
| Huihui-Qwen3.8-27B-abliterated | no disponible (nombre 27B) | no disponible | bf16 | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de la misma categoria fuera de la familia; la comparacion se limita a parametros, formato y licencia segun la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Entrenado con thinking deshabilitado: usar el modo thinking puede degradar el comportamiento afinado.
- Modelo "uncensored" derivado de una variante abliterated: puede generar contenido sensible, ofensivo o no alineado con politicas de uso; requiere filtros y revision propios en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las decisiones calibradas no garantizan correccion factual.
- La etiqueta text-classification y el enfasis en juicios estructurados implican que su uso como asistente general puede no ser optimo.
- El nombre comercial "27B" no coincide con los 21,17 mil millones de parametros reales del repositorio; conviene dimensionar el hardware con el recuento real.
- Compatibilidad de despliegue limitada: el formato compressed-tensors NVFP4/FP8 solo esta verificado con vLLM en GB10; otras plataformas no estan documentadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el corpus de destilacion pueden arrastrar condiciones adicionales no detalladas en la informacion disponible.
- Comunidad muy pequena (21 descargas, 1 like) y sin benchmarks publicados: madurez y calidad no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Jev_Qwen3.8-27B-NVFP4-FP8
- Modelo base: https://huggingface.co/SargeDev/Jev_Qwen3.8-27B
- Modelo de origen abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Herramienta de cuantizacion: llm-compressor 0.14.0 (vllm-project)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
