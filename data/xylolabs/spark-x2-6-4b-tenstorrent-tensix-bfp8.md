# Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8

## Resumen

Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs y optimizada específicamente para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base, desarrollado por el SparkLLM Team, se presenta en su model card como un modelo orientado a agentes en dispositivo ("on-device agents") para tareas del mundo real, con 4B parámetros en el nombre y una variante de 1,7B citada en la referencia bibliográfica.

La aportación de esta publicación no es un nuevo modelo entrenado, sino un proceso de cuantización de punto flotante por bloques (block floating point, BFP) aplicado a las matrices de atención y MLP, con formatos bfloat8_b y bfloat4_b propios del stack tt-metal/ttnn de Tenstorrent. Se distribuyen dos carpetas (bfp4 y bfp8) con distintos compromisos entre tamaño y fidelidad numérica, medidas mediante divergencia KL frente al modelo en BF16.

Es relevante para desarrolladores que trabajen con hardware Tenstorrent y necesiten desplegar un modelo conversacional de tamaño medio en NPU con pesos ya empaquetados y verificados, evitando el trabajo de conversión manual al formato Tensix. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la información proporcionada); código de modelado `modeling_spark.py` con `trust_remote_code` |
| Parámetros totales | 4B según el nombre del modelo (recuento no verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona capas de atención deslizante y atención completa, sin especificar la ventana) |
| Tipos de cuantización | bfloat8_b (BFP8) y bfloat4_b (BFP4) en MLP y atención; resto en bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix vía ttnn; carpetas bfp8/ y bfp4/) |

## Arquitectura y entrenamiento

El modelo base es un transformer con atención híbrida: la model card describe capas de atención deslizante (sliding layers) y capas de atención completa cada cuatro capas, con un esquema de rotación parcial (partial-rotary) aplicado en las capas de atención completa. Las 36 matrices fusionadas `q_k_v_proj` se almacenan en el orden de filas del modelo base y se permutan antes del empaquetado para adaptarse al orden del dispositivo: pares rotatorios adyacentes en capas deslizantes y disposición partial-rotary en cada cuarta capa de atención completa, manteniendo las filas de valor (v) sin cambios. La permutación reversible está publicada en `bfp4/spark_layout.py`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización de Xylolabs aplica BFP4 o BFP8 a las matrices de MLP y atención, dejando el resto de pesos en bf16, y valida la fidelidad con divergencia KL sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El límite de KL medio aceptado es 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas en inglés y chino (idiomas declarados).
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante ttnn, con empaquetado nativo en formatos bfloat8_b y bfloat4_b.
- Carga en transformers 4.57.1 con `trust_remote_code=True`; la model card documenta dos ajustes necesarios para transformers 5.x (`_tied_weights_keys` como mapa y llamadas a `create_causal_mask`/`create_sliding_window_causal_mask` con `inputs_embeds`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la referencia bibliográfica del modelo base menciona "on-device agents", pero no se detallan capacidades concretas.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue conversacional en NPU Tenstorrent: cargar la carpeta bfp8 con ttnn y ejecutar inferencia en Wormhole o Blackhole para asistentes de texto con presupuesto de memoria ajustado, aprovechando que los pesos ya están empaquetados y verificados con `verify_grid.py`.
- Prototipado en hardware de bajo consumo: la variante bfp4 (2,798 GB empaquetados) permite probar el modelo en configuraciones con DRAM limitada, aceptando una KL media de 0,06221 frente a BF16.
- Evaluación de fidelidad de cuantización: usar las dos carpetas como referencia para medir el impacto de BFP4 frente a BFP8 en una tarea concreta, comparando la divergencia KL publicada con la observada en el dominio propio.
- Asistencia en inglés y chino: el modelo declara soporte para ambos idiomas, adecuado para tareas de generación y respuesta en esos mercados sin necesidad de modelos multilingües mayores.
- Integración en pipelines de transformers: al cargar con `AutoModelForCausalLM` y `trust_remote_code`, se puede insertar en flujos existentes de generación de texto que ya usen la librería, sustituyendo el backend por el empaquetado Tensix cuando el hardware lo permita.
- Investigación sobre formatos block floating point: el repositorio incluye `pack_tensix.py` y `verify_grid.py`, útiles para estudiar el round-trip de valores empaquetados y la permutación de matrices q/k en capas rotatorias.
- Despliegue en entornos con licencia permisiva: al ser Apache 2.0, se puede incorporar en productos comerciales internos sin obligaciones de copyleft, siempre que se conserven los avisos de `NOTICE`.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL media frente a BF16), no benchmarks de tareas:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | MLP y atención en bfloat4_b; resto bf16 | 2,798 | 0,06221 |
| Xylolabs BFP8 (`bfp8/`) | MLP y atención en bfloat8_b; resto bf16 | 4,685 | 0,00091 |

La KL se calcula sobre 16.288 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el tamaño del repositorio es de 16,4 GB y las carpetas empaquetadas ocupan 2,798 GB (bfp4) y 4,685 GB (bfp8), pero el recuento de parámetros no está verificado y no debe usarse para inferir VRAM.
- GPU recomendadas: el destino principal son NPU Tenstorrent Wormhole y Blackhole; para la carga en transformers se indica `device_map="auto"` y `dtype="bfloat16"`, sin GPUs concretas especificadas.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: ttnn/tt-metal para Tensix (con `pack_tensix.py` y `verify_grid.py`), y transformers 4.57.1 (o 5.x con los ajustes documentados) para carga estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Tenstorrent-Tensix-BFP8 (esta ficha) | 4B (no verificado) | no disponible | BFP8 y BFP4 para Tensix | Apache 2.0 | Hugging Face, 140 descargas |
| XHToken/Spark-X2.6-4B (base) | 4B (no verificado) | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas ni de especificaciones del modelo base que permitan una comparación cuantitativa con alternativas de tamaño similar.

## Limitaciones y advertencias

- El recuento de parámetros (4B) proviene del nombre del modelo y no está verificado; no se debe inferir VRAM ni tamaño de pesos a partir de él.
- La cuantización BFP4 introduce una divergencia KL media de 0,06221 frente a BF16, unas 68 veces mayor que la de BFP8 (0,00091); para tareas sensibles a la fidelidad numérica, usar la carpeta bfp8.
- El modelo solo declara inglés y chino; no hay soporte multilingüe documentado y el coreano solo aparece en el conjunto de evaluación de la cuantización, no como idioma soportado.
- La carga requiere `trust_remote_code=True` con código de modelado de terceros (`configuration_spark.py`, `modeling_spark.py`); la model card recomienda leer ambos ficheros antes de ejecutarlos.
- En transformers 5.x el código necesita dos modificaciones manuales (`_tied_weights_keys` como mapa y `inputs_embeds` en las funciones de máscara causal); sin ellas, la carga falla.
- El empaquetado para Tensix aplica una permutación de filas q/k que debe respetarse; usar los scripts incluidos y `spark_layout.py` para garantizar la reversibilidad.
- No se han publicado benchmarks de tareas, por lo que el rendimiento real en razonamiento, código o matemáticas es desconocido.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; aplican los del modelo base, sin datos específicos.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de permutación reversible: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/bfp4/spark_layout.py
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md (referenciado en la model card)
