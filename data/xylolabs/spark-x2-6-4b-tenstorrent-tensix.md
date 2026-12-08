# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix es una versión cuantizada del modelo XHToken/Spark-X2.6-4B, publicada por Xylolabs, específicamente empaquetada para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo base es un transformer de 4B parámetros desarrollado por el equipo SparkLLM, orientado a tareas de agente en dispositivo y generación de texto en inglés y chino. La contribución de Xylolabs no es un nuevo modelo entrenado, sino una conversión de pesos a formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) compatibles con el stack tt-metal/ttnn de Tenstorrent.

El repositorio incluye dos carpetas de cuantización independientes: una en BFP4 (2,798 GB empaquetados, KL medio de 0,06221 respecto a BF16) y otra en BFP8 (4,685 GB, KL medio de 0,00091). Las matrices de MLP y atención se almacenan en el formato de bloque correspondiente mientras el resto de pesos permanece en bf16. La licencia es Apache 2.0, heredada del modelo base, y el código de empaquetado y verificación se distribuye bajo la misma licencia.

La relevancia de esta ficha radica en que permite desplegar un modelo de 4B en hardware de Tenstorrent con un consumo de memoria muy reducido, sin necesidad de GPUs convencionales. El contexto, la arquitectura exacta y los detalles de entrenamiento del modelo base no están documentados en la información disponible, por lo que se indican como no disponibles en las secciones correspondientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; código `modeling_spark.py` del modelo base) |
| Parámetros totales | 4B (según nombre del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) para MLP y atención; resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix), código Python de carga con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B es un transformer de 4B parámetros cuya arquitectura interna no se detalla en la información proporcionada. El código de modelado (`configuration_spark.py`, `modeling_spark.py`) se distribuye junto con los pesos y requiere `trust_remote_code=True`; está escrito para transformers 4.57.1 y, en transformers 5.x, necesita dos ajustes: `_tied_weights_keys` como mapa y las llamadas a `create_causal_mask` y `create_sliding_window_causal_mask` con `inputs_embeds`. Los detalles sobre datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles.

La innovación técnica de esta publicación es el proceso de cuantización de Xylolabs: las matrices de MLP y atención se convierten a formatos de bloque bfloat4_b o bfloat8_b, mientras el resto de pesos se mantiene en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo. Las 36 matrices fusionadas `q_k_v_proj` se almacenan en el orden de filas del modelo base y sus filas q y k se permutan al orden del dispositivo antes del empaquetado (pares rotatorios adyacentes en capas deslizantes, con el diseño rotatorio parcial aplicado primero en cada cuarta capa de atención completa); la permutación reversible está en `bfp4/spark_layout.py`. La calidad de la cuantización se mide con KL medio sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en plantilla simple y de chat, con un límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto en inglés y chino.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Ejecución sobre aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga en transformers con `trust_remote_code=True` y `dtype="bfloat16"`.
- Soporte de cuantización BFP4 y BFP8 con verificación de fidelidad frente a BF16.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado específicamente para NPUs Wormhole y Blackhole, por lo que es adecuado para entornos que ya operan con tt-metal y quieren ejecutar un modelo de 4B sin GPUs convencionales.
- Inferencia de bajo consumo en BFP4: con 2,798 GB empaquetados, permite ejecutar generación de texto en dispositivos con memoria limitada dentro del ecosistema Tensix.
- Prototipado de agentes en dispositivo: el modelo base está orientado a tareas de agente en dispositivo según su título, y la versión cuantizada facilita su integración en flujos locales de conversación.
- Verificación de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar la fidelidad de los pesos empaquetados frente a la referencia, útil en pipelines de control de calidad de modelos cuantizados.
- Aplicaciones bilingües inglés-chino: adecuado para tareas de generación de texto y chat en esos dos idiomas.
- Investigación en cuantización de bloque: el repositorio sirve como referencia para estudiar el impacto de BFP4 y BFP8 en la calidad de un modelo de 4B, con métricas KL publicadas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL medio respecto a BF16), no benchmarks de tareas:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | MLP y atención en bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| Xylolabs BFP8 (`bfp8/`) | MLP y atención en bfloat8_b; resto bf16 | 4,685 | 0,00091 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: aproximadamente 2,8 GB para la carpeta BFP4 y 4,7 GB para la BFP8 (tamaños empaquetados).
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix (Wormhole, Blackhole).
- No está pensado para GPUs de consumo convencionales; la carga en transformers es posible pero el empaquetado está orientado a tt-metal/ttnn.
- Opciones de despliegue: ttnn (`ttnn.as_tensor`, `ttnn.open_device`), tt-metal, tt-forge; carga en transformers 4.57.1 con `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix | 4B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| XHToken/Spark-X2.6-4B (base) | 4B | no disponible | bf16 | Apache 2.0 | GPUs convencionales |
| Alternativas de 4B en BFP para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la misma categoría (4B cuantizados para Tensix) en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo base no documenta sesgos conocidos en la información disponible; se recomienda evaluar sesgos antes de uso en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La cuantización BFP4 introduce una degradación medible (KL medio de 0,06221 frente a BF16); para aplicaciones sensibles a la fidelidad se recomienda la carpeta BFP8 (KL de 0,00091).
- El código de modelado requiere `trust_remote_code=True`; es necesario revisar `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlo.
- Incompatibilidades conocidas con transformers 5.x que requieren parches manuales.
- El empaquetado está atado al hardware Tensix; no es portable a GPUs sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y los avisos del archivo `NOTICE`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio)
- Script de permutación: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
