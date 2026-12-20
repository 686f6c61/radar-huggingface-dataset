# oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF

## Resumen

DFlash2 es un modelo borrador (*draft model*) en formato GGUF diseñado para decodificación especulativa sobre el modelo objetivo `google/gemma-4-26B-A4B-it`. Lo publica el usuario `oneiron-dev` y no es un modelo conversacional autónomo: su función es acelerar la inferencia del modelo Gemma 4 26B-A4B (un MoE de 26B parámetros totales con 4B activos) generando propuestas de tokens que el modelo objetivo verifica en paralelo dentro de `llama.cpp`.

La arquitectura del borrador es ligera: 5 capas, `block_size=16`, ventana deslizante de 2048 tokens y 6 *target taps*, con convoluciones causales agrupadas injertadas y un selector de candidatos *pairwise* de bajo rango atado (*tied*). Se entrenó a partir de `z-lab/gemma-4-26B-A4B-it-DFlash` con trayectorias *on-policy* en BF16 completo y destilación dispersa top-64, cubriendo modos estándar y *thinking*.

El dato clave para evaluar la ficha es que esta versión está marcada como **superseded**: el autor recomienda migrar a `oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF` (publicado el 2026-12-18), que alcanza 281 tok/s en una RTX 4090 (1,72x frente a decodificación plana y un 6,6 % más rápido que este DFlash2). La licencia es Apache 2.0 y los pesos del repositorio suman unos 953,8 M de parámetros en 5,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model: 5 capas, block_size=16, 6 target taps, ventana deslizante 2048, convoluciones causales agrupadas injertadas |
| Parametros totales | 953.794.816 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; el modelo objetivo sí lo es) |
| Longitud de contexto | no disponible de forma explícita; ventana deslizante de 2048 en el borrador, contexto de servicio de 4096 en los benchmarks |
| Tipos de cuantizacion | Q4_0_D2, Q4_0-mix, con variantes VocaTrim d2t-65K/98K/131K en Q4_0 y Q8_0; selector y convoluciones en F16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El borrador implementa el esquema DFlash2 de decodificación especulativa: predice bloques de hasta 16 tokens que el modelo objetivo valida en una sola pasada. Consta de 5 capas con ventana deslizante de 2048, 6 *target taps* que inyectan representaciones intermedias del modelo objetivo y convoluciones causales agrupadas injertadas sobre el borrador base. Incluye escalado de embeddings de Gemma 4 (`sqrt(2816)`), *softcapping* de logits a 30,0 y un selector de candidatos *pairwise* de bajo rango atado.

El entrenamiento parte de `z-lab/gemma-4-26B-A4B-it-DFlash` (calentamiento) y continúa con trayectorias *on-policy* en BF16 completo en modos de chat estándar y *thinking*, más destilación dispersa top-64 en BF16 ajustada a las profundidades de verificación del MoE. Las variantes VocaTrim reducen el vocabulario del borrador (65K, 98K y 131K entradas) preservando caracteres atómicos, lo que reduce el coste de la cabeza de salida.

## Capacidades

- Generación especulativa de tokens para el modelo objetivo `google/gemma-4-26B-A4B-it`; no es un modelo conversacional por sí mismo.
- Aceleración de decodificación en `llama.cpp` upstream mediante `--spec-type draft-dflash2`, sin parches de motor ni cambios en el cliente.
- Soporte de modos de chat estándar y *thinking* del modelo objetivo (etiquetas think) durante el entrenamiento del borrador.
- Compatibilidad con decodificación voraz y con muestreo no voraz (`--spec-draft-sampling greedy` o `probabilistic`).
- Integración con cabezas VocaTrim (d2t-65K, d2t-98K, d2t-131K) para reducir el coste del vocabulario.
- Idiomas del modelo objetivo: inglés y japonés (según metadatos); el borrador no añade capacidades lingüísticas propias.
- No soporta tool calling, agentes ni visión por sí mismo; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Servicio de inferencia local de Gemma 4 26B-A4B en una RTX 4090: cargando el borrador con `-md` junto al objetivo `UD-Q4_K_M`, se obtiene 1,60x de velocidad frente a decodificación plana (252,30 tok/s ponderados) con 18.588 MiB de VRAM pico, lo que permite servir el MoE en una GPU de consumo.
- Generación de código asistida en IDE o CI: la categoría *coding* alcanza 313,69 tok/s (1,984x) y longitud aceptada media de 3,77 tokens, útil para completado de código de baja latencia en pipelines de revisión.
- Extracción estructurada de datos: la categoría *extraction* logra 370,81 tok/s (2,391x) y 4,43 tokens aceptados, adecuada para parsear documentos y formularios en lote.
- Razonamiento matemático y STEM en local: *math* alcanza 396,25 tok/s (2,553x) y *stem* 238,73 tok/s (1,498x), escenarios donde la decodificación especulativa rinde más por la alta previsibilidad del texto.
- Evaluación de modelos en entornos con presupuesto de GPU: permite comparar configuraciones de cuantización del objetivo con un borrador de solo 1,5 GB de sobrecoste de VRAM.
- Servicio multiusuario con muestreo no voraz: con `T=1.0`, `top_p=0.95`, `top_k=64` y `--spec-draft-sampling greedy` se mantiene 1,553x frente a plano (246,81 tok/s), válido para chat con temperatura.
- Referencia histórica de ingeniería: útil para reproducir los benchmarks de la model card o comparar DFlash2 frente a MTP y ngram-mod en el mismo hardware.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 4090, `llama.cpp` upstream, `question.jsonl` con 80 prompts MT-Bench, decodificación voraz, `-c 4096`, KV cache `q8_0`, `--spec-draft-n-max 6`):

| Arm | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 157,51 | baseline | — |
| `ngram-mod` | 158,82 | 1,008x | — |
| Unsloth MTP Q8_0 | 259,87 | 1,650x | 3,22 |
| Anbeeld DFlash v1 Q4_K_M | 166,99 | 1,060x | 2,65 |
| DFlash2 Q4_0_D2 (262K full) | 244,06 | 1,550x | 2,83 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 252,30 | 1,602x | 2,99 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-131K Q4_0 | 249,41 | 1,584x | 3,02 |

Desglose por categoría del brazo ganador (d2t-98K Q4_0):

| Categoría | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 313,69 | 1,984x | 3,77 |
| extraction | 370,81 | 2,391x | 4,43 |
| humanities | 204,69 | 1,283x | 2,40 |
| math | 396,25 | 2,553x | 4,87 |
| reasoning | 271,93 | 1,706x | 3,26 |
| roleplay | 193,67 | 1,245x | 2,27 |
| stem | 238,73 | 1,498x | 2,81 |
| writing | 205,15 | 1,311x | 2,39 |

Comprobación con muestreo no voraz (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts MT-Bench): plano 158,90 tok/s; borrador ganador con `--spec-draft-sampling greedy` 246,81 tok/s (1,553x, 2,92 tokens aceptados); con `probabilistic` 233,42 tok/s (1,469x, 2,78 tokens aceptados).

VRAM pico con objetivo `UD-Q4_K_M`, borrador ganador y KV cache `q8_0`: 18.588 MiB (objetivo solo: 17.028 MiB; sobrecoste del borrador: 1.560 MiB).

## Requisitos de hardware

- VRAM estimada: 18.588 MiB en pico con objetivo `gemma-4-26B-A4B-it-UD-Q4_K_M`, borrador ganador y KV cache `q8_0` a `-c 4096`; el borrador añade 1.560 MiB sobre los 17.028 MiB del objetivo.
- GPU recomendada: RTX 4090 (24 GB) es el hardware de referencia de todos los benchmarks; GPUs con 24 GB o más son necesarias para el objetivo en Q4_K_M.
- No cabe en GPUs de consumo de 16 GB con esta configuración; requeriría cuantizaciones más agresivas del objetivo no documentadas en la ficha.
- Despliegue: `llama.cpp` upstream con soporte `--spec-type draft-dflash2`; ejemplo con `llama-server -m ... -md ... -ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 6 --spec-draft-p-min 0`.
- Descarga de pesos: `hf download oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF gemma-4-26B-A4B-it-dflash2-Q4_0_D2-d2t98k-Q4_0.gguf` (724.085.440 bytes, SHA-256 `a80d2cc0190ea1ec14a587d66830ef03bffa26853bd9aa4bdb9ff0cc112066bd`).
- Throughput de referencia: 252,30 tok/s ponderados (1,602x sobre plano) en RTX 4090 con el brazo ganador.
- vLLM, Ollama y TGI no están documentados como soportados para este borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Rendimiento (RTX 4090, mismo test) | Licencia | Estado |
|---|---|---|---|---|---|
| DFlash2 (este) | Borrador DFlash2 | 953,8 M | 252,30 tok/s (1,602x) | apache-2.0 | Superseded |
| gemma-4-26B-A4B-it-MTP-v1-GGUF | Borrador MTP | no disponible | 281 tok/s (1,72x) | no disponible | Recomendado por el autor |
| Unsloth MTP Q8_0 | Borrador MTP | no disponible | 259,87 tok/s (1,650x) | no disponible | Referencia pública |
| Anbeeld DFlash v1 Q4_K_M | Borrador DFlash v1 | no disponible | 166,99 tok/s (1,060x) | no disponible | Referencia pública |
| ngram-mod | Borrador n-grama | no aplica | 158,82 tok/s (1,008x) | no disponible | Línea base |

Nota de la propia model card: las comparaciones entre DFlash2 y MTP-v1 no son *like-for-like* (distintos conjuntos de test o medidas); dentro del mismo test, MTP-v1 supera a DFlash2 en un 6,6 %.

## Limitaciones y advertencias

- **Versión obsoleta**: la model card marca explícitamente el release como *superseded* y recomienda `oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF` (281 tok/s, 1,72x, 6,6 % más rápido). No usar en producción nueva.
- No es un modelo autónomo: requiere el objetivo `google/gemma-4-26B-A4B-it` y `llama.cpp` upstream con `--spec-type draft-dflash2`; no funciona en vLLM, Ollama ni TGI según la información disponible.
- Los benchmarks se midieron con decodificación voraz; con muestreo no voraz la aceleración baja a 1,553x (greedy draft) o 1,469x (probabilístico).
- La aceleración depende de la categoría: *roleplay* (1,245x) y *humanities* (1,283x) rinden muy por debajo de *math* (2,553x) o *extraction* (2,391x).
- El sobrecoste de VRAM del borrador (1.560 MiB) puede impedir el despliegue en GPUs de 24 GB con contextos o cuantizaciones del objetivo más exigentes.
- Idiomas declarados: inglés y japonés; no hay evidencia de soporte multilingüe adicional.
- Licencia Apache 2.0 en los pesos del borrador; el uso comercial del modelo objetivo Gemma 4 depende de los términos de Google, no cubiertos en esta ficha.
- Riesgo de alucinación y sesgos: no evaluados en la model card; el borrador no genera contenido final por sí mismo, pero puede degradar la calidad si la verificación del objetivo acepta tokens erróneos.
- Solo 0 *likes* y 2.423 descargas en el Hub; sin revisión comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-GGUF
- Versión recomendada (MTP-v1): https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF
- Modelo base objetivo: https://huggingface.co/google/gemma-4-26B-A4B-it
- Borrador DFlash original de z-lab: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Cuantización del objetivo usada en los benchmarks: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
