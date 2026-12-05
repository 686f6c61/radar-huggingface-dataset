# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una versión cuantizada del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base lo desarrolla el equipo Qwen de Alibaba y se presenta como un modelo nativo para agentes multimodales, con 9.653.104.368 parámetros totales y pipeline image-text-to-text.

La contribución de Xylolabs no es un reentrenamiento, sino una cuantización de bloque en coma flotante (block floating point, BFP) aplicada a las capas de atención, DeltaNet y MLP, manteniendo el resto de componentes en bf16 o float32. El repositorio ofrece dos variantes: bfp4 (bfloat4_b) y bfp8 (bfloat8_b), con tamaños empaquetados de 7,962 GB y 11,422 GB respectivamente, frente a los 17,91 GB del modelo en BF16.

La relevancia actual radica en que permite ejecutar un modelo de casi 10.000 millones de parámetros en hardware de inferencia de Tenstorrent con una degradación de calidad medida y acotada: la variante bfp4 presenta una KL media de 0,03473 frente a BF16, ligeramente inferior a la del cuantizado Q4_K_M de llama.cpp (0,03669), mientras que bfp8 baja hasta 0,00074.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención, capas DeltaNet y MLP (según nomenclatura de la model card); detalles completos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json` y metadatos `quant4.json`), más scripts `pack_tensix.py` y `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura multimodal que combina capas de atención con capas DeltaNet y MLP, según la estructura de pesos descrita en la model card (por ejemplo, `model.language_model.layers.0.mlp.down_proj.weight`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

La innovación técnica de esta publicación es el esquema de cuantización BFP por bloques: las matrices de atención, DeltaNet y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en bf16 o float32. La model card reporta métricas de divergencia KL calculadas sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. El repositorio incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) y una demo de pytest sobre tt-metal v0.81.1 para Blackhole.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento image-text-to-text según el pipeline declarado del modelo base.
- Razonamiento y matemáticas: capacidad heredada del modelo base Qwen3.5-9B, sin métricas publicadas en esta ficha.
- Generación de código: capacidad heredada del modelo base, sin métricas publicadas en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el modelo base se presenta como orientado a agentes multimodales nativos; no se detallan mecanismos específicos.
- Capacidades multilingües: no disponibles; la evaluación de cuantización cubre inglés y coreano.
- Ejecución en NPU Tensix (Wormhole y Blackhole) mediante ttnn/tt-metal, con empaquetado de tensores en DRAM.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal del modelo es desplegar Qwen3.5-9B en NPU Wormhole o Blackhole usando tt-metal y ttnn, con la variante bfp4 para maximizar el número de instancias por dispositivo gracias a sus 7,962 GB empaquetados.
- Servicio de chat con contexto de conversación: el modelo soporta la plantilla de chat de Qwen y generación multi-turno, adecuado para asistentes conversacionales desplegados en infraestructura Tensix.
- Procesamiento de documentos con imagen y texto: al declararse como image-text-to-text, puede emplearse en tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados, siempre que el entorno de inferencia soporte la parte visual.
- Evaluación de calidad de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar el round-trip de los pesos empaquetados frente a los originales, útil en pipelines de validación antes de producción.
- Prototipado en transformers: la model card incluye un ejemplo con `AutoModelForCausalLM` y `dtype="bfloat16"` que permite probar el modelo en GPU antes de portarlo a Tensix.
- Investigación sobre BFP: el repositorio sirve como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un modelo de 9,6B parámetros, con métricas KL comparables a Q4_K_M.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (bfloat4_b) | 7,962 | 0,03473 |
| bfp8 (bfloat8_b) | 11,422 | 0,00074 |
| BF16 (Qwen3.5-9B) | 17,91 | 0 |
| Q4_K_M (llama.cpp) | 5,780 | 0,03669 |

La KL se calcula sobre 16.312 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,962 GB para bfp4 y 11,422 GB para bfp8 en pesos empaquetados, más overhead de activaciones y caché KV.
- GPU: la model card muestra un ejemplo con `device_map="auto"` en transformers con dtype bfloat16, lo que requiere aproximadamente 18 GB o más para los pesos sin cuantizar; no se especifican GPU concretas.
- NPU: diseñado para Tenstorrent Wormhole y Blackhole; la demo de pytest apunta a `models/demos/blackhole/qwen36/demo/text_demo.py` sobre tt-metal v0.81.1.
- GPU de consumo: no confirmado; bfp4 podría caber en GPUs de 12-16 GB si el runtime lo soporta, pero no se documenta.
- Despliegue: transformers (referencia), ttnn/tt-metal para Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estas variantes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tensix-BFP4 (este) | 9,65B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face (Xylolabs) |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Q4_K_M de llama.cpp (referencia de calidad) | 9,65B | no disponible | Q4_K_M | Apache 2.0 | Derivado del base |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del Qwen3.5-9B original, que no se detallan en la información disponible.
- Riesgo de alucinación inherente al modelo base; la cuantización BFP4 añade una divergencia media de KL de 0,03473 frente a BF16, lo que puede degradar respuestas en tareas sensibles.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios realizados por Xylolabs.
- El soporte real está orientado a hardware Tenstorrent; en GPU el rendimiento y la compatibilidad no están documentados.
- Idiomas soportados no declarados; la evaluación de cuantización solo cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- La longitud de contexto no se especifica en la información disponible.
- El repositorio se reorganizó el 2026-11-27 fusionando las variantes BFP4 y BFP8, por lo que enlaces antiguos a repositorios separados pueden estar obsoletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
