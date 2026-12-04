# Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Fast

## Resumen

Qwopus3.8-27B-Coder-Flash-MLX-Fast es una cuantizacion mixta de 3 y 4 bits del modelo Jackrong/Qwopus3.8-27B-Coder-Flash, publicada por el usuario Shiftedx y orientada a inferencia en Apple Silicon mediante MLX. El modelo base es un transformer de la familia Qwen3.5 con 27.356.728.560 parametros totales (unos 27,36 mil millones), especializado en generacion de codigo y uso de herramientas, con soporte de vision y decodificacion especulativa nativa (MTP). Esta variante reduce el peso del repositorio a 16,6 GB, lo que la hace viable en equipos con memoria unificada de 64 GiB como un MacBook Pro M4 Max.

El interes de esta publicacion no esta en el modelo en si, sino en la receta de cuantizacion: cuerpo en 3/4 bits con grupo de 64, atencion completa y recurrente a 4 bits, embeddings y cabeza de salida a 8 bits, promociones de capas MLP ordenadas por sensibilidad y 96 proyecciones de gating recurrente conservadas en BF16. El autor documenta velocidades de decodificacion de entre 90 y 165 tok/s segun perfil y tipo de salida, y advierte de que es una edicion experimental: solo 5 de 8 pruebas de codigo superadas y el rendimiento en contexto largo sin verificar sobre los pesos publicados.

Se trata, por tanto, de un artefacto para evaluacion tecnica rapida en hardware Apple, no de un modelo recomendado para produccion sin validacion previa. La licencia Apache 2.0 del modelo base se mantiene, y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag `qwen3_5`), con atencion completa y recurrente, vision nativa y MTP (multi-token prediction) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de servicio (prompt y salida comparten ventana); el modelo base declara contexto largo, valor exacto no disponible |
| Tipos de cuantizacion | Mixta 3-bit/4-bit con grupo de 64 en el cuerpo; atencion completa y recurrente a 4 bits; embeddings y cabeza de salida a 8 bits; 96 proyecciones de gating recurrente en BF16; vision en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX), repositorio de 16,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwopus3.8-27B-Coder-Flash es un transformer denso de Qwen3.5 con 27,36 mil millones de parametros, pensado para tareas de codigo y tool use. Incorpora atencion completa combinada con capas de atencion recurrente, vision nativa y decodificacion especulativa mediante MTP (multi-token prediction). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos no aparecen en la informacion proporcionada.

La contribucion de esta variante es la receta de cuantizacion: cuerpo en 3/4 bits con grupo de 64, atencion a 4 bits, embeddings y cabeza a 8 bits, promociones de MLP ordenadas por sensibilidad y conservacion en BF16 de 96 proyecciones de gating recurrente, del tokenizer y la plantilla del publicador, de la torre de vision y del mecanismo MTP nativo. Ademas, el autor aplica una edicion experimental con fuerza 0,5 sobre las salidas de atencion en las capas 10 a 17, cuyo objetivo declarado es la reduccion de rechazos; la fidelidad respecto al BF16 original y el comportamiento del MTP nativo en contexto largo quedan explicitamente sin verificar.

## Capacidades

- Generacion de codigo en lenguajes habituales, con enfasis en tareas de programacion y estructuras de datos (el smoke test cubre CSV, interval scheduling y caches TTL).
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling), etiquetado en el modelo base como `tool-use`.
- Salida estructurada en JSON: 12 de 12 casos retenidos superados con los esquemas proporcionados por el autor.
- Decodificacion especulativa nativa mediante MTP con profundidad 3: 8 de 8 casos de esquema original superados.
- Capacidades de vision heredadas del modelo base, conservadas en BF16.
- Multilinguee limitado a ingles y chino.
- Modo thinking desactivable mediante `chat_template_kwargs={"enable_thinking":false}`; el autor recomienda desactivarlo para decodificacion rapida.

## Casos de uso

- Prototipado de asistentes de codigo en local sobre Apple Silicon: con 16,6 GB de pesos y decodificacion de 90 a 108 tok/s en codigo y prosa, permite iterar en un MacBook Pro M4 Max sin GPU dedicada.
- Generacion de salidas JSON validadas contra esquema: los 12/12 casos retenidos con los esquemas del autor lo hacen adecuado para extraccion de datos estructurados en pipelines internos, siempre que se validen los esquemas propios.
- Evaluacion comparativa de recetas de cuantizacion: util para investigadores que quieran medir el impacto de promociones selectivas de MLP y de la conservacion de gating en BF16 frente a cuantizaciones uniformes.
- Tareas de refactorizacion y generacion de tests en entornos de desarrollo con requisitos de privacidad, al ejecutarse completamente en local.
- Analisis de documentos con componentes visuales, aprovechando la torre de vision en BF16, en escenarios donde no se pueda enviar datos a la nube.
- Servicio de inferencia monousuario con contexto largo (hasta 131.072 tokens configurados) para revision de repositorios o ficheros extensos, asumiendo los tiempos de turno en frio documentados (194 s para 64K y 580 s para 128K).

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de decodificacion y pruebas funcionales del autor, no benchmarks academicos estandar.

| Metrica | Balanced | Fast |
|---|---:|---:|
| Decodificacion JSON estructurado (tok/s) | 128,1 | 165,6 |
| Decodificacion de codigo y prosa (tok/s) | 90,2 | 108,0 |

| Prueba | Resultado |
|---|---|
| Smoke test de codigo (8 tareas) | 5/8 superadas (fallos en campos vacios finales de CSV, weighted interval scheduling y semantica de cache TTL) |
| Salida estructurada con esquemas propios (casos retenidos) | 12/12 |
| MTP nativo, profundidad 3, esquemas originales | 8/8 |

| Repeticion en contexto largo (asignacion anterior) | 64K | 128K |
|---|---:|---:|
| Tokens de prompt | 61.441 | 126.976 |
| Turno en frio | 194,00 s | 580,07 s |
| Decodificacion con cache (tok/s) | 82,4 | 63,7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 16,6 GB; con overhead de MLX y cache KV para contexto largo se recomienda un minimo de 32 GiB de memoria unificada, y 64 GiB para contextos de 64K a 128K.
- Hardware de referencia del autor: Apple M4 Max con 64 GiB de memoria unificada.
- GPU dedicadas: no hay datos de ejecucion en CUDA; el formato MLX no es directamente compatible con vLLM, TGI o llama.cpp sin conversion.
- Opciones de despliegue: servidor Kapitsa (v0.2.27 o 0.2.31) con el modelo DFlash2 (`incoai/Qwen3.8-27B-DFlash2`) para decodificacion especulativa; descarga via `hf download`.
- Configuracion recomendada: `temperature=0`, `top_p=1`, `top_k=0`, un solo slot, cache en disco desactivada, thinking desactivado.
- Latencia y throughput: 90-165 tok/s en decodificacion; turnos en frio de 194 s (64K) y 580 s (128K) segun la asignacion de precision anterior, no verificados sobre los pesos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Fast | 27,36 B | 131.072 config. | MLX safetensors, Apple Silicon | Apache 2.0 | Variante 3/4 bits, 16,6 GB, experimental |
| Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Balanced | 27,36 B | No disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Misma receta con perfil de decodificacion mas conservador |
| Jackrong/Qwopus3.8-27B-Coder-Flash | 27,36 B | No disponible | BF16, GPU convencional | Apache 2.0 | Modelo base sin cuantizar; referencia de fidelidad |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal y advierte de que la reduccion de rechazos, la fidelidad respecto a BF16 y el MTP nativo en contexto largo no estan verificados.
- Calidad de codigo incompleta: el smoke test de 8 tareas solo supera 5, con fallos en casos de CSV, interval scheduling y cache TTL; no debe asumirse correccion en logica de negocio sin tests.
- Rendimiento en contexto largo sin verificar sobre los pesos publicados: las cifras de 64K y 128K provienen de una asignacion de precision anterior.
- Solo ingles y chino declarados; el rendimiento en castellano no esta evaluado y probablemente sea degradado.
- Riesgo de alucinacion y sesgos: no hay documentacion del modelo base sobre sesgos, filtrado de datos ni evaluaciones de seguridad; la edicion de atencion en capas 10-17 puede alterar el comportamiento de rechazo de forma no caracterizada.
- Formato MLX exclusivo: requiere conversion para su uso en CUDA, vLLM, TGI o llama.cpp.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los componentes de terceros (tokenizer, plantilla, DFlash2) antes de un uso comercial.
- Sin soporte declarado de `inference: false` en los metadatos: la model card lo marca, aunque el autor documenta comandos de servicio; verificar la coherencia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Fast
- Variante Balanced: https://huggingface.co/Shiftedx/Qwopus3.8-27B-Coder-Flash-MLX-Balanced
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash/tree/c7d46e5dadf43ab838f2d594839805b2c2f6ccd3
- Modelo de decodificacion especulativa DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Servidor Kapitsa v0.2.27: https://github.com/nace-ai/kapitsa/tree/v0.2.27
- Receta de cuantizacion: `quantization_recipe.json` (en el repositorio)
- Perfiles de peticion: `structured_output_profiles.json` (en el repositorio)
- Validacion de salida estructurada: `structured_output_validation.json` (en el repositorio)
- Contrato de evaluacion: `evaluation_summary.json` (en el repositorio)
- Manifiesto de hashes de pesos: `weights_manifest.json` (en el repositorio)
