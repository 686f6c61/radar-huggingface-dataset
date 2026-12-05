# tiny-random/ergo-dspark

## Resumen

`tiny-random/ergo-dspark` es un modelo borrador (*draft*) de decodificación especulativa de inicialización aleatoria, publicado por la cuenta `tiny-random` y derivado de `Amazon-FMR/Ergo-dspark`. No es un modelo de lenguaje autónomo: carece de embeddings de tokens y de cabeza LM, y su única función es servir como draft en un esquema de decodificación especulativa DSPARK junto a un modelo objetivo (*target*), en este caso el también diminuto `tiny-random/ergo-bf16`. Su propósito es exclusivamente de prueba y depuración de la infraestructura de inferencia, no la generación de texto útil.

El checkpoint contiene 5.441.417 parámetros en BF16 (10,89 MB en un único `model.safetensors`), frente a los 3,24B parámetros del draft original de Ergo. La arquitectura es un transformer de 4 capas con dimensión oculta 128 y FFN 256, atención con 8 cabezas Q y 4 KV de dimensión 64, y una proyección `fc` de [128, 512] que concatena cuatro estados ocultos de 128 dimensiones extraídos de las capas 0, 1, 2 y 3 del target diminuto. Mantiene el contrato del draft original: tamaño de bloque 8, token de máscara 4, rango de Markov 8 con cabeza vanilla y cabeza de confianza con características de Markov.

Su relevancia es acotada pero clara para ingeniería de sistemas de inferencia: permite verificar de extremo a extremo el contrato de características entre target y draft, la captura de grafos CUDA y la ruta de verificación de DSPARK en SGLang sin necesidad de cargar un modelo de miles de millones de parámetros. El ejemplo de uso del autor fue validado en una GPU H20 con una PR concreta de SGLang, lo que lo convierte en una pieza de *testing* reproducible para pipelines de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (draft de decodificación especulativa DSPARK), 4 capas, hidden 128, FFN 256 |
| Parametros totales | 5.441.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como modelo autónomo; el ejemplo de servicio usa `--context-length 2048` en el target |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Cabeza de atención | 8 Q / 4 KV, head_dim 64 |
| Proyección `fc` | [128, 512] (concatenación de 4 estados ocultos de 128) |
| Capas objetivo capturadas | [0, 1, 2, 3] × 128 |
| Tamaño de bloque / token de máscara | 8 / 4 |
| Rango de Markov / tipo de cabeza | 8 / vanilla |
| Cabeza de confianza | Activada con características de Markov |
| Vocabulario / vocabulario del draft | 262.144 / 262.144 (compartido con el target) |
| Embedding y LM head | Ausentes (se toman del target) |
| Modelo base | Amazon-FMR/Ergo-dspark |
| Target asociado | tiny-random/ergo-bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer diminuto diseñado como *draft model* para decodificación especulativa con el algoritmo DSPARK. Consta de 4 capas con dimensión oculta 128 y FFN de 256, atención con 8 cabezas de consulta y 4 de clave/valor con dimensión de cabeza 64. La pieza clave es la proyección `fc` de [128, 512], cuya entrada es la concatenación de cuatro estados ocultos de 128 dimensiones capturados de las capas 0, 1, 2 y 3 del target `tiny-random/ergo-bf16`. El draft conserva el tamaño de bloque 8, el token de máscara 4, un rango de Markov de 8 con cabeza vanilla y una cabeza de confianza con características de Markov, replicando el contrato del draft original de Ergo a escala reducida.

No hay entrenamiento: el checkpoint está inicializado aleatoriamente, tal como declara el autor. Por tanto, no existen datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO que reportar. La innovación técnica no reside en el aprendizaje sino en la fidelidad del contrato de interfaz: el draft no es cargable como LM causal independiente, no tiene embedding ni cabeza de salida, y su `fc` espera exactamente la concatenación de cuatro estados ocultos de 128 dimensiones del target. Esto permite validar en SGLang el flujo completo de decodificación especulativa (captura de características, proyección, verificación y captura de grafos CUDA) con un checkpoint de 10,89 MB.

## Capacidades

- No genera texto de forma autónoma: carece de embedding de tokens y de LM head, por lo que no puede usarse como modelo causal estándar.
- Actúa exclusivamente como draft de decodificación especulativa DSPARK junto a un target compatible (`tiny-random/ergo-bf16`).
- Reproduce el contrato de características target-draft del Ergo original a escala diminuta: captura de capas [0, 1, 2, 3] × 128 y proyección `fc` [128, 512].
- Incluye cabeza de confianza con características de Markov y rango de Markov 8, igual que el draft de referencia.
- Comparte tokenizador y cabeza de salida con el target (vocabulario 262.144).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso por sí mismo.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- Los tokens especulativos y las tasas de aceptación no son significativos al ser pesos aleatorios; su utilidad es verificar que la infraestructura carga, verifica y captura grafos.

## Casos de uso

- Validación de integración de DSPARK en SGLang: sirve para comprobar que el motor carga el par target-draft, que la proyección `fc` consume los cuatro estados ocultos del target y que la verificación especulativa se ejecuta sin errores.
- Pruebas de regresión en CI de infraestructura de inferencia: al ocupar 10,89 MB, permite ejecutar tests de decodificación especulativa en cada PR sin reservar GPUs de gran memoria.
- Depuración de captura de grafos CUDA: el ejemplo del autor verifica que los grafos CUDA se capturan correctamente con las rutas Triton de atención y MoE.
- Verificación de contratos de características entre versiones de target y draft: útil para comprobar compatibilidad de dimensiones (capas objetivo, anchura de `fc`, tamaño de bloque, token de máscara) antes de desplegar drafts reales.
- Pruebas de compatibilidad de drivers y librerías CUDA: el autor documenta el uso de una librería de compatibilidad CUDA 13 en `LD_LIBRARY_PATH` para hosts con drivers anteriores (nodos R535), lo que lo hace útil para validar entornos heterogéneos.
- Formación y onboarding de ingenieros: permite entender el flujo target-draft de decodificación especulativa con un checkpoint mínimo y trazable (incluye `.meta/create_model.py`, `.meta/model.log` y `.meta/env.json`).
- Benchmarking de sobrecarga del motor: sirve para medir el coste fijo de SGLang al servir un par especulativo, aislando el efecto de los pesos del rendimiento del algoritmo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que, al ser un checkpoint inicializado aleatoriamente, los tokens especulativos y las tasas de aceptación no son significativos; la validación se limita a comprobar que el contrato de características carga, que la verificación se ejecuta y que los grafos CUDA se capturan.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el checkpoint pesa 10,89 MB en BF16. La memoria real la determina el target `tiny-random/ergo-bf16` y el motor SGLang.
- GPU recomendadas: el autor validó el ejemplo en una NVIDIA H20 con SGLang PR #54467 (`d87fc00dc1bcc9593d9221ca3283ce597e580fc4`), grafos CUDA por defecto y rutas Triton de atención y MoE.
- GPU de consumo: cabe en cualquier GPU consumer moderna (RTX 4090, RTX 3090, etc.) siempre que el target diminuto también quepa; el cuello de botella es el motor, no los pesos del draft.
- Opciones de despliegue: SGLang con `--speculative-algorithm DSPARK` y `--speculative-draft-model-path tiny-random/ergo-dspark`. No es compatible con llama.cpp, Ollama ni TGI como modelo autónomo.
- Requisito de entorno: en hosts con drivers anteriores a CUDA 13 (por ejemplo, nodos R535), colocar primero una librería de compatibilidad CUDA 13 en `LD_LIBRARY_PATH`.
- Latencia y throughput: no disponibles; no tienen sentido sin un target entrenado y con pesos aleatorios en el draft.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/ergo-dspark | 5,44M | no disponible (target a 2048 en el ejemplo) | Draft DSPARK para tiny-random/ergo-bf16 | no disponible | Hugging Face |
| Amazon-FMR/Ergo-dspark | 3,24B (checkpoint) | no disponible | Draft DSPARK para Amazon-FMR/Ergo | no disponible | Hugging Face |
| tiny-random/ergo-bf16 | no disponible | 2048 en el ejemplo | Target diminuto para pruebas | no disponible | Hugging Face |

La comparación relevante es con el draft original de Ergo: misma estructura funcional (bloque 8, máscara 4, Markov 8, cabeza de confianza, vocabulario 262.144), pero reducido de 5 capas / 8.192 hidden / 16.384 FFN a 4 capas / 128 hidden / 256 FFN, y de 64 Q / 8 KV con head_dim 128 a 8 Q / 4 KV con head_dim 64. No se dispone de datos de benchmarks ni de licencia para ninguno de los tres.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: no produce salidas coherentes ni tokens especulativos útiles; no debe usarse en producción.
- No es un modelo de lenguaje autónomo: no tiene embedding ni LM head y su `fc` espera la concatenación de cuatro estados ocultos de 128 dimensiones del target `tiny-random/ergo-bf16`.
- Acoplado a un target concreto: solo funciona con targets cuya interfaz coincida con las capas [0, 1, 2, 3] × 128 y la proyección `fc` [128, 512].
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o consultar el repo del modelo base.
- Idiomas no disponibles: sin aplicación lingüística real.
- Dependencia de una versión concreta de SGLang (PR #54467) y de las rutas Triton de atención y MoE; cambios en el motor pueden romper la compatibilidad.
- Requiere gestión explícita de compatibilidad CUDA 13 en hosts con drivers antiguos.
- Riesgo de confusión: el nombre y la estructura pueden llevar a intentar cargarlo como LM causal, lo que fallará.
- Generado por DeepSeek-V4.1-Flash según la model card; conviene revisar el script `.meta/create_model.py` antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/ergo-dspark
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Target asociado: https://huggingface.co/tiny-random/ergo-bf16
- Script de creación: https://huggingface.co/tiny-random/ergo-dspark/blob/main/.meta/create_model.py
- Estructura del modelo: https://huggingface.co/tiny-random/ergo-dspark/blob/main/.meta/model.log
- Entorno: https://huggingface.co/tiny-random/ergo-dspark/blob/main/.meta/env.json
- Pesos: https://huggingface.co/tiny-random/ergo-dspark/blob/main/model.safetensors
- SGLang PR #54467: no disponible como URL en la informacion proporcionada (commit `d87fc00dc1bcc9593d9221ca3283ce597e580fc4`)
