# oboro-ai/Oboro-CLAP-SBS

## Resumen

Oboro CLAP SBS es un modelo de recuperación musical (music information retrieval) desarrollado por Oboro AI. Se trata de un fine-tuning del checkpoint LAION CLAP HTSAT unfused, un modelo contrastivo audio-texto, que transforma un fragmento de audio o una consulta corta en inglés en un vector de 512 dimensiones. Su propósito es la búsqueda por similitud musical: encontrar pasajes parecidos, emparejar el timbre de una batería entre interpretaciones o buscar en una biblioteca por etiquetas descriptivas.

El modelo incorpora tres perfiles de búsqueda diferenciados (`general`, `drum_timbre`, `instrument`) que modifican el codificador de audio y deben fijarse antes de codificar tanto la consulta como los candidatos. Según la model card, sobre 2.535 clips retenidos mejora el baseline LAION CLAP del 46,10% al 60,91% en el perfil general y hasta el 66,14% seleccionando perfil por criterio, aunque empeora en descripciones libres.

Con 153,5 millones de parámetros y un repositorio de 1,3 GB, es un modelo compacto orientado a extracción de características, no a generación. Es relevante ahora porque demuestra que un ajuste fino con triplet ranking sobre datos musicales específicos puede superar sustancialmente a CLAP en tareas de timbre e instrumentación sin aumentar el tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (Contrastive Language-Audio Pretraining) con codificador de audio HTSAT unfused |
| Parametros totales | 153.543.196 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, GGUF (según tags; variantes concretas no detalladas) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `laion/clap-htsat-unfused`, una arquitectura contrastiva que alinea audio y texto en un espacio latente común. El codificador de audio es HTSAT en configuración unfused, y el modelo produce embeddings de 512 dimensiones. Oboro AI realiza un fine-tuning sobre el checkpoint base, según los tags mediante aprendizaje contrastivo, metric learning y triplet ranking, entrenado sobre el dataset `oboro-ai/SBS-Music-Training`.

La innovación principal son los tres perfiles de búsqueda: cada uno modifica el codificador de audio, de modo que el usuario debe elegir el perfil antes de codificar consulta y candidatos y construir un índice separado por perfil. El modelo no infiere el perfil a partir de la consulta. El entrenamiento se orienta a criterios musicales concretos (timbre de batería, instrumentación, género, melodía, tempo percibido, voces), y los checkpoints se seleccionaron sobre datos de validación antes de fusionarse y evaluarse sobre 2.535 clips retenidos. No se detalla en la información disponible el número de tokens ni la composición completa del dataset.

## Capacidades

- Generación de embeddings de audio de 512 dimensiones para búsqueda por similitud.
- Recuperación audio-a-audio (query-by-example): encontrar pasajes musicales parecidos a un clip de referencia.
- Recuperación texto-a-música: búsqueda mediante consultas cortas en inglés como `folk, acoustic guitar`.
- Tres perfiles de búsqueda especializados: `general` (similitud musical amplia o búsqueda por etiquetas), `drum_timbre` (timbre de batería entre grooves distintos) e `instrument` (instrumentación similar entre grabaciones).
- Discriminación de criterios musicales: timbre de bombo, timbre de batería, instrumentación, género, melodía, tempo percibido, voces, energía y estado de ánimo.
- Extracción de características vía pipeline `feature-extraction` de transformers.
- No soporta tool calling, agentes ni generación de texto; es un modelo de representación, no generativo.

## Casos de uso

- Búsqueda en bibliotecas de samples: indexar todos los clips con el perfil `general` y recuperar los más similares a una referencia acústica, útil para productores que buscan variaciones de un mismo sonido.
- Emparejamiento de timbre de batería: usar el perfil `drum_timbre` para localizar el mismo kit tocado en grooves distintos, como ilustra la comparación E-GMD de la model card (0,954833 frente a 0,506749 con el perfil general).
- Búsqueda por instrumentación: con el perfil `instrument`, localizar grabaciones con una combinación instrumental similar, por ejemplo para construir playlists o detectar duplicados de catálogo.
- Etiquetado y organización de catálogos musicales: generar embeddings y agrupar por similitud para deduplicar o clasificar archivos sin metadatos.
- Sistemas de recomendación por similitud acústica: construir un índice vectorial y servir recomendaciones basadas en vecinos cercanos en el espacio de embeddings.
- Detección de versiones y covers: comparar clips con el perfil adecuado para identificar interpretaciones distintas del mismo material.
- Búsqueda por texto descriptivo en inglés: consultas de etiquetas cortas para filtrar un catálogo antes de una escucha manual.

## Benchmarks y rendimiento

Resultados sobre 2.535 clips retenidos, comparados con el checkpoint original LAION CLAP HTSAT unfused. Cada criterio tiene el mismo peso en la media.

| Perfil | CLAP original | Oboro CLAP SBS | Cambio (pp) |
|---|---:|---:|---:|
| `general` en todos los criterios | 46,10% | 60,91% | +14,80 |
| Perfil seleccionado por criterio | 46,10% | 66,14% | +20,03 |

| Criterio | Pruebas | CLAP original | General | Perfil seleccionado | Cambio (pp) |
|---|---:|---:|---:|---:|---:|
| Ritmo de batería | 264 | 37,88% | 48,48% | 48,48% | +10,61 |
| Timbre de batería | 264 | 62,12% | 51,52% | 98,11% | +35,98 |
| Género | 706 | 54,67% | 69,69% | 69,69% | +15,01 |
| Instrumentación | 699 | 67,53% | 64,09% | 80,26% | +12,73 |
| Patrón de bombo | 54 | 7,41% | 9,26% | 9,26% | +1,85 |
| Timbre de bombo | 128 | 3,12% | 92,19% | 92,19% | +89,06 |
| Melodía | 513 | 18,32% | 52,05% | 52,05% | +33,72 |
| Energía (arousal) | 77 | 64,94% | 64,94% | 64,94% | 0,00 |
| Estado de ánimo (valence) | 48 | 58,33% | 52,08% | 52,08% | -6,25 |
| Similitud global | 22 | 81,82% | 90,91% | 90,91% | +9,09 |
| Tempo percibido | 381 | 44,62% | 70,08% | 70,08% | +25,46 |
| Voces | 465 | 52,47% | 65,59% | 65,59% | +13,12 |

En timbre de batería, los aciertos pasan de 136 a 259 sobre 264; en instrumentación, de 448 a 561 sobre 699. En descripciones libres, el CLAP original rindió mejor según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 153,5 M de parámetros; en fp32 ocupa aproximadamente 0,6 GB de pesos, y el repositorio completo pesa 1,3 GB. La VRAM real depende del tamaño de lote y de la longitud de audio procesada.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote de audio; una RTX 4090, A100 o H100 son holgadas para este tamaño. No se detallan requisitos oficiales.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo; una RTX 3060 o superior debería bastar para inferencia en fp32 con lotes moderados.
- Opciones de despliegue: transformers (pipeline `feature-extraction`), con pesos safetensors y GGUF disponibles; llama.cpp u Ollama solo si el soporte GGUF de CLAP está implementado en esas herramientas (no confirmado en la información disponible).
- Latencia y throughput: no disponibles. La model card menciona puntuaciones de similitud obtenidas en CPU, pero no publica tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (prueba SBS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oboro CLAP SBS | 153,5 M | no disponible | 60,91% general / 66,14% por criterio | no disponible | Hugging Face |
| LAION CLAP HTSAT unfused | no disponible en la información | no disponible | 46,10% | no disponible | Hugging Face |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- En descripciones libres, el CLAP original superó a este modelo según la propia model card; no es la mejor opción para consultas textuales abiertas.
- El perfil debe elegirse antes de codificar y no se infiere de la consulta; mezclar perfiles en un mismo índice invalida las comparaciones.
- Empeora en estado de ánimo (valence): 52,08% frente a 58,33% del baseline.
- El patrón de bombo sigue siendo débil (9,26%), y el ritmo de batería apenas mejora hasta el 48,48%.
- Las comparaciones de batería tienen dos respuestas correctas (ritmo y timbre), por lo que un único ranking no puede satisfacer ambas.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Licencia no disponible: verificar términos antes de uso comercial.
- Riesgo de falsos positivos en similitud por timbre cuando el material es sintetizado o muy procesado.
- No es un modelo generativo: no produce texto ni audio, solo embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/oboro-ai/Oboro-CLAP-SBS
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Checkpoint base concreto: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Dataset de entrenamiento: https://huggingface.co/datasets/oboro-ai/SBS-Music-Training
- Clip de referencia E-GMD: https://huggingface.co/datasets/oboro-ai/SBS-Music-Training/resolve/faa55a18bb9a6e6ec786325f43500bb2758563cc/audio/egmd/drummer1--eval_session--1_funk-groove1_138_beat_4-4_1.opus
- Clip A E-GMD: https://huggingface.co/datasets/oboro-ai/SBS-Music-Training/resolve/faa55a18bb9a6e6ec786325f43500bb2758563cc/audio/egmd/drummer1--eval_session--1_funk-groove1_138_beat_4-4_8.opus
- Clip B E-GMD: https://huggingface.co/datasets/oboro-ai/SBS-Music-Training/resolve/faa55a18bb9a6e6ec786325f43500bb2758563cc/audio/egmd/drummer7--eval_session--7_pop-groove7_138_beat_4-4_1.opus
- Dataset E-GMD: https://magenta.withgoogle.com/datasets/e-gmd
- Organización Oboro AI: https://huggingface.co/oboro-ai
