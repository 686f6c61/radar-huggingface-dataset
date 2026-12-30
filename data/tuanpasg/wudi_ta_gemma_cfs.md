# tuanpasg/wudi_ta_gemma_cfs

## Resumen

`wudi_ta_gemma_cfs` es un modelo de lenguaje resultado de una fusión de pesos (*model merging*) construida por el usuario `tuanpasg` a partir de `google/gemma-2-2b`. El checkpoint se genera combinando tres fine-tunes del mismo modelo base —uno orientado a instrucciones, otro a matemáticas y otro a programación— mediante el algoritmo propietario `wudi_merge` en su variante `wudi_all_linear`, con inicialización en caliente y una estrategia de espaciado tipo TIES (`ties_sparsify`).

La relevancia de este tipo de publicaciones es metodológica: documenta de forma explícita los hiperparámetros de la fusión (`wudi_iter`: 200, `wudi_lr`: 1e-5, `wudi_K`: 0.7, `wudi_alpha`: 1.0), de modo que el resultado es reproducible. El modelo se distribuye en `safetensors` en `bfloat16`, ocupa 5,3 GB en el repositorio y declara 2.614.341.888 parámetros en los metadatos del Hub.

No obstante, la model card no aporta evaluación alguna, ni licencia, ni idiomas declarados, y el repositorio registra cero descargas. Debe tratarse como un experimento de investigación sin validación publicada, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, arquitectura `gemma2`) |
| Parametros totales | 2.614.341.888 (según metadatos del Hub; el repositorio declara 5,3 GB de tamaño) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base `google/gemma-2-2b`, sin verificar) |
| Tipos de cuantizacion | No disponible oficialmente; al estar en safetensors `bfloat16` puede cuantizarse con herramientas externas (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (dtype de fusión `bfloat16`) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una fusión de tres checkpoints derivados de `google/gemma-2-2b` presentes en MergeBench: `MergeBench/gemma-2-2b_instruction`, `MergeBench/gemma-2-2b_math` y `MergeBench/gemma-2-2b_coding`. La fusión se ejecutó en CPU (`device_map`: `cpu`) con una duración declarada de 158,131 segundos y salida en `bfloat16`.

Los parámetros registrados indican: método `wudi_merge`, variante `wudi_all_linear`, 200 iteraciones, tasa de aprendizaje 1e-5, `weight_decay` 0,0, `wudi_alpha` 1,0, `wudi_K` 0,7, `wudi_warm_start` activado, `wudi_lr`/`wudi_weight_decay` aplicados sobre GPU (`wudi_device`: `cuda`), `wudi_cfs_ridge` 0,0 y `check_interval` 5. Las capas `embed_tokens.weight` y `lm_head.weight` se excluyeron de la fusión (`effective_exclude`). El espaciado de los tensores fusiónados usa la variante `ties_sparsify`, y existe un mecanismo de respaldo a `task_arithmetic` con `wudi_fallback_scaling` 1,0. No se documenta haber usado DPO, RLHF ni datos adicionales durante la fusión.

## Capacidades

- Generación de texto y respuesta a instrucciones, heredadas del checkpoint `gemma-2-2b_instruction` fusionado.
- Razonamiento matemático y aritmético, heredado de `gemma-2-2b_math`.
- Generación y edición de código, heredado de `gemma-2-2b_coding`.
- Capacidad multilingüe: no disponible (no declarada en el repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.
- Modos especiales (thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Experimentación en investigación sobre model merging: el valor reproducible de los hiperparámetros permite comparar `wudi_merge` frente a técnicas como TIES, DARE o task arithmetic con los mismos checkpoints de entrada.
- Evaluación de compromisos (*trade-offs*) entre dominios: analizar cómo se degrada la capacidad matemática o de código al fusionar tres fine-tunes sobre una única base de 2,6 mil millones de parámetros.
- Punto de partida para fine-tuning propio: un checkpoint de 2,6 B en `bfloat16` cabe en una GPU de consumo con cuantización o en un único acelerador de 16 GB en `bfloat16`, lo que abarata la adaptación a dominios concretos.
- Servicio local de asistente generalista en entornos con recursos limitados: para experimentar con un modelo pequeño que combina instrucciones, matemáticas y código, siempre que se validen primero las tasas de acierto.
- Generación asistida de código en entornos de desarrollo internos: el checkpoint de código fusionado debería permitir completado y explicación de fragmentos, aunque sin garantías de calidad por la ausencia de benchmarks.
- Pruebas de despliegue e integración de pipelines: como carga en vLLM o llama.cpp para medir latencia y throughput reales antes de adoptar una variante fusionada en un flujo de trabajo.
- Comparación contra el modelo base en tareas de matemáticas escolares: útil como caso de estudio sobre si la fusión aporta o degrada el rendimiento frente a `google/gemma-2-2b`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones de MMLU, GSM8K, HumanEval ni de ninguna otra tarea, y el autor tampoco registra métricas de pérdida de la fusión (`wudi_loss_log_csv`: null).

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 5,2 GB en `bfloat16` para los 2,61 mil millones de parámetros, más el KV cache (que depende de la longitud de contexto, dato no disponible).
- VRAM estimada en cuantización de 8 bits: en torno a 2,6-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones teóricas a partir del número de parámetros, no verificadas por el autor).
- GPU recomendadas: el checkpoint cabe en GPUs de consumo de 8-16 GB (RTX 3060 Ti, RTX 4070, RTX 4090) en `bfloat16`; para servicio concurrente con contexto largo se recomienda una A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en `bfloat16` y desde unos 4 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, Text Generation Inference, llama.cpp/Ollama (necesita conversión a GGUF), transformers con `AutoModelForCausalLM`. La arquitectura `gemma2` exige versiones recientes de estas herramientas.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones, solo el tiempo de fusión (158,131 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tuanpasg/wudi_ta_gemma_cfs` | 2,61 B | No disponible | Sin benchmarks | No disponible | Hugging Face, 0 descargas |
| `google/gemma-2-2b` (base) | 2,61 B | 8K tokens (según documentación oficial de Gemma 2, no verificada aquí) | Ampliamente evaluado por Google | Gemma Terms of Use | Hugging Face, ampliamente utilizado |
| `MergeBench/gemma-2-2b_instruction` / `_math` / `_coding` | 2,61 B | Herencia de Gemma 2 | Evaluados en el benchmark MergeBench | Según términos de Gemma | Hugging Face |
| Otros fine-tunes de Gemma 2 2B de la comunidad | 2,61 B | Herencia de Gemma 2 | Generalmente sin evaluar | Variable | Hugging Face |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks ni log de pérdida de la fusión, por lo que el rendimiento real en instrucciones, matemáticas o código es desconocido.
- Licencia no declarada explícitamente en el repositorio: al derivar de `google/gemma-2-2b`, cabe esperar que se apliquen los términos de la familia Gemma, pero esta restricción no está formalizada en la model card; conviene verificar antes de cualquier uso comercial.
- Riesgo de alucinación inherente a un modelo de 2,6 mil millones de parámetros sin datos de alineación propios.
- Idiomas y longitudes de contexto soportadas no declarados; puede haber degradación en castellano que no sea observable sin pruebas.
- La fusión excluye `embed_tokens.weight` y `lm_head.weight`, lo que implica que la capa de salida queda anclada al modelo base; puede reducir la especialización efectiva del vocabulario.
- Metadatos inconsistentes: el Hub declara 2.614.341.888 parámetros y el repositorio 5,3 GB; en `bfloat16` 2,61 B de parámetros ocuparían aproximadamente 5,2 GB, por lo que el tamaño del repositorio incluye archivos adicionales no descritos.
- Sin descargas ni likes registrados: no existe validación comunitaria de que el checkpoint cargue correctamente en las herramientas estándar.
- El campo `pipeline` está vacío, de modo que no se ha verificado la inferencia mediante la API de Hugging Face.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/tuanpasg/wudi_ta_gemma_cfs
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Checkpoints de entrada de la fusión:
  - https://huggingface.co/MergeBench/gemma-2-2b_instruction
  - https://huggingface.co/MergeBench/gemma-2-2b_math
  - https://huggingface.co/MergeBench/gemma-2-2b_coding
- Benchmarks de fusión (MergeBench, referencia): no disponible como enlace en la información proporcionada
- Papers o blogs del algoritmo `wudi_merge`: no disponibles en la información proporcionada
