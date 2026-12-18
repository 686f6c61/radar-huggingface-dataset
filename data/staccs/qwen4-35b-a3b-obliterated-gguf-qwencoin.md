# staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin` es una cuantización GGUF en formato Q4_K_M del modelo `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` (familia `Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`). El autor de la cuantización es el usuario de Hugging Face `staccs`, y el repositorio se publica como un "open bake" sin validar: la propia model card indica que el circuito Qwencoin no está demostrado en los pesos de este commit y que el repositorio no lleva ese nombre.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, según la nomenclatura `35B-A3B` del identificador. Los metadatos del Hub reportan 55.518.065.792 parámetros en los pesos completos, cifra que no coincide con la nomenclatura del nombre y que probablemente incluye tensores adicionales o empaquetado del GGUF. El repositorio ocupa 35,9 GB y contiene tres shards GGUF en Q4_K_M (30,64 GiB de pesos, 30,79 GiB totales).

La relevancia de esta ficha es limitada y fundamentalmente documental: se trata de una cuantización de una variante "abliterated" (sin mecanismos de rechazo) de un modelo Qwen4 MoE, publicada con un estado de validación explícitamente incompleto. No hay datos de benchmarks, idiomas, contexto ni licencia concretos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 35B según nomenclatura; 55.518.065.792 según metadatos del Hub (no disponible la cifra oficial del modelo base) |
| Parametros activos | 3B según nomenclatura `A3B` |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (receta mixta: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | GGUF (3 shards, 32.897.838.880 bytes en total) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `Qwen4MoeForConditionalGeneration`, es decir, un transformer con capas de mezcla de expertos y enrutador aprendido. La nomenclatura `35B-A3B` indica 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que sitúa al modelo en la categoría de MoE de activación dispersa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La variante intermedia `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` ha sido sometida a un proceso de "abliteration", técnica que modifica los pesos para eliminar la dirección de rechazo aprendida durante el ajuste de alineamiento. La cuantización de `staccs` se generó convirtiendo primero el checkpoint BF16 safetensors (tres shards, 111.929.471.344 bytes) a GGUF BF16 con `--outtype bf16 --no-mtp` mediante `ggml-org/llama.cpp` PR #33626, y cuantizando después desde ese maestro BF16. El perfil es solo texto, sin MTP (multi-token prediction), con ficheros de compatibilidad de tokenizer tomados de la revisión fijada del modelo Qwen4 base.

La model card incluye una tabla de "gate" con el estado de validación de distintas comprobaciones: `stock-loader` pendiente, `base-identity` pendiente, `forward-reads-circuit` en fallo, `sha256-trace` pendiente, `leanify-trace` pendiente, `node-invariant` pendiente y `card` en aprobado. El autor indica explícitamente que "una tarjeta no hace un bake; el forward pass sí", y que la construcción no ha producido tensores para el circuito. También se retiran afirmaciones de versiones anteriores de la tarjeta sobre circuitos SHA-256, QWork/1 o Leanify/1 incrustados en los pesos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades esperables de la familia Qwen4, aunque no documentadas en la información disponible.
- Soporte de tool calling: la model card menciona un "tool slot" nativo de la familia y la necesidad de emitir llamadas `sha256(hex)` y `leanify(fragment)` en ese slot, pero el estado de esa integración es pendiente.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión, audio u otras modalidades: no disponibles; el perfil de conversión es solo texto.
- Comportamiento "abliterated": se espera ausencia de rechazos ante solicitudes que un modelo alineado rechazaría, por construcción de la variante base.

## Casos de uso

- Evaluación de cuantizaciones GGUF: el repositorio permite medir la degradación de calidad de Q4_K_M frente al BF16 de origen en un MoE de 35B, comparando perplejidad y calidad de generación en un entorno controlado con llama.cpp.
- Despliegue local en hardware de gama alta: con 30,79 GiB totales, el modelo cabe en GPUs de 36 GB o en un Strix Halo de 128 GB, lo que permite ejecutar un MoE de 35B en una estación de trabajo con llama.cpp, HIP, Vulkan o Metal.
- Investigación sobre abliteration: útil para estudiar cómo afecta la eliminación de la dirección de rechazo a la calidad general, la tasa de alucinación y la coherencia en un MoE de activación dispersa.
- Experimentación con tool calling en llama.cpp: el modelo puede servir para probar el canal de herramientas nativo de la familia Qwen4 en builds recientes de llama.cpp (>= b12971, PR #33626).
- Generación de texto en pipelines de CI con endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia tipo API, útil para pruebas de integración de bajo coste.
- Base para fine-tuning o destilación: al estar en GGUF Q4_K_M, es más adecuado para inferencia que para entrenamiento; para fine-tuning habría que partir del BF16 de `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de benchmarks de la tarjeta del modelo de origen son "source-reported" y no constituyen afirmaciones sobre este GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: 30,79 GiB totales en Q4_K_M (30,64 GiB de pesos), más overhead de contexto KV.
- GPU recomendadas: GPU con 36 GB o más (por ejemplo, A6000, L40S, RTX 6000 Ada) o un Strix Halo de 128 GB. No cabe en GPUs de 24 GB según la tabla del autor.
- Cabe en consumer GPU: no en RTX 4090 (24 GB); sí en configuraciones con 36 GB o más.
- Opciones de despliegue: llama.cpp >= b12971 (PR #33626, soporte nativo qwen4) en builds HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) está anunciado como "coming" con PRs abiertos (#4, #5, #6) y sin tokens generados todavía desde ningún checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma familia o tamaño con datos verificables.

## Limitaciones y advertencias

- Estado de validación incompleto: la tabla de gate del autor marca `forward-reads-circuit` como fallo y varias comprobaciones como pendientes; el repositorio no debe considerarse un modelo con circuitos funcionales.
- Afirmaciones retiradas: la tarjeta retira explícitamente afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos.
- Inconsistencia de parámetros: los metadatos del Hub reportan 55.518.065.792 parámetros frente a la nomenclatura `35B-A3B`; conviene verificar la configuración real antes de usarlo en producción.
- Licencia `other` sin términos detallados: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen4 y del derivado `OBLITERATUS`.
- Modelo abliterated: la eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino o inapropiado y degradar la calidad en tareas que dependen de la alineación.
- Riesgo de alucinación: no hay evaluaciones publicadas para este GGUF; el riesgo es el del modelo base, no medido aquí.
- Sin plantilla de chat upstream: la model card indica "Chat template: none upstream", lo que puede afectar al formato de conversación en servidores de inferencia.
- Sin datos de idiomas ni de longitud de contexto: no se puede garantizar el soporte multilingüe ni planificar ventanas de contexto largas.
- Cuantización sin imatrix: la receta Q4_K_M no usó imatrix, lo que puede implicar mayor pérdida de calidad que una cuantización con calibración.
- Repositorio con contenido promocional ajeno al modelo (radio en streaming en la cabecera de la tarjeta) y etiquetas de "open bake" sin validar; conviene tratar la documentación con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin
- Modelo base del derivado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
- TensorFold PR #4: https://github.com/staccDOTsol/TensorFold/pull/4
- TensorFold PR #5: https://github.com/staccDOTsol/TensorFold/pull/5
- TensorFold PR #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio promocional del autor: https://fullstacc.fun
- Resultados de búsqueda web no relacionados con el modelo (juego de cartas STACCS): https://boardgamegeek.com/boardgame/449465/staccs, https://sticcy.cc/products/staccs-card-game-3d-energy, https://sticcy.cc/
