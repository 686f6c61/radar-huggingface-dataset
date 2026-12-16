# zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp

## Resumen

Este repositorio contiene una cuantización de 4 bits en formato oQ4h (trellis-coded) del modelo Qwen4-35B-A3B en su variante sin rechazos (abliterated) publicada por OpenUncensored. El modelo original es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales, 3.000 millones activos, 256 expertos (8 activos), 40 capas, ventana de contexto de 1M de tokens, torre de visión y cabeza de predicción multi-token (MTP). La cuantización está pensada para ejecutarse en Apple Silicon mediante el runtime oMLX.

El build conserva la torre de visión sin cuantizar (BF16), la cabeza MTP actualizada de diciembre de 2026 ("1207") y la tabla de embeddings n-grama (PLE) en BF16 original en lugar de cuantizarla a 4 bits afines. Con ello, el modelo ocupa 63,4 GB en disco (41,0 GB corresponden a la tabla PLE y 0,9 GB a la torre de visión), pero con la opción de offload de PLE a SSD el consumo residente en memoria es de 22,0 GiB, el mismo que el build con tabla cuantizada.

La relevancia de esta ficha reside en que documenta un formato de cuantización no estándar (oQh v2, con pesos trellis-coded) que no puede cargarse con mlx-lm ni mlx-vlm de serie, y en que el modelo base ha sido modificado mediante ablación direccional para eliminar los mecanismos de rechazo, lo que tiene implicaciones importantes de licencia y de uso responsable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (sparse-attention indexer), capas DeltaNet, expertos compartidos, gated-residual mixers y tabla de embeddings n-grama por capa (PLE); incluye torre de visión y cabeza MTP |
| Parámetros totales | 35B (según el nombre del modelo base; el recuento no está verificado) |
| Parámetros activos | 3B (8 de 256 expertos) |
| Longitud de contexto | 1M tokens (según la model card del modelo original) |
| Tipos de cuantización | oQ4h trellis-coded: expertos enrutados t5 (23 capas) y t4 (17 capas); proyecciones de atención/DeltaNet, indexer, expertos compartidos y PLE key/value en t6; matrices pequeñas en 8-bit afín grupo 64; lm_head en 6-bit afín grupo 64; cabeza MTP en 4-bit/8-bit afín; PLE y torre de visión en BF16 |
| Idiomas soportados | Inglés (tag `en`); la calibración usó un dataset multilingüe con checo y código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX oQh v2, trellis-coded); requiere oMLX ≥ 0.8.6 con soporte oQh v2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts de 35B parámetros totales con 3B activos por token, 256 expertos enrutados (8 activos), 40 capas, ventana de contexto de 1M de tokens, torre de visión y cabeza de predicción multi-token (MTP). Incorpora mecanismos poco habituales como atención dispersa con indexer, capas DeltaNet, expertos compartidos, gated-residual mixers y una tabla de embeddings n-grama por capa (PLE). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Sobre el modelo original, OpenUncensored aplicó ablación direccional sobre 78 tensores residual-writer en las capas 8 a 33 para eliminar los rechazos, dejando el resto de pesos (incluida la cabeza MTP) idénticos byte a byte a los de Qwen. Posteriormente, zviratko cuantizó a oQ4h con calibración imatrix (dataset `oqe_code_multilingual`, 128 muestras de 512 tokens; 31.476 de 31.488 expertos vieron tokens de calibración, el 99,96%), rotación de Hadamard, grupo 64 y bfloat16. La cabeza MTP se sustituyó por la versión actualizada de Qwen ("Update MTP weights (1207)") cuantizada con los mismos parámetros, y la tabla PLE se restauró a su BF16 original copiado byte a byte. El build se realizó con un oMLX dev build del 10 de diciembre de 2026 (commit upstream a0d4cc78) en un M5 Max de 128 GB, apoyado en dos GPU CUDA alquiladas (RTX PRO 6000 y RTX 4090 en Runpod) mediante los helpers de búsqueda CUDA de oMLX; el proceso completo tardó 2 h 34 min frente a las 11 h estimadas en Mac solo.

## Capacidades

- Generación de texto en inglés con razonamiento y modo thinking (desactivable).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de visión conservada en BF16.
- Generación de código y matemáticas (la calibración y las pruebas incluyen GSM8K y código).
- Predicción multi-token (MTP) para decodificación especulativa, con cabeza actualizada de diciembre de 2026.
- Contexto largo de hasta 1M tokens según el modelo original.
- Comportamiento sin rechazos (abliterated): no aplica las negativas por política del modelo original.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está diseñado para oMLX en Mac con chip de la serie M; con offload de PLE a SSD ocupa 22,0 GiB residentes, lo que permite ejecutarlo en equipos de 32 GB o más sin cuantizar la tabla n-grama.
- Investigación sobre cuantización: sirve como referencia para comparar el efecto de cuantizar la tabla PLE (KL medio 0,020 con tabla BF16 frente a 0,081 con tabla 4-bit) en modelos MoE con embeddings n-grama.
- Evaluación de modelos abliterated: útil para estudiar cómo la ablación direccional de 78 tensores afecta al comportamiento y a la fidelidad respecto al modelo original.
- Procesamiento de documentos con imágenes: la torre de visión en BF16 permite tareas de image-text-to-text (descripción de imágenes, extracción de información de capturas o escaneos) manteniendo la calidad del modelo original en esa rama.
- Generación de código asistida localmente: el modelo conserva el rendimiento del base en código y matemáticas, y puede integrarse en flujos de trabajo de desarrollo que requieran privacidad total sin salida a la nube.
- Decodificación especulativa con MTP: la cabeza MTP permite acelerar la generación en oMLX, reduciendo la latencia en tareas de generación larga con contexto extenso.
- Experimentación con contexto de 1M tokens: para tareas de resumen o análisis de corpus largos, siempre que el hardware y el runtime lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas de fidelidad de la cuantización frente al modelo BF16 de origen:

| Métrica | oQ4h con tabla PLE BF16 | oQ4h con tabla PLE 4-bit |
|---|---|---|
| KL medio frente al BF16 propio | 0,020 | 0,081 |
| Memoria residente en oMLX (con offload PLE) | 22,0 GiB | 22,0 GiB |
| Tamaño en disco | 63,4 GB | 35,2 GB |
| Diferencia de precisión medible | Ninguna | Ninguna |

Las mediciones se realizaron el 13 de diciembre de 2026 en un M5 Max de 128 GB con oMLX dev build (commit 99817e05 con parches no fusionados, incluido jundot/omlx#6376), con MTP activado, offload de PLE a SSD, thinking desactivado y temperatura 0. Se usaron 40 prompts (24 de GSM8K y 16 mixtos, incluidos checo y código), decodificación greedy, 200 tokens y log-probabilidades top-20. Una repetición del mismo build dio 40/40 salidas idénticas.

## Requisitos de hardware

- VRAM/memoria residente: 22,0 GiB en oMLX con offload de PLE a SSD; sin offload, la tabla PLE añade 41,0 GB.
- Espacio en disco: 63,4 GB para los pesos completos.
- GPU recomendadas: Apple Silicon de la serie M (el build se probó en M5 Max de 128 GB); el formato oQh v2 es específico de oMLX y no se carga en mlx-lm ni mlx-vlm de serie.
- GPU CUDA: no se documenta ejecución en CUDA para este formato; las GPU CUDA (RTX PRO 6000, RTX 4090) solo se usaron durante la construcción de la cuantización.
- Opciones de despliegue: oMLX ≥ 0.8.6 con soporte oQh v2 (trellis-coded, jundot/omlx#6211). No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles; la model card menciona que la MTP está activada en las pruebas, pero no publica cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp) | 35B totales / 3B activos | 1M | oQ4h trellis + PLE BF16 | Apache 2.0 | Hugging Face, solo oMLX ≥ 0.8.6 |
| zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 35B / 3B | 1M | oQ4h trellis + PLE 4-bit | Apache 2.0 | Hugging Face, solo oMLX ≥ 0.8.6; 35,2 GB en disco, KL 0,081 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B | 1M | BF16 | Apache 2.0 | Hugging Face; modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B / 3B | 1M | BF16 | Apache 2.0 | Hugging Face; modelo original con rechazos |
| orcarouter/Qwen4-35B-A3B-abliterated (oQ6h) | 35B / 3B | 1M | oQ6h | no disponible | Mencionado en las tablas de resultados del autor; no se detallan sus cifras |

## Limitaciones y advertencias

- El modelo ha sido sometido a ablación direccional para eliminar los rechazos; puede generar contenido que el modelo original rechazaría, con los riesgos legales y de seguridad que ello implica en producción.
- La licencia Apache 2.0 se hereda del modelo Qwen original, pero la modificación abliterated puede afectar a las garantías y a la idoneidad para usos comerciales sensibles; conviene revisar la licencia del modelo base enlazada.
- El formato oQh v2 solo es compatible con oMLX ≥ 0.8.6; no funciona con mlx-lm, mlx-vlm, vLLM, llama.cpp, Ollama ni TGI.
- El modelo está etiquetado únicamente en inglés; el rendimiento en otros idiomas no está documentado, aunque la calibración incluyó checo.
- Sin offload de PLE a SSD, el consumo de memoria se dispara (41,0 GB adicionales), lo que limita su ejecución a equipos con mucha RAM.
- No hay benchmarks estándar publicados; las únicas métricas son de fidelidad de cuantización (KL) frente al BF16.
- Riesgo de alucinación no cuantificado en la información disponible.
- La cuantización de 4 bits en expertos enrutados (t4 en 17 capas) puede degradar tareas de razonamiento fino no cubiertas por las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Commit de actualización de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Build hermano con tabla PLE cuantizada: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Pull request de soporte oQh v2: https://github.com/jundot/omlx/pull/6211
- Pull request de helpers CUDA: https://github.com/jundot/omlx/pull/6304
- Pull request de parches de medición: https://github.com/jundot/omlx/pull/6376
