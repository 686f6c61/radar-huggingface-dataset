# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo multimodal GLM-4.6V-Flash de zai-org, adaptada específicamente para su ejecución sobre aceleradores NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos ya empaquetados en formatos de bloque de coma flotante (block floating point) propios del hardware: bfloat4_b y bfloat8_b. El modelo base es un transformer multimodal de tipo image-text-to-text con aproximadamente 10.290 millones de parámetros totales (según los safetensors del repositorio), orientado a tareas de razonamiento visual y conversación sobre imágenes.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que lleva un modelo visual de gran tamaño a un stack de hardware no convencional (Tenstorrent, vía tt-metal/ttnn/tt-forge), manteniendo la licencia MIT del modelo original. El repositorio ocupa 20,6 GB y los pesos cuantizados empaquetados en `bfp4/` suman 9,317 GB, con una divergencia media de KL de 0,023789 frente a BF16, medida sobre 16.248 posiciones de texto en inglés y coreano.

El modelo está pensado para desarrolladores que ya trabajan con el SDK de Tenstorrent o que quieren evaluar la viabilidad de servir modelos multimodales en NPUs Tensix en lugar de GPUs. La model card documenta el proceso de empaquetado, la permutación de las matrices q_proj/k_proj para TT-NN y scripts de verificación, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modelo base GLM-4.6V-Flash |
| Parametros totales | 10.292.777.472 (10,29 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (atención y down_proj del MLP), bfloat8_b (gate y up_proj del MLP), bf16 para el resto; también disponible Q4_K_M en llama.cpp como referencia |
| Idiomas soportados | zh (chino), en (inglés) |
| Licencia | MIT (pesos); scripts `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetables a tt-metal/ttnn |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un transformer multimodal que procesa entradas de imagen y texto y genera texto, según la etiqueta de pipeline image-text-to-text y la referencia al paper arXiv:2507.01006 (V Team et al., "GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning"). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aquí.

La innovación técnica de esta publicación es la cuantización con formatos de bloque de coma flotante para Tensix: atención y `down_proj` del MLP en bfloat4_b, `gate` y `up_proj` en bfloat8_b, y el resto en bf16. El empaquetado se realiza mediante el repositorio `tensix-bfp-gptq` y scripts incluidos (`pack_tensix.py`, `verify_grid.py`). La model card especifica una permutación concreta de las 80 matrices `self_attn.q_proj` y `self_attn.k_proj`: para cada cabeza de 128 filas, los slots 0-31 toman las filas pares 0, 2, ..., 62; los slots 32-63 toman las filas 64-95; los slots 64-95 toman las filas impares 1, 3, ..., 63; y los slots 96-127 toman las filas 96-127. Cualquier implementación debe colocar sus pares rotatorios de forma consistente con ese layout.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes (pipeline image-text-to-text).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de entradas de imagen junto con texto, con salida en lenguaje natural.
- Soporte de los idiomas chino e inglés según la model card.
- Ejecución sobre NPUs Tensix de Tenstorrent mediante tt-metal/ttnn/tt-forge.
- Compatibilidad con el ecosistema Transformers (`AutoModelForImageTextToText`, `AutoTokenizer`).
- Capacidades de tool calling, agentes, thinking mode o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: servir un modelo image-text-to-text de ~10,3 mil millones de parámetros sobre NPUs Tensix, aprovechando los formatos bfloat4_b/bfloat8_b para reducir el peso a 9,317 GB empaquetados frente a 18,80 GB en BF16.
- Descripción y análisis de imágenes en pipelines internos: el modelo acepta pares imagen-texto y genera respuestas en inglés o chino, adecuado para tareas de captioning y respuesta a preguntas visuales en entornos con hardware no GPU.
- Evaluación de cuantización en producción: comparar la calidad de bfloat4_b frente a BF16 y Q4_K_M usando la métrica de KL publicada (0,023789 frente a 0,024092 de Q4_K_M) para decidir el formato de despliegue.
- Prototipado en investigación de NPUs: usar los scripts `pack_tensix.py` y `verify_grid.py` para validar el empaquetado de matrices y la permutación de q_proj/k_proj antes de integrar el modelo en un runtime TT-NN.
- Asistentes conversacionales bilingües (chino/inglés) con soporte de imágenes, desplegados sobre infraestructura Tenstorrent existente en el centro de datos.
- Reproducibilidad y auditoría: el repositorio incluye `NOTICE` con la revisión de origen y los cambios, lo que facilita trazar la procedencia de los pesos cuantizados en entornos regulados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (bfloat4_b + bfloat8_b) | 9,317 | 0,023789 |
| BF16 (modelo base) | 18,80 | 0 |
| Q4_K_M (llama.cpp) | 6,157 | 0,024092 |

La KL se calcula sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/peso: los pesos empaquetados en `bfp4/` ocupan 9,317 GB, frente a 18,80 GB en BF16 y 6,157 GB en Q4_K_M.
- Hardware objetivo: NPUs Tensix de Tenstorrent mediante tt-metal/ttnn/tt-forge; el modelo está cuantizado específicamente para ese stack, no para GPU convencional.
- GPU de consumo: no aplicable como destino principal; la ejecución documentada es sobre Tensix. Para GPU habría que usar el modelo base o la variante Q4_K_M con llama.cpp.
- Despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"` para carga; empaquetado a TT-NN con `ttnn.as_tensor` en `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (este) | 10,29 mil millones | no disponible | MIT | Hugging Face, 172 descargas | Cuantizado para Tensix, 9,317 GB |
| zai-org/GLM-4.6V-Flash (base) | 10,29 mil millones | no disponible | MIT | Hugging Face | Pesos BF16, 18,80 GB |
| GLM-4.6V-Flash Q4_K_M (llama.cpp) | 10,29 mil millones | no disponible | MIT | Derivado del base | 6,157 GB, KL 0,024092 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de la misma categoría; la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- El modelo está cuantizado para Tensix; no es directamente ejecutable en GPU convencional sin usar el modelo base o la variante Q4_K_M.
- Idiomas soportados limitados a chino e inglés según la model card; el resto de idiomas no está garantizado.
- La cuantización introduce degradación: KL media de 0,023789 frente a BF16, ligeramente mejor que Q4_K_M (0,024092), pero no nula.
- La permutación de q_proj/k_proj es obligatoria para el empaquetado TT-NN; una implementación que no respete el layout producirá resultados incorrectos.
- No se han publicado datos de sesgos, alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia MIT permite uso comercial, pero conviene revisar el `NOTICE` para conocer la revisión de origen y los cambios aplicados.
- El repositorio tiene 0 likes y 172 descargas, lo que indica adopción temprana y poca validación comunitaria.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia: arXiv:2507.01006 (V Team et al., "GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning")
- Licencia: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix/blob/main/LICENSE
