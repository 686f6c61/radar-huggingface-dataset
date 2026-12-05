# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tensix-BFP8 es una cuantización del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos a formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: `bfloat8_b` y `bfloat4_b`. El repositorio contiene ambos formatos en carpetas independientes (`bfp8/` y `bfp4/`), con el resto de tensores en bf16.

El modelo base es un transformer de 4.447.623.680 parámetros (aproximadamente 4,4 mil millones) con capacidades de agente en dispositivo, según la cita del equipo SparkLLM ("On-Device Agents for Real-World Tasks"). Soporta inglés y chino, y se distribuye bajo licencia Apache 2.0. La relevancia de esta ficha radica en que es una de las pocas conversiones públicas de pesos pensadas para el stack `tt-metal`/`ttnn` de Tenstorrent, un ecosistema de NPUs alternativo a GPU que gana tracción en despliegues de borde.

La cuantización BFP8 preserva la calidad del bf16 con una divergencia KL media muy baja (0,00091), mientras que BFP4 reduce el tamaño a 2,798 GB a costa de una KL de 0,06221, comparable a Q4_K_M de llama.cpp (0,06088). El repo pesa 16,4 GB porque incluye ambos formatos y los ficheros auxiliares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la información proporcionada) |
| Parámetros totales | 4.447.623.680 |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat8_b (BFP8), bfloat4_b (BFP4); resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py`, `verify_grid.py`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base (número de capas, dimensiones, tipo de atención). La model card sí menciona 36 matrices fusionadas `q_k_v_proj`, lo que indica que el modelo usa proyecciones QKV fusionadas en al menos 36 capas. También se mencionan capas de atención deslizante ("sliding layers") y capas de atención completa ("full-attention layers") cada cuatro capas, con un layout de rotación parcial (partial-rotary) aplicado primero en las capas de atención completa. Esto sugiere una arquitectura híbrida con ventana de atención deslizante, similar a patrones usados en modelos como Gemma 2 o Mistral, aunque no se confirma en la información disponible.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La model card solo indica que el modelo base es XHToken/Spark-X2.6-4B y que la conversión a Tensix fue realizada por Xylolabs mediante su herramienta `tensix-bfp-gptq` (repo público en GitHub). La innovación técnica principal de esta ficha es el propio proceso de cuantización BFP: se empaquetan las matrices en formatos nativos de Tensix (`ttnn.bfloat8_b`, `ttnn.bfloat4_b`) con layout `TILE_LAYOUT` y memoria DRAM, y se aplica una permutación reversible de las filas q y k para alinear los pares rotatorios con el orden del dispositivo.

## Capacidades

- Generación de texto en inglés y chino.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades de agente en dispositivo, según la cita del equipo SparkLLM ("On-Device Agents for Real-World Tasks").
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `ttnn`.
- Carga en transformers con `trust_remote_code=True` (código del modelo base: `configuration_spark.py`, `modeling_spark.py`).
- Compatibilidad con transformers 4.57.1; en 5.x requiere dos ajustes documentados (`_tied_weights_keys` como mapa y `create_causal_mask` con `inputs_embeds`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en dispositivos de borde con NPU Tenstorrent Wormhole o Blackhole: el formato BFP8 permite cargar el modelo en memoria DRAM del acelerador con un tamaño empaquetado de 4,685 GB, adecuado para estaciones de trabajo o servidores de borde con estas tarjetas.
- Asistentes conversacionales en inglés y chino: el modelo soporta plantilla de chat y generación multi-turno, por lo que puede usarse como backend de un chatbot bilingüe en entornos con hardware Tensix.
- Agentes en dispositivo: la cita del modelo base apunta a tareas de agente del mundo real; con 4,4B de parámetros y cuantización BFP4 (2,798 GB) puede ejecutarse en un solo chip Tensix para tareas de automatización local.
- Evaluación de calidad de cuantización: investigadores pueden comparar BFP8 (KL 0,00091) y BFP4 (KL 0,06221) frente a Q4_K_M (KL 0,06088) usando los scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repo.
- Prototipado de pipelines `tt-metal`/`ttnn`: el código de ejemplo de la model card permite empaquetar una matriz (`model.layers.0.mlp.down_proj.weight`) y verificar el round-trip, útil para validar integraciones antes de desplegar el modelo completo.
- Generación de texto en producción con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de atribución más allá de las habituales, siempre que se respete el NOTICE con los cambios de Xylolabs.
- Investigación en cuantización block floating point: el repo documenta la permutación reversible de filas q/k (`bfp4/spark_layout.py`), lo que facilita reproducir y extender el método a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de divergencia KL frente a bf16:

| Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 2,798 | 0,06221 |
| bfp8 | 4,685 | 0,00091 |
| BF16 (base) | 8,22 | 0 |
| Q4_K_M (llama.cpp) | 2,600 | 0,06088 |

La KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es memoria DRAM de NPUs Tensix. El tamaño empaquetado es de 4,685 GB (BFP8) y 2,798 GB (BFP4).
- GPU recomendadas: no disponible; el modelo está pensado para Tenstorrent Wormhole y Blackhole. La carga en transformers con `device_map="auto"` sugiere que también puede ejecutarse en GPU convencionales, pero no se especifican requisitos.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible. Por tamaño (4,4B parámetros, 8,22 GB en bf16) cabría teóricamente en GPUs con 12-16 GB de VRAM en bf16, y en 8 GB con cuantización, pero no se documenta.
- Opciones de despliegue: `ttnn` (Tenstorrent), transformers con `trust_remote_code=True`; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Destino hardware | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tensix-BFP8 (esta ficha) | 4,4B | no disponible | Apache 2.0 | Tenstorrent Tensix | Cuantización BFP8/BFP4, KL 0,00091 / 0,06221 |
| XHToken/Spark-X2.6-4B (base) | 4,4B | no disponible | Apache 2.0 | GPU/CPU genérico | Pesos bf16, 8,22 GB |
| Q4_K_M (llama.cpp, referencia) | 4,4B | no disponible | Apache 2.0 | CPU/GPU | KL 0,06088, 2,600 GB |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento frente a modelos de tamaño similar (por ejemplo, Llama 3.2 3B, Qwen2.5 3B o Gemma 2 2B), por lo que la comparativa se limita a métricas de cuantización y despliegue.

## Limitaciones y advertencias

- El modelo solo soporta inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- La información sobre sesgos, alucinación y comportamiento en producción del modelo base no está disponible en la model card proporcionada.
- La longitud de contexto no está documentada; no se debe asumir una ventana concreta sin consultar el repo del modelo base.
- La cuantización BFP4 introduce una divergencia KL de 0,06221, similar a Q4_K_M; puede degradar tareas sensibles a precisión (matemáticas, código) frente a BFP8.
- El código del modelo (`configuration_spark.py`, `modeling_spark.py`) se carga con `trust_remote_code=True`; la propia model card recomienda leer ambos ficheros antes de ejecutarlos.
- En transformers 5.x el código requiere dos modificaciones documentadas; sin ellas no carga correctamente.
- La permutación de filas q/k en las 36 matrices `q_k_v_proj` es específica del layout del dispositivo Tensix; usar los pesos sin aplicar la permutación producirá resultados incorrectos.
- Aunque la licencia es Apache 2.0, el fichero NOTICE lista los cambios realizados por Xylolabs y debe conservarse en redistribuciones.
- El repo pesa 16,4 GB porque incluye ambos formatos; descargar solo la carpeta necesaria (`bfp8/*` o `bfp4/*`) para ahorrar espacio.
- No hay datos publicados de latencia ni throughput en Tensix, por lo que no se puede garantizar un SLA de producción sin medición previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Script de layout reversible: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/bfp4/spark_layout.py
- Licencia: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/LICENSE
