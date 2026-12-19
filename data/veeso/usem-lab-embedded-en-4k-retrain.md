# veeso/usem-lab-embedded-en-4k-retrain

## Resumen

`veeso/usem-lab-embedded-en-4k-retrain` es un modelo de embeddings estáticos en inglés basado en la librería model2vec, desarrollado por el autor veeso como parte de un estudio interno (µSEM Lab) asociado a la issue veeso/esp-agent#117. No es un lanzamiento oficial, sino un experimento controlado para responder a una pregunta concreta: si reentrenar las filas de un vocabulario de 4.000 entradas lo hace utilizable en un sistema de enrutamiento por comandos.

El modelo parte de `veeso/usem-lab-embedded-en-vocab-size` y se entrena sobre el split de entrenamiento del dataset `veeso/usem-lab-en-splits`, usando `BAAI/bge-base-en-v1.5` como profesor para las columnas añadidas. Se evaluaron tres formas (4.000×128, 8.000×64 y 4.000×64) con una rejilla de 12 recetas de ajuste fino.

El veredicto del propio autor es negativo: el vocabulario de 4.000 entradas se descarta porque no supera los límites de enrutamiento y acciones erróneas en validación ni en test, y tampoco cumple dos límites de placa (heap pico y latencia de búsqueda en caliente). Su interés es principalmente documental y metodológico, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec), sin capas transformer en inferencia |
| Parametros totales | No disponible en número de parámetros; el paquete empaquetado ocupa 587.820 bytes (INT8 por fila) para la forma 4.000×128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings estáticos, no generativo) |
| Tipos de cuantizacion | INT8 por fila (formato empaquetado `packed.bin` versión 3); los ficheros fuente son float32 (`v4k-f32`, `v8k-f32`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería model2vec) y `packed.bin` versión 3 generado por `esp-agent-pack` |

## Arquitectura y entrenamiento

El modelo es un conjunto de embeddings estáticos: una tabla de vectores por token, sin atención ni capas profundas en tiempo de inferencia. La forma principal evaluada, `v4k-d128`, tiene 4.000 entradas de 128 dimensiones; las 64 primeras columnas provienen de `v4k-f32` y las 64 restantes se destilan del profesor `BAAI/bge-base-en-v1.5` mediante PCA y ponderación SIF, escaladas por un factor de 13,171 respecto a la norma media del bloque copiado. Las filas especiales (`[PAD]`, `[UNK]`, `[CLS]`, `[SEP]`, `[MASK]`) tienen columnas añadidas a cero. Se comparan también `v8k-d64` (8.000×64, control) y `v4k-d64` (4.000×64, diagnóstico).

El ajuste fino sigue la receta del estudio C3 con `MultipleNegativesRankingLoss`, batch de 2.048, semilla 42 y entrenamiento en CPU. Se probaron dos modos de incorporar negativos de entrenamiento: `triplet` (un negativo duro por par) y `margin` (añade `ContrastiveLoss` que empuja cada comando negativo por debajo del umbral de enrutamiento, distancia coseno 0,8). La rejilla fija mode × rate (0,05, 0,2, 1,0) × epochs (1, 3) da 12 recetas, más seis ejecuciones `none` como referencia. Ninguna receta cumplió el criterio de validación; el fallback seleccionó `triplet`, rate 0,2, 3 epochs.

## Capacidades

- Generación de embeddings estáticos para texto en inglés, orientados a búsqueda por similitud coseno y enrutamiento de comandos.
- Recuperación de vecinos cercanos (métrica Hit@3 reportada en la evaluación).
- Clasificación/enrutamiento de comandos mediante umbral de distancia coseno (0,8 en la configuración `margin`).
- No es un modelo generativo: no produce texto, no razona, no escribe código ni hace matemáticas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (solo inglés).
- Sin modo de pensamiento, visión ni audio.
- Diseñado para despliegue embebido de bajo consumo (formato empaquetado INT8 por fila, ~588 KB para la forma 4.000×128).

## Casos de uso

- Enrutamiento de comandos en un agente embebido: el modelo asigna un embedding a la instrucción del usuario y lo compara por coseno con los vectores de comandos conocidos; si la distancia supera el umbral, se descarta la acción. Es el escenario para el que se diseñó, aunque el propio autor concluye que esta variante de 4.000 entradas no cumple los límites de precisión.
- Búsqueda semántica de bajo coste en dispositivos con memoria muy limitada: al ocupar menos de 600 KB en INT8, puede cargarse en microcontroladores o sistemas con heap restringido, siempre que la precisión de Hit@3 (~66% en test para la mejor receta) sea aceptable.
- Clasificación rápida de intenciones en pipelines de texto en inglés: sustituye a un modelo transformer cuando la latencia importa más que la precisión, con la advertencia de que la tasa de acciones erróneas medida (21 en test frente a 10 de la referencia C3) es alta.
- Filtrado previo (pre-retrieval) en un sistema RAG: usar los embeddings estáticos para descartar candidatos evidentemente irrelevantes antes de pasar por un reranker más pesado.
- Deduplicación y agrupamiento de textos cortos en inglés: agrupar consultas o registros por similitud coseno con un coste computacional mínimo.
- Referencia metodológica para experimentos de destilación de vocabulario: el repositorio documenta la rejilla de recetas, el criterio de selección y los resultados de validación, útil para replicar o criticar el protocolo.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del estudio (validación y test sobre el dataset `veeso/usem-lab-en-splits`), no benchmarks estándar como MMLU o HumanEval.

Validación con INT8 por fila (extracto de la rejilla; la tabla completa está en `runs.jsonl`):

| Modo | Rate | Epochs | 4k-d128 wrong | routing | Hit@3 | 8k-d64 wrong | routing | Hit@3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| triplet | 0,05 | 1 | 20 | 21,22% | 62,59% | 7 | 18,16% | 61,87% |
| triplet | 0,2 | 1 | 19 | 19,31% | 62,23% | 6 | 17,97% | 61,87% |
| triplet | 0,2 | 3 | 19 | 17,21% | 66,19% | 11 | 17,97% | 63,31% |
| triplet | 1,0 | 1 | 19 | 16,25% | 66,91% | 32 | 16,44% | 63,67% |
| margin | 0,05 | 1 | 22 | 21,61% | 62,23% | 6 | 18,36% | 61,51% |

Resultados en test (según el texto de la model card): la forma 4.000×128 comete 21 acciones erróneas frente a 10 de la referencia C3 (16.000 entradas), aunque gana 3,6 puntos de Hit@3. La mejor receta de validación para `v4k-d128` hizo 19 acciones erróneas frente a 10 de C3, por lo que ninguna receta cualificó. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en INT8 por fila (587.820 bytes empaquetados en la forma 4.000×128), más el overhead de la librería model2vec.
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en CPU y la inferencia es una búsqueda de vecinos sobre una matriz pequeña.
- Cabe en cualquier GPU consumer (RTX 4090, e incluso GPUs integradas) y en CPU, microcontroladores o sistemas embebidos con heap limitado; de hecho, el estudio señala que incumple los límites de heap pico y latencia de búsqueda en caliente de la placa objetivo.
- Opciones de despliegue: librería `model2vec` (carga de safetensors) y el formato empaquetado `packed.bin` versión 3 mediante `esp-agent-pack`. No aplica vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en cifras concretas; la model card indica que la latencia de búsqueda en caliente supera el límite de la placa, sin dar el valor numérico.

## Comparativa con modelos similares

| Modelo | Entradas × dimensión | Formato | Licencia | Notas |
|---|---|---|---|---|
| `veeso/usem-lab-embedded-en-4k-retrain` (este) | 4.000 × 128 (también 8.000×64 y 4.000×64) | model2vec / `packed.bin` | MIT | 21 acciones erróneas en test; descartado por el autor |
| `veeso/usem-lab-embedded-en-vocab-size` | 4.000 y 8.000 (float32) | safetensors | MIT (según modelo base) | Modelo base del que parten las filas iniciales |
| `veeso/usem-lab-potion-2m-embedded-en` (referencia C3) | 16.000 | model2vec / `packed.bin` | MIT (según repositorio) | 10 acciones erróneas en test; referencia a batir |
| `BAAI/bge-base-en-v1.5` | Modelo transformer completo | safetensors | MIT | Usado como profesor para destilar columnas; mucho mayor y más preciso, no embebido |

No se dispone de comparación con otros modelos de embeddings estáticos de terceros en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el vocabulario de 4.000 entradas se descarta: no supera los límites de routing y acciones erróneas en validación ni en test.
- Tasa de acciones erróneas alta: 21 en test frente a 10 de la referencia C3 de 16.000 entradas.
- Incumple dos límites de la placa objetivo: heap pico y latencia de búsqueda en caliente.
- Solo inglés; no hay soporte multilingüe.
- Es un modelo de embeddings estáticos: no genera texto ni razona, y su calidad depende fuertemente del vocabulario y del dominio de entrenamiento (comandos de un agente concreto).
- No es un lanzamiento oficial, sino un estudio interno; no hay garantía de mantenimiento ni de soporte.
- Licencia MIT: permite uso comercial, pero el modelo no está validado para producción según los propios criterios del autor.
- Riesgo de sesgo y alucinación: al no ser generativo, no alucina texto, pero los sesgos del corpus de entrenamiento y del profesor `bge-base-en-v1.5` se trasladan a los embeddings.
- Las métricas reportadas son internas y específicas del dataset `veeso/usem-lab-en-splits`; no son comparables con benchmarks públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-4k-retrain
- Modelo base: https://huggingface.co/veeso/usem-lab-embedded-en-vocab-size
- Referencia C3: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Profesor: https://huggingface.co/BAAI/bge-base-en-v1.5
- Issue del estudio: https://github.com/veeso/esp-agent/issues/117
