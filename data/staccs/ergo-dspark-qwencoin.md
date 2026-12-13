# staccs/Ergo-dspark-Qwencoin

## Resumen

Ergo-dspark-Qwencoin es un modelo de borrador (draft model) para decodificación especulativa, publicado por el usuario staccs en Hugging Face. Se construye como un fine-tune del modelo base Amazon-FMR/Ergo-dspark y declara el tipo de modelo `qwen3` bajo la clase `DSparkDraftModel`, con 3.238.110.721 parámetros totales en pesos bfloat16 (6,03 GiB en un único archivo safetensors). Su función prevista es servir como modelo borrador acoplado a un modelo "flagship" (staccs/Ergo-mxfp8-Qwencoin) en despliegues con SGLang o vLLM mediante el algoritmo de decodificación especulativa DSPARK.

El repositorio se presenta explícitamente como un "open bake", es decir, un artefacto de trabajo en estado abierto y no validado. La propia model card retira las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 embebidos en los pesos y declara que la compuerta de validación no está superada: la fila `stock-loader` falla porque la clase `DSparkDraftModel` no existe en transformers, y la fila `forward-reads-circuit` falla porque el checkpoint no incluye mapa de pesos. El modelo no debe considerarse un artefacto listo para producción.

La relevancia actual es, por tanto, la de un caso de estudio sobre empaquetado de modelos y decodificación especulativa: documenta el emparejamiento borrador/objetivo con DSPARK, incluye instrucciones de servicio para SGLang y vLLM, y expone de forma transparente un listado de trabajo pendiente. No hay datos publicados de benchmarks ni de rendimiento de decodificación para este commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia `DSparkDraftModel`, `model_type: qwen3`); uso previsto como modelo borrador de decodificación especulativa |
| Parametros totales | 3.238.110.721 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo precisión completa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (bfloat16, 6,03 GiB en 1 archivo); repo de 12,0 GB |
| Modelo base | Amazon-FMR/Ergo-dspark (commit upstream `dd6ea892381880c614a3b6167efb37ebd6dc781f`) |
| Pipeline declarado | feature-extraction |
| Libreria | transformers |
| Plantilla de chat | ninguna en upstream (segun la model card) |
| Estado de validacion | "open bake": compuerta no superada (`stock-loader` fail, `forward-reads-circuit` fail) |

## Arquitectura y entrenamiento

La model card identifica la familia como `DSparkDraftModel` con `model_type: qwen3`, lo que sugiere una arquitectura transformer derivada de Qwen3 reutilizada como cabezal borrador para decodificación especulativa. El checkpoint se distribuye en bfloat16 y contiene, además de los pesos principales, un archivo separado `model-qwencoin-circuits.safetensors` que, según el autor, ningún manifiesto cubre. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación declarada es el emparejamiento con DSPARK: el modelo se usa como borrador que propone hasta 8 tokens especulativos (`num_speculative_tokens: 8`) que el modelo objetivo verifica. El autor retira las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 embebidos en los pesos y sostiene que la construcción no produjo tensores: "a construction that produced no tensors is not a bake". El commit de bake es `337f007bc0e26714bf590db71349eb1f91a0ce83de7c922b10ce6ada38a72f94`. No se documenta ninguna innovación adicional verificada (atención lineal, decodificación especulativa propia, etc.).

## Capacidades

- Generación de tokens especulativos como modelo borrador en pipelines de decodificación especulativa (DSPARK) acoplados a un modelo objetivo.
- Integración declarada con SGLang mediante `--speculative-algorithm DSPARK` y `--speculative-draft-model-path`.
- Integración declarada con vLLM mediante `--speculative-config` con `"method":"dspark"`.
- Carga con transformers en precisión completa (bfloat16); no hay GGUF ni otras cuantizaciones en el repositorio.
- Pipeline declarado `feature-extraction`, aunque no se documenta el uso previsto de extracción de características.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no se declara ningún idioma).

## Casos de uso

- Aceleración de inferencia en producción con decodificación especulativa: emparejar este borrador con staccs/Ergo-mxfp8-Qwencoin en vLLM para reducir la latencia por token, siempre que se valide previamente la compuerta de carga.
- Evaluación de SGLang con DSPARK: usar la configuración de ejemplo (`--speculative-algorithm DSPARK`, puerto 30000) para medir la tasa de aceptación del borrador en un entorno controlado.
- Investigación sobre decodificación especulativa: estudiar el comportamiento de un borrador de 3.238 millones de parámetros frente a un objetivo mayor y documentar la tasa de aceptación por longitud de propuesta (hasta 8 tokens).
- Auditoría de artefactos de modelos: el repositorio sirve como caso de estudio de un "open bake" con compuerta fallida, útil para diseñar procesos de validación de checkpoints (verificación de mapas de pesos, sumas SHA-256 y conformidad).
- Pruebas de integración de transformers: verificar el comportamiento del cargador estándar ante una familia `DSparkDraftModel` no soportada y documentar el fallo controlado.
- Despliegue en hardware de gama alta para pruebas internas: los 6,03 GiB en bfloat16 caben en GPU de 24 GB, 36 GB y en un Strix Halo de 128 GB, lo que permite montar entornos de laboratorio sin cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni tasas de aceptación de decodificación especulativa para este commit.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,03 GiB de pesos en bfloat16 más overhead de activaciones y KV cache; el autor indica compatibilidad con GPU de 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 24 GB de VRAM (A100, H100, RTX 4090, L40S) puede alojar los pesos en precisión completa.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más (RTX 3090, RTX 4090) según la tabla del autor.
- Opciones de despliegue: transformers y vLLM (safetensors); SGLang para el emparejamiento DSPARK con el modelo objetivo. No hay GGUF ni soporte de llama.cpp u Ollama en este repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con loaders en PRs abiertos; el autor afirma que todavía no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Estado |
|---|---|---|---|---|---|
| staccs/Ergo-dspark-Qwencoin | 3.238 M | no disponible | Borrador de decodificación especulativa | other | Open bake, compuerta no superada |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | Modelo base del que deriva | no disponible | Upstream referenciado |
| staccs/Ergo-mxfp8-Qwencoin | no disponible | no disponible | Modelo objetivo (flagship MXFP8) | no disponible | Referenciado como objetivo de DSPARK |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Artefacto no validado: la compuerta del autor marca `stock-loader` como fail (la clase `DSparkDraftModel` no existe en transformers) y `forward-reads-circuit` como fail (el checkpoint no incluye mapa de pesos).
- Afirmaciones retiradas: el autor retira las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 embebidos en los pesos; no deben asumirse capacidades criptográficas o de verificación.
- Sin plantilla de chat ni slot nativo de herramientas en upstream, según la model card; el ítem `tool-slot` del listado de trabajo está abierto.
- Solo precisión completa: no hay cuantizaciones GGUF ni otras en el repositorio, lo que limita el despliegue en hardware de menor VRAM.
- Sin datos de benchmarks, contexto, idiomas ni sesgos conocidos; no es posible evaluar calidad ni riesgo de alucinación.
- Licencia "other": deben revisarse los términos exactos antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- Archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra: riesgo de confusión sobre qué tensores son efectivamente cargados por el forward.
- No apto para producción en su estado actual: el propio autor indica que "a card does not make a bake; the forward pass does".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Modelo objetivo referenciado: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
