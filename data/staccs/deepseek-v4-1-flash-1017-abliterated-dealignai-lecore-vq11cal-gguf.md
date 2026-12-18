# staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF

## Resumen

`staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF` es una cuantización GGUF en formato vectorial propietario (`lecore-vq11cal`) de un modelo MoE derivado de DeepSeek V4.1 Flash, publicado por el usuario `staccs`. El modelo base es `dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8`, una versión "abliterated" (sin los mecanismos de rechazo habituales) del modelo original. El repositorio ocupa 319,8 GB y el archivo de pesos principal pesa 103,43 GB (96,32 GiB), con 106.804.403.562 parámetros totales según los metadatos del Hub.

El interés de esta ficha es doble: por un lado, documenta una cuantización extrema de un modelo MoE de gran tamaño pensada para ejecutarse en hardware con memoria unificada (Radeon 8060S con 128 GB); por otro, advierte de que el formato `lecore-vq11cal` no es compatible con `llama.cpp` estándar y requiere un servidor específico (`ds4-server` de `staccs/ds4-winhip`) más shards adicionales de Engram de unos 203 GB. El autor describe el estado como "open bake", con circuitos sin validar y sin manifiesto de circuitos incluido.

La relevancia práctica es limitada pero concreta: es un caso de estudio de cuantización por cuantización vectorial (VQ) aplicada a un MoE de ~107B parámetros, con métricas de fidelidad frente al modelo fuente (PPL 2,817 a 2k de contexto, acuerdo top-1 del 80,2 %). No es un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repositorio; detalles de capas y expertos no disponibles) |
| Parametros totales | 106.804.403.562 (~106,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan evaluaciones a 2k y 16k; el contexto máximo oficial no se indica) |
| Tipos de cuantizacion | `lecore-vq11cal` (cuantización vectorial propietaria, "lecore VQ") |
| Idiomas soportados | inglés (`language: en` en la model card; el campo de idiomas del Hub aparece como no disponible) |
| Licencia | MIT |
| Formato de pesos | GGUF (un único archivo de 103,43 GB) + `model-qwencoin-circuits.safetensors` sin manifiesto |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), según las etiquetas del repositorio. No se dispone de información sobre el número de capas, el número de expertos, el número de expertos activos por token, la dimensión de atención ni la ventana de contexto nativa. Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, ni sobre si se aplicó RLHF o DPO. La model card no incluye información de entrenamiento del modelo original; solo describe el proceso de cuantización.

La innovación técnica destacable es el esquema de cuantización vectorial `lecore-vq11cal`, que sustituye la cuantización escalar habitual por una cuantización vectorial con calibración. El autor reporta métricas de fidelidad frente al modelo fuente (FP8 sin cuantizar) sobre WikiText-2: perplejidad 2,817 a 2k de contexto y 2,936 a 16k; KL media frente al fuente de 0,587 (2k) y 0,584 (16k); acuerdo top-1 del 80,2 % (2k) y 78,6 % (16k); y masa de tokens "basura" en los 1.233 ids reservados del tokenizador del orden de 2,10e-07 de media. Como comparación, el autor cita una build anterior sin calibrar (`lecore-vq10sh12`) con PPL 3,615 y acuerdo top-1 del 74,5 %. El proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) fue realizado por `dealignai` sobre el modelo original, no por `staccs`.

## Capacidades

- Generación de texto en inglés, con modo de razonamiento configurable (la model card recomienda desactivarlo para uso con agentes).
- Razonamiento multi-paso y uso en frameworks de agentes: la model card incluye configuración de ejemplo para Hermes Agent y una API compatible con OpenAI en `http://127.0.0.1:8008/v1`.
- Tool calling y function calling: se menciona el uso con frameworks de agentes y "long tool turns", aunque no se detalla el soporte formal de esquemas de herramientas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modelo "uncensored"/abliterated: sin los mecanismos de rechazo del modelo original, lo que implica que puede generar contenido que el modelo base rechazaría.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Investigación sobre cuantización vectorial: el repositorio sirve como referencia para estudiar el impacto de la cuantización VQ en un MoE de ~107B parámetros, con métricas de fidelidad publicadas (PPL, KL, acuerdo top-1) frente al modelo fuente.
- Evaluación de modelos abliterated: útil para estudiar el efecto de la eliminación de direcciones de rechazo sobre el comportamiento del modelo, comparando con el modelo base sin abliterar.
- Despliegue en hardware con memoria unificada: el autor lo ejecuta en una Radeon 8060S con 128 GB de memoria unificada mediante `ds4-server`; es un caso de uso de inferencia local de un MoE grande fuera de GPUs de datacenter.
- Experimentación con agentes en local: la model card documenta integración con Hermes Agent y una API compatible con OpenAI, con recomendaciones de muestreo (temperatura 0,6, top_p 0,95, min_p 0,05) y límite de tokens de salida (4096) para evitar bucles de repetición.
- Reproducción de benchmarks de fidelidad de cuantización: las métricas sobre WikiText-2 permiten comparar builds de cuantización del mismo modelo base.
- Pruebas de robustez de tokenizadores: las métricas de "junk mass" sobre ids reservados documentan un problema concreto (generación de tokens `place_holder_no_*` bajo temperatura 1,0 sin truncado en prompts de 14k+) que puede servir como caso de estudio de fallos de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización frente al modelo fuente sobre WikiText-2:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad | 2,817 | 2,936 |
| KL media vs fuente | 0,587 | 0,584 |
| KL mediana vs fuente | 0,047 | 0,093 |
| Acuerdo top-1 con fuente | 80,2 % | 78,6 % |
| Masa basura en ids reservados (media) | 2,10e-07 | 2,44e-07 |
| Masa basura en ids reservados (max) | 7,66e-05 | 8,23e-05 |
| Masa de escape fuera del top-50 fuente | 0,0359 | 0,0316 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,681 | 0,627 |

Como referencia, la build anterior sin calibrar (`lecore-vq10sh12`) reporta PPL 3,615, KL media 0,797, KL mediana 0,195 y acuerdo top-1 del 74,5 % a 2k.

## Requisitos de hardware

- VRAM/memoria para inferencia: 96,32 GiB de pesos (96,95 GiB totales según la tabla del autor). El autor indica que no cabe en 24 GB ni en 36 GB, y que sí cabe en 128 GB (Strix Halo).
- Además de los pesos, el autor indica que se necesitan unos 203 GB adicionales de shards de Engram.
- GPU recomendadas: el autor solo ha medido en una Radeon 8060S (gfx1151, HIP SDK 7.2, 128 GB de memoria unificada). No hay datos de ejecución en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo con 24 GB (RTX 4090, etc.).
- Opciones de despliegue: únicamente `ds4-server` de `staccs/ds4-winhip` (API compatible con OpenAI en el puerto 8008). No es compatible con `llama.cpp` estándar. Los loaders para ROCm, MLX y MPS están en PRs abiertos de TensorFold y, según el autor, aún no han generado tokens desde ningún checkpoint.
- Latencia y throughput: medidos en la build anterior (`vq10sh12`) sobre Radeon 8060S: prefill 135-190 tok/s, decode 14-17 tok/s. La carga tarda unos 6 minutos hasta la primera respuesta (copia de pesos más ~110 s de warm-up de kernels y grafos). Se sirve una petición a la vez; la segunda se encola.
- Muestreo recomendado: temperatura 0,6, top_p 0,95, min_p 0,05; razonamiento desactivado para agentes. Con temperatura 1,0 sin truncado se produce "word salad" en prompts de 14k+.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoría. La única comparación documentada es con otra build de cuantización del mismo modelo base:

| Modelo | Parametros | Contexto | PPL (2k) | Acuerdo top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `lecore-vq11cal` (este) | ~106,8B | no disponible | 2,817 | 80,2 % | MIT | GGUF, solo `ds4-server` |
| `lecore-vq10sh12` (build anterior) | ~106,8B | no disponible | 3,615 | 74,5 % | MIT | GGUF |
| Modelo fuente FP8 (`dealignai/...-UNCENSORED-FP8`) | no disponible | no disponible | referencia | 100 % | no disponible | FP8 |

No hay comparación con otros modelos MoE de tamaño similar (por ejemplo, DeepSeek V3/R1 originales) en la información proporcionada.

## Limitaciones y advertencias

- El formato `lecore-vq11cal` no es compatible con `llama.cpp` estándar ni con las herramientas habituales de GGUF; requiere `ds4-server` y shards adicionales de Engram (~203 GB).
- El autor marca el estado como "open bake": los circuitos no están validados en los pesos de este commit y no hay manifiesto `qwencoin-circuits.json`; el archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto.
- Los loaders para ROCm, MLX y MPS están en PRs abiertos y no han generado tokens desde ningún checkpoint.
- Modelo "abliterated"/"uncensored": no aplica los mecanismos de rechazo del modelo original, con los riesgos de contenido que ello implica en producción.
- Idioma limitado al inglés.
- Riesgo de bucles de repetición: el autor documenta un caso de 19,5k tokens en 22 minutos sin límite de salida; recomienda fijar `max_tokens` a 4096.
- Con temperatura 1,0 y sin truncado se produce "word salad" y aparición de tokens reservados (`place_holder_no_362`) en prompts de 14k+.
- La cuantización introduce degradación medible: acuerdo top-1 del 80,2 % frente al modelo fuente a 2k, y del 78,6 % a 16k.
- El modelo base es una versión modificada de DeepSeek V4.1 Flash; no se dispone de información sobre el modelo original ni sobre su licencia más allá de la MIT declarada en este repositorio.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar la calidad del modelo en tareas concretas.
- Los enlaces de la búsqueda web encontrados corresponden a un juego de cartas llamado STACCS y no guardan relación con este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Build anterior de cuantización: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Servidor de inferencia: https://huggingface.co/staccs/ds4-winhip
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (mencionada en la model card): https://fullstacc.fun
