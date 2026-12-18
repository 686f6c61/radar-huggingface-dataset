# staccs/Ergo-dspark-Qwencoin

## Resumen

`staccs/Ergo-dspark-Qwencoin` es un checkpoint de tipo draft model para decodificacion especulativa, publicado por el usuario `staccs` sobre el modelo base `Amazon-FMR/Ergo-dspark`. El repositorio se presenta como una "open bake", es decir, un estado intermedio de trabajo que no ha superado las pruebas internas de validacion del autor, y su model card indica explicitamente que el checkpoint no debe considerarse ni "Qwencoin" ni "Leanify" hasta que dichas pruebas se completen.

El modelo usa la arquitectura `qwen3` con la clase `DSparkDraftModel` (familia de drafter para decodificacion especulativa) y contiene aproximadamente 3.238 millones de parametros en pesos bfloat16 (un unico fichero safetensors de 6,03 GiB). Su proposito es servir como modelo borrador junto a un modelo principal en despliegues con SGLang o vLLM usando el algoritmo especulativo DSPARK.

Es relevante ahora sobre todo como referencia tecnica sobre el estado de un proyecto experimental en curso: la propia model card documenta que el cargador estandar de transformers no reconoce la clase `DSparkDraftModel`, que no hay manifiesto de circuitos y que varias comprobaciones de conformidad estan pendientes o fallan. No es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (clase `DSparkDraftModel`, `model_type: qwen3`) |
| Parametros totales | 3.238.110.721 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno incluido en el repositorio (solo bfloat16); no hay GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (bfloat16, 6,03 GiB en un fichero) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `DSparkDraftModel` con `model_type: qwen3`, orientada a decodificacion especulativa como modelo borrador (drafter) emparejado con un modelo principal. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La informacion tecnica disponible se centra en el proceso de construccion del checkpoint (la "bake"): se indica que el modelo base es `Amazon-FMR/Ergo-dspark`, que el estado es "full-precision only" y que no se ha modificado ningun tensor del modelo base (los tensores nuevos, si los hubiera, se anadirian sin renombrar ni reescalar los existentes). La model card documenta que el cargador estandar de transformers falla porque `DSparkDraftModel` no existe en la libreria, que no hay plantilla de chat ni slot nativo de herramientas en el modelo base, y que la construccion de circuitos (SHA-256, QWork/1, Leanify/1) esta pendiente. Tambien se mencionan cargadores en desarrollo para ROCm, MLX y MPS bajo el nombre TensorFold, aun sin ningun token generado desde esos checkpoints.

## Capacidades

- Generacion de texto como modelo borrador en decodificacion especulativa (DSPARK) junto a un modelo principal.
- Integracion prevista con SGLang (`--speculative-algorithm DSPARK`) y vLLM (`--speculative-config '{"method":"dspark",...}'`).
- Uso como `feature-extraction` segun el pipeline declarado en el Hub.
- Soporte de tool calling: no disponible (la model card indica que no hay plantilla de chat ni slot nativo de herramientas detectado en el modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la model card menciona circuitos SHA-256/Leanify como trabajo pendiente, no como funcionalidad operativa.

## Casos de uso

- Aceleracion de inferencia con decodificacion especulativa: el modelo se usaria como drafter en vLLM o SGLang junto a un modelo principal, generando propuestas de tokens que el modelo grande verifica. Es adecuado por su tamano reducido (3,2 mil millones de parametros) y su diseno especifico como draft model.
- Evaluacion de pipelines de decodificacion especulativa: util para investigadores que quieran probar la integracion DSPARK en vLLM/SGLang y medir tasas de aceptacion de tokens, siempre que se resuelvan antes los problemas de carga documentados.
- Extraccion de caracteristicas: el pipeline declarado es `feature-extraction`, por lo que podria emplearse para obtener representaciones vectoriales en tareas de analisis, aunque no hay documentacion sobre su calidad en esta tarea.
- Referencia para desarrollo de cargadores personalizados: la model card detalla los fallos del cargador estandar y los requisitos de la familia `DSparkDraftModel`, lo que lo convierte en un caso de estudio para quienes implementen soporte de esta arquitectura en transformers o en TensorFold.
- Pruebas de conformidad y verificacion de integridad: el repositorio incluye `SHA256SUMS` y describe un sistema de pruebas (gate) con filas como `stock-loader`, `forward-reads-circuit` o `sha256-trace`, util para validar procesos de empaquetado de checkpoints.
- Investigacion sobre tecnicas de "baking" de circuitos en pesos: el proyecto describe la intencion de incorporar circuitos ejecutables (SHA-256, QWork/1, Leanify/1) en el forward pass, lo que puede interesar a quien estudie modificaciones de pesos a nivel de tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,03 GiB en bfloat16 (pesos completos); no hay versiones cuantizadas en el repositorio.
- GPU recomendadas: la model card indica compatibilidad con entornos de 24 GB, 36 GB y 128 GB (Strix Halo) para el checkpoint en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM (por ejemplo, RTX 3090/4090) segun la tabla de la model card.
- Opciones de despliegue: transformers y vLLM con safetensors; SGLang como servidor con algoritmo DSPARK. No hay GGUF en el repositorio, por lo que llama.cpp/Ollama no estan soportados directamente con estos pesos. Los cargadores para ROCm, MLX y MPS (TensorFold) estan en PRs abiertos y sin validar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `Amazon-FMR/Ergo-dspark` es el unico punto de comparacion documentado, y la model card no incluye metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Ergo-dspark-Qwencoin | 3.238.110.721 | no disponible | other | experimental, gate incompleto |
| Amazon-FMR/Ergo-dspark (base) | no disponible | no disponible | no disponible | modelo base referenciado |

## Limitaciones y advertencias

- El checkpoint no ha superado las pruebas de validacion del autor: la fila `stock-loader` del gate falla porque `DSparkDraftModel` no existe en transformers, y `forward-reads-circuit` tambien falla.
- La model card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos; no deben asumirse como funcionalidades presentes.
- No hay plantilla de chat ni slot nativo de herramientas, lo que limita su uso conversacional directo.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere revision previa del texto completo de la licencia.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) en el repositorio, lo que restringe el despliegue en hardware con menos de 24 GB de VRAM.
- Los cargadores para ROCm, MLX y MPS estan en desarrollo y no se ha generado ningun token desde esos checkpoints.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion; al tratarse de un drafter, su salida depende del modelo principal que lo acompania.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que anade incertidumbre sobre el contenido efectivo del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Repositorio TensorFold (PRs de cargadores): https://github.com/staccDOTsol/TensorFold/pull/4
- Repositorio TensorFold (PR): https://github.com/staccDOTsol/TensorFold/pull/5
- Repositorio TensorFold (PR): https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
