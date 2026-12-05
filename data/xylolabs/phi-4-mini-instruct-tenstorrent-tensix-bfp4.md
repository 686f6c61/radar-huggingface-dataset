# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una versión cuantizada de microsoft/Phi-4-mini-instruct, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y ttnn. El modelo conserva la arquitectura y los pesos del original (4.450.618.368 parámetros, transformer denso con atención de tipo RoPE largo), pero reemplaza parte de las matrices por formatos de coma flotante por bloques propios del hardware Tensix: bfloat4_b en las capas MLP y bfloat8_b en la atención, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: demuestra cómo llevar un modelo de 4,4 mil millones de parámetros a NPUs de Tenstorrent con una degradación de calidad medida (KL medio de 0,0503 frente a BF16, inferior al 0,0670 de una cuantización Q4_K_M equivalente). El paquete pesa 3,444 GB empaquetado, lo que lo hace atractivo para inferencia en hardware de bajo consumo y para entornos donde no hay GPU NVIDIA disponibles.

El modelo base Phi-4-mini-instruct está entrenado principalmente para instrucciones en inglés, con ventana de contexto de 128.000 tokens en el original, aunque el adaptador de esta versión incluye un mecanismo de reconstrucción de prefijo al superar 4.096 tokens que conviene tener en cuenta. La licencia es MIT tanto para los pesos como para el código adaptador (Apache 2.0 en el código de Xylolabs).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-mini-instruct), atención con RoPE largo, cuantización por bloques Tensix |
| Parametros totales | 4.450.618.368 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el adaptador reconstruye prefijo al cruzar 4.096 tokens |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); empaquetado BFP4 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (pesos); Apache 2.0 (código adaptador y herramientas) |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` e índice de shards |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-instruct de Microsoft, un transformer denso de 4,4 mil millones de parámetros con atención de tipo RoPE largo y entrenamiento orientado a instrucciones, razonamiento y código. Xylolabs no reentrena: aplica una cuantización post-entrenamiento con su pipeline tensix-bfp-gptq (v0.1.0), que convierte las matrices del MLP a bfloat4_b y las de atención a bfloat8_b, dejando el resto en bf16. El resultado se empaqueta en safetensors con metadatos por capa (`quant4.json`) que indican el formato de cada matriz.

La innovación técnica principal es el uso de block floating point (BFP) nativo de Tensix, que agrupa valores en bloques con un exponente compartido, reduciendo el coste de memoria y permitiendo ejecución directa en NPUs Tenstorrent vía ttnn. El adaptador `phi3_longrope_generation` reconstruye el prefijo de la caché KV cuando la generación cruza los 4.096 tokens, necesario para mantener coherencia en contextos largos con caché. La calidad se valida con KL divergence sobre 16.312 posiciones de un conjunto de referencia inglés/coreano: 0,0503 frente a BF16, mejor que el Q4_K_M emparejado (0,0670).

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas de Phi-4-mini-instruct.
- Razonamiento multi-paso y resolución de problemas matemáticos de nivel medio.
- Generación y explicación de código, con soporte de conversaciones técnicas.
- Seguimiento de instrucciones con plantilla de chat (`apply_chat_template`).
- Conversaciones multi-turno con contexto largo (hasta 128k en el base, con la salvedad del adaptador a 4.096 tokens).
- Ejecución en hardware Tenstorrent Tensix mediante ttnn (bfloat4_b/bfloat8_b).
- No se documenta soporte de tool calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Inferencia en NPUs Tenstorrent: desplegar Phi-4-mini en aceleradores Tensix sin GPU NVIDIA, usando el empaquetado BFP4 y ttnn para cargar matrices directamente en DRAM del dispositivo.
- Asistente técnico en inglés: chatbot de soporte para documentación de software, aprovechando la ventana de contexto del base para incluir manuales extensos en el prompt.
- Generación de código en entornos con hardware Tenstorrent: autocompletado y explicación de fragmentos en pipelines internos donde el coste energético de una GPU es prohibitivo.
- Prototipado de aplicaciones de razonamiento: tareas de matemáticas y lógica de nivel medio con un modelo de 4,4B que cabe en 3,4 GB empaquetado.
- Evaluación de cuantización BFP4: usar el modelo como referencia para medir la degradación de calidad (KL 0,0503) frente a BF16 en cargas reales.
- Educación e investigación: estudiar el impacto de block floating point en modelos de tamaño medio, comparando con Q4_K_M y otras cuantizaciones.
- Despliegue en edge con Tenstorrent: escenarios de baja latencia donde el modelo se ejecuta íntegramente en la NPU y se evita el coste de transferencia a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la divergencia KL frente a BF16:

| Metrica | Valor |
|---|---|
| KL medio vs BF16 (bfp4) | 0,0502733368136 |
| KL medio vs BF16 (Q4_K_M emparejado) | 0,067000 |
| Posiciones evaluadas | 16.312 (16 secuencias, referencia inglés/coreano) |
| Tamano empaquetado | 3,444 GB |

## Requisitos de hardware

- VRAM/DRAM estimada: 3,444 GB empaquetado en formato bfp4; en bf16 el modelo base ronda los 8,9 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (tt-metal/ttnn), no GPUs convencionales para el formato BFP4.
- GPU consumer: no aplica para BFP4; el modelo base Phi-4-mini-instruct sí puede ejecutarse en GPUs consumer con cuantizaciones GGUF (por ejemplo, RTX 3060 12 GB o superiores) mediante llama.cpp u Ollama.
- Despliegue: Transformers 5.23.0 con el adaptador `phi3_longrope_generation`; ttnn para Tensix; scripts `pack_tensix.py` y `verify_grid.py` del repo tensix-bfp-gptq.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 | 4,45B | 128k (base) | MIT | Tenstorrent Tensix | Cuantización BFP4, KL 0,0503 |
| microsoft/Phi-4-mini-instruct | 4,45B | 128k | MIT | GPU/CPU | Modelo base en BF16 |
| Q4_K_M de Phi-4-mini (referencia) | 4,45B | 128k | MIT | GPU/CPU (llama.cpp) | KL 0,0670, peor que BFP4 |
| Phi-3-mini-instruct | 3,8B | 128k | MIT | GPU/CPU | Generación anterior, menor calidad |

## Limitaciones y advertencias

- Solo soporta inglés de forma oficial; el rendimiento en castellano no está garantizado.
- El adaptador reconstruye el prefijo al superar 4.096 tokens: omitirlo puede degradar la generación con caché larga.
- Requiere Transformers 5.23.0 y el stack ttnn; no es un modelo plug-and-play en GPUs convencionales en su formato BFP4.
- Riesgo de alucinación inherente a modelos de 4,4B en tareas de conocimiento factual.
- La cuantización BFP4 introduce pérdida de calidad (KL 0,0503), aceptable pero no nula.
- Licencia MIT en pesos y Apache 2.0 en código: permite uso comercial, pero conviene revisar `NOTICE` por cambios documentados.
- No se documentan capacidades de tool calling, agentes, visión ni audio en esta versión.
- El modelo fue renombrado el 2026-11-27; enlaces antiguos pueden apuntar a rutas obsoletas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
