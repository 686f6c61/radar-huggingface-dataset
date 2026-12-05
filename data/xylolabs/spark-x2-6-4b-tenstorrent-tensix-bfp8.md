# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors con pesos empaquetados en block floating point (bfloat8_b y bfloat4_b), formatos nativos del stack tt-metal/ttnn de Tenstorrent.

El modelo base pertenece a la familia Spark-X2.6, desarrollada por el SparkLLM Team y orientada a agentes on-device para tareas del mundo real. Con 4.447.623.680 parámetros, se posiciona en la gama de modelos compactos de 4B, adecuado para despliegue en hardware de borde y aceleradores especializados. Soporta inglés y chino, y su pipeline es text-generation.

La relevancia de esta ficha concreta reside en que es una de las pocas publicaciones que ofrece pesos cuantizados listos para NPU Tensix, con métricas de degradación (KL divergence) frente a BF16 y frente a la referencia Q4_K_M de llama.cpp. Esto facilita la evaluación de modelos en aceleradores no-GPU y permite comparar la fidelidad de la cuantización BFP frente a esquemas tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.447.623.680 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4), BF16, Q4_K_M (referencia llama.cpp) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo de lenguaje causal para generación de texto, con código propio (`configuration_spark.py`, `modeling_spark.py`) que requiere `trust_remote_code=True`. El modelo base se cita como "Spark-X2.6-4B&1.7B: Advancing the Frontier of On-Device Agents for Real-World Tasks", lo que sugiere un enfoque en agentes on-device, pero no se proporcionan detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

La innovación técnica destacable de esta publicación es la cuantización en block floating point para Tensix: las matrices MLP y de atención se almacenan en bfloat4_b o bfloat8_b, mientras el resto permanece en bf16. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en la NPU, y una permutación reversible de las filas q y k en las 36 matrices fusionadas `q_k_v_proj` (pares rotatorios adyacentes en capas sliding, con layout parcial-rotatorio en cada cuarta capa de atención completa) para adaptarlas al orden del dispositivo.

## Capacidades

- Generación de texto en inglés y chino.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- Compatibilidad con transformers 4.57.1 (y 5.x con dos ajustes documentados).
- Cuantización seleccionable por carpeta: bfp4 (2.798 GB empaquetados) o bfp8 (4.685 GB empaquetados).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado para NPU Tensix, por lo que se usaría en servidores o estaciones con Wormhole o Blackhole para inferencia de texto sin GPU, aprovechando los formatos bfloat8_b/bfloat4_b nativos.
- Evaluación de fidelidad de cuantización BFP: investigadores pueden comparar la divergencia KL de BFP4 (0.06221) y BFP8 (0.00091) frente a BF16 y Q4_K_M (0.06088) para decidir el compromiso tamaño/calidad en sus pipelines.
- Generación de texto en inglés y chino: el modelo soporta ambos idiomas, adecuado para asistentes bilingües o tareas de traducción y resumen en esos idiomas.
- Prototipado de agentes on-device: dado el enfoque del modelo base en agentes para tareas reales, puede usarse como núcleo de generación en flujos de agente locales sobre hardware Tensix.
- Integración en pipelines con transformers: mediante `AutoModelForCausalLM` y `trust_remote_code=True`, se puede incorporar en scripts existentes de generación de texto con `device_map="auto"`.
- Verificación de empaquetado en hardware: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la conversión de pesos y el round-trip en la NPU antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí proporciona métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP y atención bfloat4_b; resto bf16) | 2.798 | 0.06221 |
| bfp8 (MLP y atención bfloat8_b; resto bf16) | 4.685 | 0.00091 |
| BF16 (base) | 8.22 | 0 |
| Q4_K_M (llama.cpp) | 2.600 | 0.06088 |

La KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- Inferencia en NPU Tensix: requiere hardware Tenstorrent Wormhole o Blackhole con el stack tt-metal/ttnn.
- VRAM/RAM estimada: bfp4 ~2.798 GB empaquetados; bfp8 ~4.685 GB empaquetados; BF16 ~8.22 GB; Q4_K_M ~2.600 GB.
- GPU: no se especifican GPU recomendadas; el modelo está orientado a NPU Tensix. La carga en transformers con `device_map="auto"` es posible pero no es el objetivo de esta publicación.
- Consumer GPU: no se documenta soporte específico; por tamaño, un modelo de 4B en bfp4/bfp8 podría caber en GPUs de consumo, pero no hay datos de rendimiento en ese hardware.
- Despliegue: tt-metal/ttnn (principal), transformers 4.57.1 con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 (este) | 4.447.623.680 | no disponible | Apache 2.0 | Hugging Face, formato Tensix | Cuantizado BFP8/BFP4 para NPU |
| XHToken/Spark-X2.6-4B (base) | 4.447.623.680 | no disponible | Apache 2.0 | Hugging Face | Pesos BF16 originales |
| Q4_K_M (llama.cpp) del mismo base | 4.447.623.680 | no disponible | Apache 2.0 (heredada) | Referencia de cuantización | Usado como baseline de KL |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- No hay datos publicados de benchmarks de tareas, por lo que el rendimiento real en razonamiento, código o matemáticas es desconocido.
- La cuantización BFP4 introduce una degradación notable (KL media 0.06221, similar a Q4_K_M con 0.06088); BFP8 es mucho más fiel (0.00091).
- El modelo requiere `trust_remote_code=True` y código propio (`configuration_spark.py`, `modeling_spark.py`); la model card recomienda leer ambos archivos antes de ejecutarlos.
- En transformers 5.x el código necesita dos cambios manuales (`_tied_weights_keys` como mapa y `create_causal_mask`/`create_sliding_window_causal_mask` con `inputs_embeds`).
- El empaquetado para Tensix implica una permutación de filas q y k en las 36 matrices `q_k_v_proj`; usar los scripts proporcionados para evitar errores.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de lenguaje de esta escala.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Permutación de layout: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- Licencia: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/LICENSE
