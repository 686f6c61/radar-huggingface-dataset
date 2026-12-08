# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y los pesos del original, pero sustituye las matrices de las capas MLP y de atención por formatos de coma flotante por bloques (block floating point) nativos del hardware Tensix: bfloat8_b en esta variante BFP8 y bfloat4_b en la variante BFP4, que se distribuye en el mismo repositorio bajo la carpeta `bfp4/`.

El modelo base Spark-X2.6-4B es un transformer de 4.447.623.680 parámetros orientado a tareas de agente en dispositivo (on-device agents), según indica el título de la cita del equipo SparkLLM. Soporta inglés y chino, y su licencia es Apache 2.0. La relevancia de esta ficha radica en que es una de las pocas publicaciones que empaqueta pesos en formatos BFP nativos para aceleradores Tenstorrent, un paso necesario para ejecutar modelos de lenguaje en NPU sin pasar por GPUs convencionales.

La cuantización se realizó con la herramienta tensix-bfp-gptq de Xylolabs, que aplica GPTQ y convierte los pesos al formato de bloque que entiende el hardware. El resultado es un repositorio de 16,4 GB que contiene dos carpetas independientes (bfp4 y bfp8), cada una con sus propios scripts de empaquetado y verificación para tt-metal y ttnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base XHToken/Spark-X2.6-4B); pesos cuantizados a block floating point para Tensix |
| Parametros totales | 4.447.623.680 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP y atención, resto bf16) y BFP8 (bfloat8_b en MLP y atención, resto bf16); GPTQ como método de cuantización |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con metadatos JSON de formato por capa (`quant4.json`, `model.safetensors.index.json`); empaquetado adicional para tt-metal/ttnn |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 4.447 millones de parámetros. La model card del repositorio cuantizado no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base XHToken/Spark-X2.6-4B, que no se incluye en la información proporcionada. Sí se documenta que el código de modelado (`configuration_spark.py`, `modeling_spark.py`) proviene del modelo base y requiere `trust_remote_code=True`, y que está pensado para transformers 4.57.1 (con dos parches necesarios para transformers 5.x: `_tied_weights_keys` como mapa y las llamadas a `create_causal_mask`/`create_sliding_window_causal_mask` con `inputs_embeds`).

La innovación técnica de esta publicación es la cuantización para Tensix. Las 36 matrices fusionadas `q_k_v_proj` se almacenan en el orden de filas del modelo base y se permutan antes del empaquetado: los pares rotatorios adyacentes en las capas sliding se reordenan, y en cada cuarta capa de atención completa se aplica primero el layout de rotación parcial; las filas v no se tocan. La permutación es reversible y está publicada en `bfp4/spark_layout.py`. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en tensores ttnn y verificar el round-trip contra los valores originales.

## Capacidades

- Generación de texto en inglés y chino.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y tareas de agente en dispositivo, según la orientación declarada del modelo base (título de la cita: "Advancing the Frontier of On-Device Agents for Real-World Tasks").
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Ejecución también en GPU/CPU a través de transformers con `trust_remote_code=True`, usando los pesos de las carpetas bfp4 o bfp8.
- Soporte de tool calling, function calling, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal del repositorio es ejecutar el modelo en NPU Wormhole o Blackhole usando los pesos BFP8 o BFP4 y los scripts de empaquetado incluidos, lo que permite inferencia de un modelo de 4.400 millones de parámetros sin GPU.
- Prototipado de agentes en dispositivo: el modelo base está orientado a tareas de agente; con la variante BFP4 (2,798 GB empaquetados) se puede integrar en un flujo de agente sobre hardware de bajo consumo.
- Evaluación de cuantización BFP: investigadores que comparan la degradación de BFP4 frente a BFP8 pueden usar las métricas KL publicadas (0,06221 y 0,00091 respectivamente) como referencia y reproducir el cálculo con los scripts del repositorio.
- Generación de texto bilingüe inglés-chino: el modelo declara soporte para ambos idiomas, útil para asistentes o herramientas internas en entornos con documentación en chino e inglés.
- Servicio de chat con plantilla de conversación: la model card incluye un ejemplo funcional con `apply_chat_template` y `generate`, adecuado para montar un endpoint de chat básico sobre transformers.
- Investigación en formatos de bloque: el par de carpetas bfp4/bfp8 y la permutación reversible de las matrices q_k_v_proj sirven como material de estudio para quienes implementan kernels de atención en hardware con layout propio.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización (KL medio respecto a BF16), no benchmarks de tareas como MMLU o HumanEval.

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 2,798 | 0,06221 |
| Xylolabs BFP8 (`bfp8/`) | 4,685 | 0,00091 |

El KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio empaquetado ocupa 16,4 GB en total, con 2,798 GB para BFP4 y 4,685 GB para BFP8 en sus carpetas.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU consumer: no se documenta compatibilidad ni requisitos; el ejemplo de la model card usa `device_map="auto"` con transformers, pero no se especifican GPUs concretas.
- Opciones de despliegue: transformers (4.57.1, con parches para 5.x) con `trust_remote_code=True`; tt-metal/ttnn para Tensix con `pack_tensix.py` y `verify_grid.py`; vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 (este) | 4.447.623.680 | no disponible | Apache 2.0 | safetensors BFP8/BFP4 para Tensix | Hugging Face, 194 descargas |
| XHToken/Spark-X2.6-4B (base) | 4.447.623.680 | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Versión BFP4 del mismo modelo | 4.447.623.680 | no disponible | Apache 2.0 | safetensors BFP4 para Tensix | Incluida en el mismo repositorio |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo bilingüe inglés-chino, el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos de este tamaño.
- La cuantización introduce degradación: el KL medio de BFP4 (0,06221) es notablemente mayor que el de BFP8 (0,00091), por lo que BFP4 debe validarse en la tarea concreta antes de usarlo en producción.
- El código de modelado requiere `trust_remote_code=True`; la propia model card recomienda leer `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlos.
- Compatibilidad limitada con transformers: el código apunta a la versión 4.57.1 y necesita dos cambios para funcionar en la rama 5.x.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero `NOTICE` del repositorio.
- El soporte de tool calling, agentes multi-paso o contexto largo no está confirmado en la información disponible, aunque el modelo base se oriente a agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Script de layout reversible: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- Comparativa completa de benchmarks: BENCHMARKS.md dentro del repositorio
- Licencia: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/LICENSE
