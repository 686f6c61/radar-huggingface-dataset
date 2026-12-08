# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una versión cuantizada del modelo multimodal GLM-4.6V-Flash de Z.ai (zai-org), adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs). El trabajo lo firma Xylolabs, que aplica su propia técnica de cuantización de punto flotante por bloques (block floating point, BFP) combinada con GPTQ para reducir el peso del modelo original manteniendo una fidelidad numérica alta respecto a BF16. El resultado es un checkpoint de aproximadamente 10.290 millones de parámetros con un tamaño empaquetado de 9,3 GB, frente a los ~20,6 GB del repositorio completo.

El modelo base resuelve tareas de imagen-texto-a-texto (image-text-to-text): comprensión de imágenes, razonamiento visual y generación de texto multilingüe en chino e inglés. La versión de Xylolabs no altera la arquitectura ni el comportamiento funcional, sino que redistribuye la precisión de los pesos por capas: atención y proyecciones down del MLP en bfloat4_b, gate y up del MLP en bfloat8_b, y el resto en BF16. La divergencia medida (KL media de 0,023789 sobre 16.248 posiciones de texto inglés y coreano) es notablemente baja, lo que indica que la cuantización es agresiva pero controlada.

Su relevancia actual es doble: por un lado, demuestra que es viable desplegar un modelo multimodal de ~10B en hardware Tenstorrent sin GPU convencional; por otro, publica las herramientas de empaquetado (`pack_tensix.py`, `verify_grid.py`) y las permutaciones necesarias para las cabezas de atención, lo que facilita la reproducción y la integración en el stack tt-metal/ttnn. La licencia MIT del modelo original se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), modelo base GLM-4.6V-Flash; pesos reempaquetados para Tensix |
| Parámetros totales | 10.292.777.472 (~10,29B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) en atención y MLP down; BFP8 (bfloat8_b) en MLP gate y up; BF16 en el resto |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado Tensix), con metadatos JSON de cuantización (`quant4.json`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del GLM-4.6V-Flash de Z.ai, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La model card de esta versión no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde a la ficha del modelo base y no se reproduce aquí. Lo que sí documenta esta ficha es el proceso de posentrenamiento aplicado por Xylolabs: una cuantización GPTQ con esquema de punto flotante por bloques (block floating point) específico para el formato de datos de Tenstorrent.

La innovación técnica clave está en la asignación heterogénea de precisión por tipo de matriz y en el empaquetado para TT-NN. Las 80 matrices `self_attn.q_proj` y `self_attn.k_proj` conservan el orden de filas original de Hugging Face, pero para el empaquetado en TT-NN requieren una permutación concreta de cada cabeza de 128 filas: las posiciones 0-31 toman las filas pares 0, 2, …, 62; las 32-63 toman las filas 64-95; las 64-95 toman las filas impares 1, 3, …, 63; y las 96-127 toman las filas 96-127. Cualquier implementación debe colocar sus pares rotatorios de forma consistente con ese diseño. El repositorio incluye scripts de verificación de ida y vuelta (`verify_grid.py`) para comprobar que el empaquetado reproduce los valores originales.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto.
- Comprensión de imágenes integrada en el pipeline `image-text-to-text`.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingües limitadas a chino e inglés según la model card.
- Integración con `transformers` mediante `AutoModelForImageTextToText` y `AutoTokenizer`.
- Despliegue en hardware Tenstorrent Tensix a través de ttnn (bfloat4_b, bfloat8_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).
- No se documenta en esta ficha soporte explícito de tool calling, function calling, agentes multi-paso, audio ni modo thinking; esa información corresponde al modelo base y no está disponible aquí.

## Casos de uso

- Inferencia multimodal en aceleradores Tenstorrent: el checkpoint está empaquetado para tt-metal/ttnn, por lo que se usa para desplegar un modelo imagen-texto en NPUs Tensix sin depender de CUDA ni de GPUs NVIDIA.
- Descripción automática de imágenes en entornos con restricciones de memoria: con 9,3 GB empaquetados y cuantización BFP4/BFP8, cabe en aceleradores de gama media de Tenstorrent donde un BF16 completo no entraría.
- Asistentes de documentación técnica bilingüe chino-inglés: el modelo soporta ambos idiomas y puede responder preguntas sobre capturas, diagramas o figuras incluidas en manuales.
- Moderación y etiquetado de contenido visual: clasificación y descripción de imágenes en pipelines de revisión, aprovechando la baja divergencia KL (0,023789) respecto a BF16 para mantener la calidad del juicio.
- Prototipado de investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 por capas, con scripts de verificación incluidos.
- Evaluación comparativa de hardware: útil para medir latencia y throughput de un modelo de ~10B en Tensix frente a alternativas en GPU, usando el mismo checkpoint y la misma plantilla de chat.
- Integración en aplicaciones de accesibilidad: generación de descripciones de imágenes para lectores de pantalla en inglés o chino, con despliegue local en hardware de bajo consumo.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto a BF16, no resultados de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Valor |
|---|---|
| KL media a BF16 (16.248 posiciones, inglés y coreano) | 0,023789 |
| Tamaño empaquetado (BFP4, GB) | 9,317 |
| Formato de atención y MLP down | bfloat4_b |
| Formato de MLP gate y up | bfloat8_b |
| Resto de pesos | BF16 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: ~9,3 GB para los pesos empaquetados en BFP4; el repo completo ocupa 20,6 GB porque incluye también los pesos en otros formatos.
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte tt-metal/ttnn; no está pensado para GPU convencional, aunque los safetensors pueden cargarse en `transformers` con `dtype="bfloat16"` y `device_map="auto"`.
- GPU consumer: no es el destino del checkpoint; la carga en GPU requeriría reconvertir o usar los pesos BF16 del modelo base.
- Opciones de despliegue: ttnn (recomendado, con `pack_tensix.py` y `verify_grid.py`), `transformers` para inspección o ejecución en BF16; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tensix-BFP4-GateUp8 (este) | ~10,29B | no disponible | BFP4/BFP8/BF16 | MIT | Tenstorrent Tensix |
| zai-org/GLM-4.6V-Flash (base) | ~10,29B | no disponible | BF16 | MIT | GPU/CPU |
| Versiones GGUF/AWQ del mismo base | no disponible | no disponible | GGUF/AWQ | MIT | CPU/GPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 en atención y MLP down introduce una divergencia no nula (KL 0,023789); en tareas sensibles a precisión puede degradarse la calidad frente a BF16.
- El empaquetado para TT-NN exige aplicar correctamente la permutación de las cabezas q/k; un error en el orden de filas o en los pares rotatorios produce resultados incorrectos sin aviso evidente.
- Idiomas soportados limitados a chino e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se documentan sesgos específicos, pero al heredar el modelo base pueden persistir los sesgos de sus datos de entrenamiento; no hay información disponible sobre mitigaciones.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no se publican tasas de error en la información disponible.
- Licencia MIT permite uso comercial, pero el `NOTICE` identifica la revisión de origen y los cambios; conviene conservar la atribución a Z.ai y a Xylolabs.
- Los scripts `pack_tensix.py` y `verify_grid.py` tienen licencia Apache-2.0, distinta de la del modelo.
- El checkpoint está pensado para Tensix; fuera de ese hardware su utilidad práctica es limitada y requiere conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper citado (arXiv:2507.01006): https://arxiv.org/abs/2507.01006
