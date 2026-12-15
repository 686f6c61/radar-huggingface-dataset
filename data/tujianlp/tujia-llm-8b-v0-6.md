# TujiaNLP/tujia-llm-8b-v0.6

## Resumen

`tujia-llm-8b-v0.6` es un adaptador LoRA para generación y traducción de la lengua tujia, desarrollado por TujiaNLP sobre el modelo base `Qwen/Qwen3-8B` en su versión base (no instruct). El adaptador se distribuye en formato MLX y está orientado a un caso de uso muy específico: consulta léxica y traducción de frases cortas entre chino y tujia (dialecto septentrional, estándar de Longshan), además de tujia a inglés. La versión 0.6 continúa la receta de v0.4 durante 10.000 pasos adicionales con prompts condicionados por variedad dialectal en el 11% de los datos.

El modelo se presenta explícitamente como una vista previa de investigación cuyo objetivo es establecer disponibilidad, no calidad de traducción. Con 236.316 muestras de instrucción internas y un adaptador LoRA de rango 16 sobre 16 capas, el modelo alcanza un 9,0% de acierto exacto en búsqueda léxica de primer candidato sobre un conjunto de 500 entradas, la mejor cifra de la serie, aunque lejos de un uso productivo sin revisión humana. Es relevante ahora porque el tujia es una lengua en peligro de extinción y este tipo de artefactos abre la puerta a anotación asistida y prototipado lingüístico, siempre con supervisión de hablantes nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B base) con adaptador LoRA |
| Parametros totales | 8B (modelo base Qwen3-8B); el adaptador LoRA no declara recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (entrenamiento con secuencia de 512) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en MLX (bf16 en el base) |
| Idiomas soportados | Chino (zh), inglés (en), tujia (dialecto septentrional, estándar de Longshan) |
| Licencia | Research preview (uso solo de investigación); base Apache-2.0 |
| Formato de pesos | MLX (adaptador LoRA); v0.2 existe en GGUF según la model card |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre 16 capas del transformer decoder-only `Qwen/Qwen3-8B` en versión base, con escala 32 y dropout 0,05. El entrenamiento y la inferencia usan la conversión MLX `mlx-community/Qwen3-8B-bf16`. Al partir de un modelo base no instruct, todo el comportamiento de seguimiento de instrucciones proviene del SFT del adaptador. El entrenamiento acumula 35.000 pasos (v0.1), 12.000 (v0.2), 12.000 (v0.4) y 10.000 (v0.6), con tamaño de lote 4, longitud de secuencia 512 y tasas de aprendizaje de 2e-5 y después 1e-5. La pérdida de validación final fue 0,918 en v0.2 y 0,829 en la etapa continuada de v0.6.

Los datos de entrenamiento son internos y no se distribuyen con los pesos: aproximadamente 128.000 filas de tareas de diccionario y entradas, 25.000 de ejemplos y colocaciones de diccionario, 64.000 pares paralelos chino-tujia en ambas direcciones, 3.769 muestras de segmentación de frases y 10.221 muestras ponderadas por colocación. El texto de entrenamiento emplea pinyin Ye en ASCII y la IPA se emite como campo de salida para evitar que el tokenizador divida símbolos fonéticos. Los conjuntos de evaluación están congelados (semilla 42) y excluidos del entrenamiento por hash de texto.

## Capacidades

- Generación de texto y traducción de frases cortas entre chino y tujia en ambas direcciones, y de tujia a inglés.
- Consulta léxica de palabras y entradas de diccionario, con emisión de múltiples candidatos y valores tonales.
- Segmentación de frases en tujia.
- Condicionamiento por variedad dialectal mediante indicación en el prompt (por ejemplo, indicación de Baojing), que mejora la similitud en esa variedad.
- Generación de letras de canciones en tujia (evaluada con 12 líneas).
- No dispone de mecanismo de rechazo: las palabras fuera de vocabulario producen sílabas que no pertenecen a ningún léxico.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Anotación asistida en investigación lingüística: el modelo genera candidatos de traducción y entradas léxicas que un lingüista revisa y confirma, aprovechando su entrenamiento específico en tareas de diccionario (unas 128.000 filas de este tipo).
- Borradores de traducción en prototipos: para frases cortas chino-tujia o tujia-inglés, el modelo produce una primera versión con similitud media de 0,45 en el conjunto de 100 frases, útil como punto de partida en herramientas internas.
- Cotejo durante lexicografía: con un 9,0% de acierto exacto y un 16,8% de acierto con similitud de edición ≥0,8, sirve para sugerir formas y tonos que el lexicógrafo valida manualmente.
- Segmentación de frases en tujia: el modelo se entrenó con 3.769 muestras específicas de segmentación, por lo que puede preprocesar corpus tujia antes de otras tareas de análisis.
- Estudio de variedades dialectales: mediante indicaciones en el prompt se puede comparar la salida en Longshan, Baojing y Luxi, aunque Luxi sigue siendo la variedad más débil (similitud 0,256 en v0.6).
- Generación de letras de canciones para proyectos culturales: el modelo alcanza 0,5363 de similitud en un conjunto de 12 líneas, adecuado para borradores que después revisa la comunidad.
- Evaluación comparativa de adaptadores: al ser un adaptador LoRA sobre Qwen3-8B, permite experimentar con distintas versiones (v0.2, v0.4, v0.5, v0.6) sobre la misma base en MLX.

## Benchmarks y rendimiento

| Metrica | Base | v0.2 | v0.4 | v0.5 | v0.6 |
|---|---|---|---|---|---|
| Lexicon 500, primer candidato exacto | 0% | 5,8% | 8,8% | 6,0% | 9,0% |
| Lexicon 500, similitud de edición | 0,020* | 0,511 | 0,542 | 0,515 | 0,527 |
| Lexicon 500, similitud ≥0,8 | — | 14,0% | 18,4% | 15,4% | 16,8% |
| Single-entry 250, exacto | 0% | 2,4% | 2,0% | 2,4% | 2,8% |
| Single-entry 250, similitud | 0,024* | 0,449 | 0,420 | 0,441 | 0,449 |
| Single-entry 250, con indicación dialectal | — | — | 0,432 | 0,461 | 0,459 |
| Frases 100, similitud (decodificación dividida) | 0,082 | 0,4511 | 0,4528 | 0,4675 | 0,4486 |
| Letras de canciones, 12 líneas, similitud | — | 0,5159 | 0,5200 | 0,5622 | 0,5363 |

\* El modelo base se evaluó solo sobre los primeros 100 elementos. La fila de letras se volvió a medir para los cuatro adaptadores en 2026-12 con decodificación dividida.

Desglose dialectal en el conjunto single-entry con indicación dialectal: v0.5 — Baojing 0,495, Luxi 0,349; v0.6 — Baojing 0,483, Luxi 0,256 (n=17, alta varianza). Sin indicación, v0.2 obtuvo Longshan (123 elementos) 0,481, Baojing (60) 0,428 y Luxi (17) 0,284. El modelo emite siempre formas de Longshan, por lo que los elementos de otras variedades miden desajuste de variedad más que error de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un adaptador sobre Qwen3-8B en bf16, el peso base ronda los 16 GB en bf16, y menos con cuantización (no se documentan cuantizaciones del adaptador).
- GPU recomendadas: no especificadas por el autor; el stack es MLX, orientado a Apple Silicon.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; el formato MLX apunta a equipos Apple con memoria unificada.
- Opciones de despliegue: MLX (librería declarada); la v0.2 tiene build GGUF y demo en CPU según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tujia-llm-8b-v0.6 | 8B + LoRA | No disponible | 9,0% exacto en Lexicon 500; 0,449 similitud en single-entry | Research preview | Hugging Face (MLX) |
| tujia-llm-8b-v0.2 | 8B + LoRA | No disponible | 5,8% exacto; 0,511 similitud | Research preview | Hugging Face (GGUF y CPU) |
| Qwen3-8B base | 8B | No disponible en esta ficha | 0% exacto; 0,020 similitud en Lexicon 500 | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos de tujia comparables en la información proporcionada.

## Limitaciones y advertencias

- El acierto exacto en búsqueda léxica es solo del 9,0%; el modelo emite a menudo múltiples candidatos (por ejemplo, dos formas separadas por punto y coma) y los valores tonales (53/55) varían.
- La similitud en frases es de 0,45; las frases largas pierden la segunda mitad y el 35% de las muestras mostró degeneración por repetición antes de la decodificación dividida (7% después).
- Cobertura de vocabulario desigual: las palabras frecuentes y monosilábicas son fiables, pero los sustantivos concretos poco frecuentes (como sombrero de bambú o capa de lluvia de paja) se inventan.
- Sin mecanismo de rechazo: las palabras fuera de vocabulario producen sílabas que no existen en ningún léxico.
- Sesgo hacia préstamos del chino: los términos de parentesco se resuelven por defecto con préstamos chinos en lugar de formas tradicionales.
- Soporte limitado de variedades: v0.6 acepta una indicación dialectal en el prompt y mejora Baojing de 0,442 a 0,483, pero Luxi se queda en 0,256 y no hay detección automática de variedad; sin indicación, la salida es Longshan estándar.
- No apto para publicación, materiales educativos ni documentos oficiales sin revisión; tampoco para contextos médicos, legales o de seguridad pública, ni para registros de baja recursos como canciones populares, lenguaje ritual o poesía.
- Licencia de solo investigación: los corpus de entrenamiento son de uso interno y no se distribuyen; el uso comercial o la redistribución requieren una revisión completa de derechos, y el consentimiento de los hablantes no está confirmado por fuente.
- El repositorio no contiene datos de diccionario; la recuperación debe aportarla el usuario.
- El tujia es una lengua en peligro de extinción y las transcripciones fonéticas pueden ser incorrectas; se recomienda revisión por hablantes nativos o lingüistas y consulta con las comunidades tujia.

## Enlaces

- Hugging Face: https://huggingface.co/TujiaNLP/tujia-llm-8b-v0.6
- Aviso de licencia: https://github.com/ibaibing/tujia-llm/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Conversión MLX del base: https://huggingface.co/mlx-community/Qwen3-8B-bf16
