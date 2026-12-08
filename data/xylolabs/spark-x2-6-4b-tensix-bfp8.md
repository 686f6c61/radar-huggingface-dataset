# Xylolabs/Spark-X2.6-4B-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tensix-BFP8 es una cuantización del modelo de lenguaje XHToken/Spark-X2.6-4B, publicada por Xylolabs, orientada específicamente a su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo base es un transformer causal de 4.447.623.680 parámetros (aproximadamente 4,45 mil millones), desarrollado por el equipo SparkLLM y presentado como un modelo orientado a agentes en dispositivo ("on-device agents") para tareas del mundo real. Esta versión concreta no es un modelo nuevo, sino un artefacto de despliegue: los pesos originales en bf16 se han cuantizado en formato de coma flotante por bloques (block floating point, BFP) para aprovechar las unidades de cómputo de las NPU Tensix.

La relevancia de esta ficha reside en que ilustra una tendencia creciente: la publicación de variantes de pesos optimizadas para hardware alternativo a las GPU de NVIDIA, en este caso las NPU de Tenstorrent. Xylolabs proporciona dos formatos, BFP4 y BFP8, cada uno en su propio directorio dentro del repositorio, junto con scripts de empaquetado y verificación para tt-metal/ttnn. El formato BFP8 es el que da nombre a este repositorio y el que se documenta con más detalle en la model card.

El modelo cubre únicamente inglés y chino, tiene licencia Apache 2.0 y un tamaño de repositorio de 16,4 GB (que incluye ambos formatos empaquetados y los artefactos auxiliares). No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks de capacidad en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (código propio `modeling_spark.py`, requiere `trust_remote_code=True`) |
| Parametros totales | 4.447.623.680 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) en MLP y atención; resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn; también cargables vía transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal con código de modelado propio (`configuration_spark.py`, `modeling_spark.py`), lo que obliga a cargarlo con `trust_remote_code=True`. La model card menciona detalles estructurales relevantes: 36 matrices fusionadas `q_k_v_proj`, capas con atención deslizante (sliding window) y capas de atención completa con rotary parcial ("partial-rotary layout"), aplicadas cada cuatro capas. También se referencia una función `create_sliding_window_causal_mask`, lo que confirma el uso de atención de ventana deslizante en parte de las capas. El código está pensado para transformers 4.57.1 y requiere dos ajustes para funcionar en transformers 5.x.

La cuantización aplicada por Xylolabs es de tipo block floating point (BFP), un formato nativo de las NPU Tensix que agrupa valores en bloques con un exponente compartido. Según la model card, se cuantizan las matrices de MLP y de atención a `bfloat8_b` (BFP8) o `bfloat4_b` (BFP4), dejando el resto de pesos en bf16. La calidad se mide con divergencia KL frente al modelo en BF16 sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat: BFP8 obtiene una KL media de 0,00091 y BFP4 de 0,06221. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat (`apply_chat_template`).
- Razonamiento de propósito general y respuesta a preguntas, según la orientación del modelo base a tareas de agente.
- Ejecución en dispositivo ("on-device") sobre NPU Tensix, incluyendo empaquetado de matrices en `ttnn.TILE_LAYOUT` con memoria DRAM.
- Carga estándar vía transformers con `trust_remote_code=True`, lo que permite usarlo también fuera de Tensix como modelo cuantizado en BFP.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: el modelo base se presenta como orientado a agentes, pero no se detallan mecanismos concretos.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal es ejecutar el modelo en NPU Wormhole o Blackhole usando tt-metal/ttnn, descargando la carpeta `bfp8/` y empaquetando las matrices con `pack_tensix.py`. Es adecuado porque los pesos ya están en el formato nativo `bfloat8_b`.
- Inferencia de bajo consumo en el borde: con 4,45 mil millones de parámetros y pesos BFP8 empaquetados en 4,685 GB, encaja en escenarios de dispositivo con memoria limitada donde no se quiere recurrir a GPU.
- Asistentes conversacionales en inglés y chino: el modelo soporta plantilla de chat y ambos idiomas, lo que permite construir asistentes multi-turno para esos mercados.
- Evaluación de cuantización BFP: investigadores que quieran medir el impacto de BFP4 frente a BFP8 pueden usar ambos directorios y el script `verify_grid.py` para comparar la fidelidad de reconstrucción.
- Integración en pipelines de transformers: al cargarse con `AutoModelForCausalLM`, puede incorporarse a flujos existentes de generación de texto sin reescribir el código de aplicación.
- Prototipado de agentes en dispositivo: el modelo base está orientado a tareas de agente, por lo que sirve para experimentar con flujos de decisión locales antes de escalar a modelos mayores.
- Verificación de portabilidad de hardware: sirve como referencia para equipos que evalúan migrar cargas de inferencia de GPU a NPU Tensix.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL frente a BF16), no benchmarks de capacidad como MMLU, HumanEval o GSM8K.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 2,798 | 0,06221 |
| BFP8 (`bfp8/`) | 4,685 | 0,00091 |

La KL se calcula sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es NPU Tensix; en memoria del dispositivo, BFP8 ocupa 4,685 GB empaquetados y BFP4 2,798 GB.
- GPU recomendadas: no se indican; el modelo está pensado para Tenstorrent Wormhole y Blackhole.
- ¿Cabe en GPU de consumo? No hay datos específicos; en teoría, 4,45 mil millones de parámetros en bf16 rondarían los 8,9 GB, lo que cabría en GPU con 12 GB o más, pero no se documenta ni se valida.
- Opciones de despliegue: tt-metal/ttnn (empaquetado con `pack_tensix.py` y verificación con `verify_grid.py`), tt-forge, y transformers 4.57.1 (con ajustes para 5.x).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino de hardware |
|---|---|---|---|---|
| Spark-X2.6-4B-Tensix-BFP8 | 4,45 B | no disponible | Apache 2.0 | NPU Tenstorrent Tensix |
| XHToken/Spark-X2.6-4B (base) | 4,45 B | no disponible | Apache 2.0 | GPU/CPU genérico |
| Alternativas de ~4 B en formato GGUF | no disponible | no disponible | variable | CPU/GPU |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantización BFP4 introduce una divergencia KL media de 0,06221, unas 68 veces mayor que BFP8; para producción se recomienda BFP8 salvo que el ahorro de memoria sea crítico.
- El código de modelado es propio y requiere `trust_remote_code=True`; la propia model card advierte de leer `configuration_spark.py` y `modeling_spark.py` antes de ejecutarlos.
- El código apunta a transformers 4.57.1; en transformers 5.x requiere dos modificaciones documentadas (`_tied_weights_keys` como mapa y `create_causal_mask` con `inputs_embeds`).
- No se dispone de información sobre sesgos, tasa de alucinación ni evaluación de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos por Xylolabs.
- El rendimiento en Tensix depende del empaquetado correcto de las 36 matrices `q_k_v_proj`, con permutación de filas q y k; un empaquetado incorrecto degrada la salida sin aviso evidente.
- No hay datos de benchmarks de capacidad, por lo que no se puede comparar su calidad con modelos de tamaño similar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de layout: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/bfp4/spark_layout.py
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio
- Licencia: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tensix-BFP8/blob/main/LICENSE
