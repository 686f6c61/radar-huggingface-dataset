# tuevuong/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario tuevuong. El checkpoint se ha generado con llm-compressor sobre la libreria compressed-tensors y esta pensado para su despliegue en vLLM. El modelo base es un transformer de aproximadamente 4.170 millones de parametros con una arquitectura de atencion con bucles (looped attention, `num_loops: 2`) implementada en un fichero `modeling_nanbeige.py` personalizado.

La relevancia de esta ficha es doble. Por un lado, documenta una receta de cuantizacion NVFP4 (FP4 E2M1 con grupo de 16 y escalas FP8) que reduce el peso de unos 7,9 GB en BF16 a unos 3,8 GB. Por otro, advierte de un problema de compatibilidad conocido: el checkpoint carga en vLLM 0.33.0 pero no es servible todavia por dos incompatibilidades de arquitectura, ninguna de ellas relacionada con la cuantizacion.

Conviene subrayar que se trata de un artefacto de cuantizacion, no de un modelo nuevo entrenado. La tokenizacion es identica a la del modelo base (LlamaTokenizer) y solo se han cuantizado las capas `Linear`, excluyendo `lm_head`. La licencia figura como "other", por lo que las condiciones de uso comercial dependen de las del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion en bucles (looped attention, `num_loops: 2`), implementacion custom en `modeling_nanbeige.py` |
| Parametros totales | 4.169.800.704 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo de 16, simetrico) en pesos; escalas de activacion dinamicas por grupo en `float8_e4m3fn`; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible (calibracion con fragmentos en ingles, chino, codigo y matematicas) |
| Licencia | other |
| Formato de pesos | safetensors con `quantization_config` de compressed-tensors (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con atencion en bucles: cada capa contiene submodulos de atencion repetidos (`loop_attns.M.attn`), con `num_loops: 2`. Esta es la razon por la que requiere `trust-remote-code` y un fichero de modelado propio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La cuantizacion se realizo con `QuantizationModifier(targets="Linear", scheme="NVFP4", ignore=["lm_head"])` seguido de un proceso `oneshot`. Los pesos se almacenan en FP4 E2M1 con grupo de 16 y simetria, con escalas de peso y de activacion dinamicas por grupo en `float8_e4m3fn`. La calibracion uso 20 fragmentos diversos (ingles, chino, codigo y matematicas) con `max_seq_length=2048`. La cuantizacion es solo de pesos: el tokenizador y el resto de la logica del modelo permanecen intactos respecto al original.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo y matematicas, segun la composicion de la calibracion empleada.
- Capacidad multilingue parcial: la calibracion incluyo ingles y chino, aunque no se documentan los idiomas oficialmente soportados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia de texto de bajo coste en memoria: al ocupar unos 3,8 GB en NVFP4 frente a los 7,9 GB en BF16, permite alojar el modelo en GPUs con menos VRAM una vez resuelta la compatibilidad con vLLM.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y el tag `conversational` lo orientan a dialogos multi-turno, aunque la longitud de contexto no esta documentada.
- Evaluacion de recetas NVFP4: sirve como referencia practica para validar el flujo llm-compressor + compressed-tensors en arquitecturas no estandar.
- Generacion de codigo y tareas matematicas basicas: la calibracion incluyo fragmentos de codigo y matematicas, por lo que el checkpoint conserva cierta capacidad en esos dominios, con posible deriva frente al BF16.
- Experimentacion en entornos de investigacion con vLLM y kernels NVFP4: util para estudiar el comportamiento de la cuantizacion FP4 en capas `Linear` con escalas dinamicas.
- Base para trabajos de compatibilidad de arquitecturas en motores de inferencia: el checkpoint documenta de forma explicita los fallos de vLLM, lo que lo convierte en un caso de prueba para parchear el soporte de atencion en bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB solo para pesos en NVFP4, mas memoria para cache KV y activaciones (no cuantificadas en esta receta).
- GPU recomendadas: no disponible de forma especifica; al requerir kernels NVFP4, se orienta a hardware con soporte FP4 nativo (generaciones recientes de GPU de datacenter).
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero la disponibilidad de kernels NVFP4 en esas GPUs no esta confirmada en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors --trust-remote-code`; llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles; ademas, el checkpoint no es servible actualmente en vLLM 0.33.0 por los fallos de compatibilidad descritos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado de despliegue |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 (este) | 4,17 B | no disponible | NVFP4 (4 bits) | other | Carga en vLLM 0.33.0 pero no es servible (fallos de arquitectura) |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17 B | no disponible | BF16 | other | Depende del soporte de la arquitectura en bucles |
| Alternativas de ~3-4 B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no es servible en vLLM 0.33.0: los nombres de las capas de atencion en bucle (`model.layers.N.self_attn.loop_attns.M.attn`) son rechazados por `extract_layer_index`, y tras parchear `vllm/v1/worker/gpu/attn_utils.py` se produce un segfault durante el warmup de GEMM NVFP4.
- La cuantizacion es solo de pesos y la calibracion uso fragmentos genericos, no ajustados a tareas, por lo que cabe esperar cierta deriva de calidad frente al BF16 en dominios poco representados.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia es "other": las condiciones de uso comercial deben consultarse en el modelo base Nanbeige/Nanbeige4.3-3B.
- Requiere `trust-remote-code` por la implementacion custom de la arquitectura, lo que implica ejecutar codigo no auditado en el entorno de despliegue.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/tuevuong/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
