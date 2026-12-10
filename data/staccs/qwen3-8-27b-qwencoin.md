# staccs/Qwen3.8-27B-Qwencoin

## Resumen

Qwen3.8-27B-Qwencoin es un derivado del modelo base Qwen/Qwen3.8-27B publicado por el usuario staccs en Hugging Face. No se trata de un fine-tuning convencional ni de una cuantización: el autor mantiene los pesos originales del modelo base bit a bit (1199 tensores, 55,56 GB, "0 bits modified") y les añade un shard adicional de 505,08 MiB con circuitos de consenso denominados "Qwencoin", empaquetados con una herramienta propia llamada TensorFold y un "qwencoin-universal-baker".

El modelo se presenta como parte de una "flota QwenCoin" orientada a verificación de razonamiento agéntico: el shard añadido contiene 252 tensores sin cuantizar (predicados SHA-256 en F32/I32, matrices QWork/1 en I16 y metadatos aichat.fyi) que, según la model card, actúan como "circuitos residentes en pesos" para validar cadenas de razonamiento, elección de axiomas, encuadre de problemas y criterios de solución. La arquitectura declarada es `Qwen3_5ForConditionalGeneration` (model_type `qwen3_5`), con pipeline image-text-to-text, 27.781.427.952 parámetros totales y licencia Apache 2.0.

Es relevante ahora porque propone un enfoque poco habitual: separar el modelo generador (tratado como "proposer no fiable") de un verificador determinista empaquetado en el propio repositorio, con un layout de doble índice que permite cargar el modelo base en vLLM, SGLang y Transformers sin errores de claves inesperadas. No obstante, la información pública es escasa: la model card está truncada, no hay benchmarks y el propio autor reconoce que el modo "circuits" está en estado `pending bake`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (model_type `qwen3_5`); detalles de hidden_size, capas y vocab_size no disponibles en la informacion proporcionada |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona un calculo de KV a 8.192 tokens, pero no confirma el contexto maximo) |
| Tipos de cuantizacion | ninguno en el repositorio; solo safetensors en bfloat16 (51,75 GiB en 18 archivos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); indice dual: `model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `model.merged.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, de arquitectura transformer densa (model_type `qwen3_5`) con capacidades multimodales de entrada imagen-texto. Sobre ese base, el autor no reentrena ni modifica pesos: los 1199 tensores originales se conservan intactos y se acompañan de un shard separado `model-qwencoin-circuits.safetensors` (505,08 MiB, SHA-256 `140d1f59...`) con 252 tensores sin cuantizar. La model card describe cuatro "capas" de verificación Leanify/1: construcción de razonamiento con ledger SHA-256 de sentencias canónicas, elección de premisas y axiomas con comprobación de consistencia acotada, encuadre de problemas como juegos finitos con pagos racionales exactos, y criterios de solución con `nash_step` racional exacto más puertas de custodia BIP340.

No hay información sobre volumen de tokens de entrenamiento, composición del dataset, RLHF, DPO ni proceso de alineamiento del modelo base en la información proporcionada. La innovación declarada es el empaquetado "weight-resident": los circuitos de verificación viven dentro del repositorio como tensores, con un chat template propio (`qwen_hermes` / `qwen35_xml`) que incluye 50 herramientas Qwencoin y aichat.fyi y anclaje "mid-thought". El autor advierte explícitamente que cuantizar estos pesos a baja precisión rompería el consenso bit-exacto, de ahí que solo se distribuya en precisión completa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`).
- Tool calling / function calling con sintaxis XML explícita: `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Conjunto ampliado de 50 herramientas Qwencoin y aichat.fyi integradas en el chat template.
- Razonamiento agéntico multi-paso con anclaje "mid-thought" declarado por el autor.
- Verificación de cadenas de razonamiento mediante circuitos SHA-256 residentes en pesos (estado `pending bake`, sin manifiesto `qwencoin-circuits.json` en el repositorio).
- Comprobación de consistencia de axiomas y minimización con `select_axioms` (según la model card).
- Resolución de juegos finitos con pagos racionales exactos y `nash_step` compilado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado en la información proporcionada.

## Casos de uso

- Auditoría de cadenas de razonamiento en pipelines de agentes: el shard de circuitos propone verificar sentencias contra un ledger SHA-256, útil para entornos donde se exige trazabilidad byte a byte de las afirmaciones que sostienen una decisión.
- Asistentes conversacionales con tool calling estructurado: la sintaxis XML explícita y las 50 herramientas integradas permiten construir flujos donde el modelo invoca funciones de forma determinista y parseable.
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text del base, sirve para extracción y resumen de capturas, formularios o diagramas combinados con instrucciones textuales.
- Verificación de supuestos en sistemas de decisión: la capa de "premise & axiom choice" con `select_axioms` y retorno `no_pick` en empates puede emplearse para marcar decisiones que dependen de supuestos no admitidos explícitamente.
- Modelado de interacciones estratégicas: el `nash_step` con jerarquía `BestReply < Dominant < PureNash < MixedNash(k)` permite construir prototipos de análisis de juegos finitos con pagos racionales exactos.
- Custodia y votación en sistemas distribuidos: las puertas `BIP340` + `permitted(payload)` y `valid_vote` descritas en la model card apuntan a escenarios de firma y validación de payloads en flotas de nodos.
- Investigación sobre verificadores acoplados a pesos: útil como banco de pruebas para estudiar si empaquetar circuitos deterministas junto al modelo reduce alucinaciones en dominios acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un veredicto de cualificación de circuitos (`PASS`) y tablas de encaje en memoria (fit tier), sin métricas de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Pesos en bfloat16: 51,75 GiB; total con KV en fp16 a 8.192 tokens: 52,25 GiB (0,50 GiB de KV, sin contar el estado de atención lineal).
- GPU de 24 GB: no cabe en precisión completa.
- GPU de 36 GB: no cabe en precisión completa.
- Strix Halo de 128 GB (pool HIP medido de 107,87 GiB): sí cabe, según la tabla del autor.
- No hay GGUF ni otras cuantizaciones en el repositorio, por lo que no es posible reducir huella sin romper el consenso bit-exacto declarado.
- Despliegue: transformers y vLLM con safetensors; SGLang se menciona como compatible con el layout de índice dual.
- TensorFold para ROCm, MLX y MPS: anunciado como "coming", con PRs abiertos (#4, #5, #6) y sin que se haya generado ningún token desde ningún checkpoint según el propio autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.8-27B-Qwencoin | 27,78 B | no disponible | Apache 2.0 | safetensors bf16, 159 descargas | Incluye shard de circuitos de 505 MiB; solo precisión completa |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | Apache 2.0 (heredada) | safetensors, ecosistema amplio | Sin circuitos Qwencoin; cuantizable de forma estándar |
| Alternativas de ~27B densas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con otras familias de ~27B no puede completarse con rigor porque la información proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- La model card está truncada en la información disponible; faltan secciones clave como el veredicto completo de cualificación y detalles del entrenamiento.
- El modo "circuits" figura como `pending bake`: no hay manifiesto `qwencoin-circuits.json`, y el shard de circuitos no está cubierto por ningún manifiesto, lo que impide validar su correspondencia con el modelo.
- El propio autor declara que no se ha generado ningún token desde ningún checkpoint mediante TensorFold en ROCm, MLX o MPS.
- Solo se distribuye en bfloat16; no hay GGUF ni cuantizaciones, de modo que no cabe en GPU de consumo de 24 o 36 GB.
- Cuantizar los tensores de circuitos rompería el consenso bit-exacto según el autor, lo que limita el despliegue en producción a hardware de gama alta.
- Riesgo de alucinación: no cuantificado ni evaluado en la información disponible; el enfoque de verificación propuesto no está validado empíricamente de forma pública.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe conservarse (`LICENSE` con `sha256:bbedc3fda330...`); conviene revisar los términos del base Qwen3.8-27B por separado.
- La terminología de la model card (Qwencoin, Leanify, TensorFold, weight-resident circuits) proviene de un ecosistema propio del autor y no está avalada por documentación independiente en la información proporcionada.
- El repositorio tiene 159 descargas y 0 likes, lo que sugiere adopción muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- TensorFold (GitHub): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify en vivo: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
