# tuevuong/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Nanbeige4.3-3B, desarrollado por el usuario tuevuong a partir del modelo base de Nanbeige. El objetivo es reducir el peso del modelo de aproximadamente 7,9 GB en BF16 a unos 3,8 GB manteniendo una calidad de generacion aceptable, de modo que pueda servirse en GPUs de consumo con poca VRAM, como una RTX 5070 Ti de 16 GB. Es relevante ahora porque demuestra que el formato NVFP4 de NVIDIA, empaquetado mediante compressed-tensors, ya es viable en vLLM sobre arquitecturas Blackwell con modelos de arquitectura personalizada.

El modelo base emplea una arquitectura de atencion con bucles (looped attention, con `num_loops: 2`) y codigo de modelado propio (`modeling_nanbeige.py`), lo que exige `--trust-remote-code` y una serie de parches para funcionar en vLLM 0.33.0. La cuantizacion es de solo pesos: todas las capas `Linear` se convierten a FP4 (E2M1) con grupo de tamano 16 y escalas simetricas, mientras que `lm_head` se mantiene en mayor precision y el tokenizador es identico al del modelo original.

Esta ficha describe la variante cuantizada, no el modelo base; los datos de arquitectura, entrenamiento y capacidades del modelo original no estan disponibles en la informacion proporcionada y se indican como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion en bucles (looped attention, `num_loops: 2`), codigo de modelado personalizado (`modeling_nanbeige.py`) |
| Parametros totales | 4.169.800.704 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 16.384 tokens en la configuracion de servicio recomendada (`--max-model-len 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupo de 16, simetrico) en todas las capas `Linear` excepto `lm_head`; escalas de pesos y de activacion por grupo en `float8_e4m3fn` |
| Idiomas soportados | no disponibles oficialmente; la model card verifica salida coherente en ingles y vietnamita |
| Licencia | other (heredada del modelo base; consultar terminos de Nanbeige) |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B utiliza una arquitectura transformer con un diseno de atencion en bucles: cada capa de atencion se aplica dos veces (`num_loops: 2`), lo que genera nombres de capa con dos indices enteros (`model.layers.N.self_attn.loop_attns.M.attn`). Esta variante cuantizada conserva esa arquitectura y anade el bloque `quantization_config` en `config.json` con `quant_method: compressed-tensors` y `format: nvfp4-pack-quantized`, de modo que vLLM selecciona automaticamente los kernels NVFP4 (por ejemplo, `FlashInferCutlassNvFp4LinearKernel` en Blackwell).

La cuantizacion se realizo con llm-compressor mediante `QuantizationModifier(targets="Linear", scheme="NVFP4", ignore=["lm_head"])` seguido de un `oneshot`. La calibracion uso 20 fragmentos diversos (ingles, chino, codigo y matematicas) con `max_seq_length=2048`. No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con pipeline `text-generation`.
- Estilo de razonamiento integrado: la model card indica que el modelo produce un prefijo de razonamiento breve en `content` antes de la respuesta final (etiquetas think).
- Salida verificada en ingles y vietnamita por el autor de la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas oficialmente; solo verificacion cualitativa en ingles y vietnamita.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con ~3,8 GB de pesos, el modelo cabe en una RTX 5070 Ti (16 GB) y permite desplegar un chatbot multi-turno con contexto de hasta 16.384 tokens sin depender de la nube.
- Prototipado de aplicaciones LLM en estaciones de trabajo con poca VRAM: sirve para validar pipelines de inferencia con la API OpenAI-compatible de vLLM antes de migrar a modelos mayores.
- Evaluacion de cuantizacion NVFP4: util como banco de pruebas para medir la deriva de calidad frente al BF16 original en tareas genericas.
- Generacion de texto en ingles y vietnamita: adecuado para aplicaciones bilingues en esos idiomas, segun la verificacion del autor.
- Razonamiento breve con prefijo de pensamiento: encaja en flujos donde se quiere una traza corta de razonamiento antes de la respuesta, como resumenes o respuestas explicadas.
- Despliegue en contenedores Docker con vLLM: el repositorio incluye instrucciones y un parche para montar en la imagen oficial `vllm/vllm-openai:latest`, lo que facilita entornos reproducibles.
- No recomendado para dominios especializados: la calibracion fue generica y el autor advierte de deriva de calidad en dominios raros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es empirico: aproximadamente 21 tokens por segundo en una RTX 5070 Ti y unos 40 segundos hasta estado healthy con 16 GB de VRAM.

## Requisitos de hardware

- VRAM estimada: ~3,8 GB solo para pesos; con cache KV y overhead de vLLM, el autor reporta funcionamiento en una GPU de 16 GB con `--gpu-memory-utilization 0.90` y contexto de 16.384 tokens.
- GPU recomendadas: RTX 5070 Ti (Blackwell) verificada; se espera compatibilidad con otras GPUs Blackwell que soporten NVFP4. En GPUs sin soporte nativo de FP4 el rendimiento puede degradarse o no funcionar.
- Cabe en GPU de consumo: si, al menos en RTX 5070 Ti de 16 GB.
- Opciones de despliegue: vLLM 0.33.0 con backend `compressed-tensors` (verificado); llama.cpp, Ollama y TGI no estan documentados para este formato NVFP4.
- Latencia y throughput: ~21 tok/s en RTX 5070 Ti; ~40 s de arranque hasta healthy.
- Requiere `--trust-remote-code`, `--enforce-eager`, `--disable-flashinfer-autotune` y un parche en `vllm/v1/worker/gpu/attn_utils.py` (incluido como `vllm_attn_utils.py` en el repo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-NVFP4 (este) | 4,17 B | 16.384 en servicio recomendado | NVFP4 4 bits | other | Hugging Face, 114 descargas |
| Nanbeige/Nanbeige4.3-3B (base) | no disponible en la informacion | no disponible | BF16 | other | Hugging Face |
| Alternativas de ~3-4 B en 4 bits | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Cuantizacion de solo pesos calibrada con 20 fragmentos genericos: el autor advierte de deriva de calidad frente al BF16 original, especialmente en dominios raros.
- Requiere parches manuales: sin el archivo `vllm_attn_utils.py` parcheado, vLLM rechaza los nombres de capa de la atencion en bucles; ademas hay que desactivar el autotune de FlashInfer para evitar un segfault nativo.
- Dependencia de hardware Blackwell: los kernels NVFP4 estan pensados para GPUs con soporte FP4; en otras arquitecturas el comportamiento no esta garantizado.
- Licencia `other`: hay que revisar los terminos del modelo base Nanbeige antes de uso comercial.
- Idiomas: no hay lista oficial de idiomas soportados; solo se verifico ingles y vietnamita de forma cualitativa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de modelos de 3-4 B.
- Sesgos: no documentados.
- Fecha de creacion futura (2026-12-09) en los metadatos de Hugging Face; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo cuantizado: https://huggingface.co/tuevuong/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
