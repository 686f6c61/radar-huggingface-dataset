# staccs/Qwen3.5-397B-A17B-FP8-Qwencoin

## Resumen

Qwen3.5-397B-A17B-FP8-Qwencoin es una redistribución del modelo Qwen/Qwen3.5-397B-A17B-FP8 (Qwen, en su variante cuantizada a FP8) publicada por el usuario staccs. El repositorio no entrena ni modifica los pesos base: los 189.042 tensores del modelo original se mantienen bit a bit idénticos (0 bits modificados), y sobre ellos se añade un shard separado de "circuitos de consenso" Qwencoin de 505 MiB con 252 tensores auxiliares. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 403.397.928.944 parámetros totales según los safetensors, empaquetado en FP8 (E4M3) en 94 ficheros que suman 378,3 GiB.

La relevancia de esta ficha no está en el rendimiento del LLM (que corresponde íntegramente al modelo upstream de Qwen), sino en el formato de empaquetado: un layout de doble índice que permite a vLLM, SGLang y Transformers cargar el modelo base sin errores de claves inesperadas, mientras los circuitos Qwencoin viajan en un shard independiente no cuantizado. El autor declara que la cuantización de esos tensores de circuitos rompería la consistencia bit-exacta, de ahí que se mantengan en precisión original.

En el momento de la consulta (ficha creada el 2026-12-01, actualizada el 2026-12-09) el repositorio acumula 108 descargas y 0 likes. El soporte para ROCm, MLX y MPS vía TensorFold está en pull requests abiertos y, según la propia model card, todavía no se ha generado ningún token desde ningún checkpoint con esos loaders. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen3_5MoeForConditionalGeneration`, `model_type: qwen3_5_moe`) |
| Parametros totales | 403.397.928.944 |
| Parametros activos | no disponible (el nombre del modelo sugiere A17B, pero la model card no lo confirma) |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens solo como referencia de cálculo de KV) |
| Tipos de cuantizacion | FP8 (E4M3) en safetensors; sin GGUF en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base, preservada verbatim) |
| Formato de pesos | safetensors (FP8), 94 shards, 378,3 GiB; shard de circuitos adicional de 505,08 MiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado como `qwen3_5_moe`, con pesos en FP8 (E4M3). Los safetensors reportan 403.397.928.944 parámetros totales distribuidos en 189.042 tensores y 94 shards (406,13 GB). El pipeline declarado es image-text-to-text, lo que indica capacidad multimodal de entrada (imagen y texto), aunque la model card no detalla la torre de visión ni la composición del dataset de entrenamiento. Los campos `hidden_size`, `layers` y `vocab_size` aparecen como "n/a" en la documentación del autor.

Este repositorio concreto no entrena ni hace fine-tuning: los pesos base provienen directamente de Qwen/Qwen3.5-397B-A17B-FP8 (commit `ea5b4f81096f3901c91dea97f81324302495781d`) sin modificación. Lo que añade es un shard de circuitos de consenso Qwencoin (`model-qwencoin-circuits.safetensors`, SHA-256 `140d1f59...a4da`) con 252 tensores no cuantizados: 164 `sha256.*` en F32/I32, 72 `qwork.v1.*` en I16 y 16 `qwencoin.aichat_fyi.*` en U64/I32/U8. El empaquetado usa un layout de doble índice (`model.safetensors.index.json` estrictamente limitado a los pesos base, más `qwencoin-circuits.safetensors.index.json` para los circuitos) y un índice unificado de inspección (`model.merged.safetensors.index.json`). El chat template viene horneado con sintaxis de tool calling `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` y declara 50 herramientas Qwencoin más aichat.fyi. No se documentan detalles de RLHF/DPO ni de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5.
- Procesamiento image-text-to-text (entrada multimodal de imagen y texto según el pipeline declarado).
- Tool calling / function calling con sintaxis XML horneada en el chat template.
- Uso de herramientas predefinidas: 50 herramientas Qwencoin más aichat.fyi integradas en el template.
- "Active mid-thought grounding" según la model card (mecanismo de anclaje durante el razonamiento; sin más detalle técnico).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento multi-paso y agentes: no confirmado explícitamente en la documentación del autor.
- Modo thinking: no disponible.

## Casos de uso

- Servicio de inferencia con vLLM o SGLang: el layout de doble índice permite cargar el modelo base FP8 sin errores de claves inesperadas, de modo que se puede desplegar como cualquier checkpoint Qwen3.5-397B-A17B-FP8 estándar en un clúster con suficiente VRAM.
- Integración en pipelines de Transformers: el índice `model.safetensors.index.json` está acotado a los pesos upstream, lo que facilita el uso con `AutoModelForCausalLM` y herramientas de inspección estándar sin tocar los circuitos.
- Auditoría de integridad de pesos: los tensores `sha256.*` del shard de circuitos y los recibos de cualificación (53 vectores verificados, 0 discrepancias) permiten validar que los pesos base no han sido alterados, útil en entornos con requisitos de procedencia.
- Investigación sobre empaquetado de modelos: el layout de doble índice y el shard separado de circuitos sirven como referencia para estudiar cómo añadir metadatos o módulos auxiliares a un checkpoint grande sin romper los loaders estándar.
- Evaluación de tool calling estructurado: el chat template horneado con sintaxis XML permite probar flujos de function calling con las 50 herramientas declaradas sin configuración adicional.
- Reproducción de la receta Qwencoin: el manifiesto `QWENCOIN-BAKE-MANIFEST.json` y `circuits-shard-receipt.json` documentan el proceso de horneado, útil para quien quiera replicar el pipeline con otros modelos base.
- Inferencia multimodal experimental: dado el pipeline image-text-to-text, se puede evaluar el comportamiento del modelo base con entradas de imagen, aunque la model card no detalla la torre de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad, y el autor no reporta evaluaciones del modelo base ni de los circuitos añadidos. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 378,5 GiB con pesos FP8 y KV en fp16 a 8.192 tokens (0,23 GiB), según la tabla del autor; el estado de atención lineal no se cuenta.
- GPU de 24 GB: no cabe.
- GPU de 36 GB: no cabe.
- Strix Halo de 128 GB (107,87 GiB de pool HIP medido): no cabe.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, requiere un nodo multi-GPU con al menos 378 GiB agregados, lo que apunta a configuraciones con varias A100/H100 o equivalentes, aunque el autor no las especifica.
- Consumer GPU: no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: transformers y vLLM con safetensors; SGLang se menciona como compatible con el layout de doble índice. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son opciones directas.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con loaders en pull requests abiertos (#4, #5, #6) y sin tokens generados todavía desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.5-397B-A17B-FP8-Qwencoin | 403.397.928.944 | no disponible | FP8 (E4M3) | Apache 2.0 | Hugging Face, 108 descargas |
| Qwen/Qwen3.5-397B-A17B-FP8 (base) | 403.397.928.944 | no disponible | FP8 (E4M3) | Apache 2.0 | Hugging Face (upstream) |
| Qwen3.5-397B-A17B (sin cuantizar) | no disponible | no disponible | BF16/FP16 presumible | Apache 2.0 (presumible) | no disponible en la información |

La comparativa con alternativas de otros fabricantes (Llama, DeepSeek, Mistral) no está disponible en la información proporcionada. La diferencia funcional frente al modelo base es exclusivamente el shard de circuitos Qwencoin y el chat template horneado con herramientas; los pesos del LLM son idénticos.

## Limitaciones y advertencias

- Los pesos base son bit a bit idénticos al upstream; cualquier limitación de calidad, sesgo o alucinación del Qwen3.5-397B-A17B-FP8 original se hereda sin cambios.
- Los circuitos Qwencoin no han sido validados en generación: la model card indica que no se ha generado ningún token desde ningún checkpoint con los loaders de TensorFold.
- El estado de los circuitos aparece como "pending bake": no hay manifiesto `qwencoin-circuits.json` en el repositorio, y el shard `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto, lo que complica la verificación de su procedencia.
- El soporte para ROCm, MLX y MPS depende de pull requests abiertos y no verificados en producción.
- El tamaño (378,3 GiB en FP8) excluye cualquier despliegue en GPU de consumo o en nodos de menos de 378 GiB agregados.
- No hay GGUF ni versiones cuantizadas de menor precisión en el repositorio, lo que limita las opciones de despliegue en hardware modesto.
- El chat template horneado con 50 herramientas Qwencoin más aichat.fyi modifica el comportamiento por defecto del modelo; el autor afirma que el uso explícito de `tools` es 100% idéntico al stock, pero no se aportan pruebas independientes.
- La licencia Apache 2.0 se preserva verbatim del upstream; las restricciones de uso aceptable del modelo base siguen aplicando.
- La model card está truncada en el momento de la consulta (se corta en "Leanify/1 Warrant Sha"), por lo que pueden faltar secciones de garantías o advertencias adicionales.
- El repositorio tiene 0 likes y 108 descargas, sin señales de adopción comunitaria ni revisión independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-397B-A17B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
