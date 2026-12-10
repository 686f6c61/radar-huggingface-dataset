# oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF

## Resumen

DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF es un modelo borrador (draft model) de decodificación especulativa publicado por el usuario oneiron-dev, diseñado específicamente para acelerar la inferencia del modelo objetivo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B. No es un modelo generativo autónomo: es un componente auxiliar de 5 capas que propone tokens candidatos que el modelo objetivo verifica después, manteniendo la salida exacta del modelo grande mientras multiplica el throughput.

El borrador emplea la técnica DFlash2, con block_size=16, cinco taps objetivo en las posiciones [1, 9, 17, 25, 33] y mask_token_id=151655, y se ha entrenado sobre trayectorias on-policy del DeepSeek-R1-0528-Qwen3-8B en BF16 completo, incluyendo trazas de razonamiento con etiquetas think. Se calienta desde arbora-anon/arbora-qwen3-8b-dflash2-drafter y añade un selector de candidatos residual con delta atado y destilación KL dispersa top-64.

Su relevancia práctica es inmediata: en una RTX 4090 con llama.cpp upstream, la variante ganadora alcanza 272,34 tok/s frente a 156,12 tok/s del objetivo en solitario, un 1,744x de aceleración con longitud de aceptación media de 3,03 tokens. Se distribuye en formato GGUF bajo licencia Apache-2.0 y se carga con el flag -md y --spec-type draft-dflash2 sin necesidad de parchear el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 speculative draft (transformer de 5 capas, block_size=16, 5 target taps [1, 9, 17, 25, 33], mask_token_id=151655) |
| Parametros totales | 1.303.823.616 (1,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; validado con -c 4096 en el benchmark del autor |
| Tipos de cuantizacion | Q8_0 (cuerpo completo), Q4_K_M, Q4_0-mix (cabeza Q4_0 + cuerpo Q4_0-mix), Q8_0 con VocaTrim d2t-65K y d2t-98K, Q4_0-mix con VocaTrim d2t-32K, d2t-65K y d2t-98K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 de 5 capas que opera junto al objetivo DeepSeek-R1-0528-Qwen3-8B. La arquitectura DFlash2 propone bloques de hasta 16 tokens candidatos condicionados por cinco puntos de anclaje del contexto objetivo (taps en las posiciones 1, 9, 17, 25 y 33) y utiliza un token máscara con id 151655 para rellenar las posiciones del bloque. El entrenamiento parte del checkpoint arbora-anon/arbora-qwen3-8b-dflash2-drafter (Apache-2.0) como warm start y se adapta en BF16 completo sobre trayectorias on-policy generadas por el propio DeepSeek-R1-0528-Qwen3-8B, incluyendo las trazas de razonamiento con etiquetas think.

La innovación técnica principal es el selector de candidatos residual con delta atado (residual tied-delta candidate selector) combinado con destilación KL dispersa top-64, que concentra el aprendizaje en las distribuciones de tokens más probables del objetivo. Las variantes VocaTrim reducen el vocabulario del cabezal del borrador (d2t-32K, d2t-65K, d2t-98K) para recortar peso y memoria; el objetivo completo verifica cada paso, de modo que la salida final permanece exacta y los tokens raros fuera de la tabla caen en verificación del objetivo.

## Capacidades

- Aceleración de decodificación especulativa del objetivo DeepSeek-R1-0528-Qwen3-8B en llama.cpp upstream.
- Propuesta de bloques de hasta 16 tokens candidatos por paso de verificación.
- Longitud de aceptación media en torno a 3,0 tokens en decodificación greedy y 2,9-3,0 en muestreo no greedy.
- Funcionamiento con decodificación greedy del borrador o con muestreo probabilístico (--spec-draft-sampling probabilistic) para servir con T=0,6 y top_p=0,95.
- Compatibilidad con caché KV cuantizada q8_0 y con atención flash (-fa on).
- Soporte de trayectorias de razonamiento con etiquetas think, al haberse entrenado sobre ellas.
- No genera respuestas por sí mismo: requiere siempre el modelo objetivo para verificar y producir la salida final.
- Solo inglés como idioma declarado en la model card.

## Casos de uso

- Servicio de razonamiento en producción con DeepSeek-R1-0528-Qwen3-8B: cargar el borrador con -md y --spec-type draft-dflash2 acelera el throughput un 1,7x aproximadamente, lo que reduce coste por token en despliegues con muchas peticiones concurrentes de razonamiento matemático (categoría math: 477,46 tok/s, 3,058x).
- Generación de código asistida: en la categoría coding el borrador alcanza 318,90 tok/s (2,042x) con longitud de aceptación de 3,56, adecuado para autocompletado e integración en pipelines de CI/CD que invocan el modelo vía llama-server.
- Extracción de información estructurada: la categoría extraction logra 331,07 tok/s (2,126x) con aceptación de 3,73, útil en procesos batch de parseo de documentos y normalización de datos.
- Despliegue en hardware de consumo: con el objetivo en Q4_K_M, el borrador ganador y caché KV q8_0 a -c 4096, el pico de VRAM es de 6994 MiB, lo que permite servir el conjunto en una única RTX 4090 con un overhead de 1636 MiB sobre el objetivo en solitario (5358 MiB).
- Evaluación comparativa de técnicas de decodificación especulativa: el borrador sirve como referencia reproducible frente a ngram-mod (1,004x) para medir ganancias reales en llama.cpp con prompts MT-Bench.
- Chat conversacional y roleplay de baja latencia: aunque las ganancias son menores en prosa (writing 1,301x, roleplay 1,373x), el borrador sigue reduciendo latencia percibida en asistentes multi-turno servidos con llama-server y sampling T=0,6/top_p=0,95.
- Investigación sobre destilación y vocabularios recortados: las variantes VocaTrim d2t-32K/65K/98K permiten estudiar el compromiso entre tamaño del cabezal, tasa de aceptación y velocidad en distintos dominios.

## Benchmarks y rendimiento

Resultados del autor en RTX 4090 con llama.cpp upstream, sobre question.jsonl (80 prompts MT-Bench no vistos, 8 categorías balanceadas, decodificación greedy, un solo usuario, -c 4096, caché KV q8_0, orden simétrico A/B/B/A, dispersión A/A del 0,09%):

| Arm | tok/s ponderados | vs Plain (IC bootstrap) | vs ngram-mod | Long. aceptación |
|---|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 156,12 | baseline | — | — |
| ngram-mod | 156,72 | 1,004x | baseline | — |
| 5L DFlash2 Q8_0 (152K completo) | 262,08 | 1,679x [1,574; 1,798] | 1,672x | 3,09 |
| 5L DFlash2 Q4_K_M (152K completo) | 269,95 | 1,729x [1,622; 1,852] | 1,722x | 3,06 |
| 5L DFlash2 Q4_0-mix (152K completo) | 268,76 | 1,722x [1,615; 1,843] | 1,715x | 3,07 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-32K Q4_0 | 264,07 | 1,692x [1,583; 1,815] | 1,685x | 2,89 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-65K Q4_0 | 269,46 | 1,726x [1,615; 1,853] | 1,719x | 2,98 |
| 5L DFlash2 Q4_0-mix + VocaTrim d2t-98K Q4_0 | 272,34 | 1,744x [1,631; 1,873] | 1,738x | 3,03 |
| 5L DFlash2 Q8_0 + VocaTrim d2t-65K Q4_0 | 263,24 | 1,686x [1,577; 1,810] | 1,680x | 3,00 |
| 5L DFlash2 Q8_0 + VocaTrim d2t-98K Q4_0 | 265,36 | 1,700x [1,589; 1,825] | 1,693x | 3,06 |

Desglose por categoría de la variante ganadora (Q4_0-mix + VocaTrim d2t-98K Q4_0):

| Categoría | tok/s ponderados | vs Plain | Long. aceptación |
|---|---:|---:|---:|
| coding | 318,90 | 2,042x | 3,56 |
| extraction | 331,07 | 2,126x | 3,73 |
| humanities | 225,10 | 1,441x | 2,49 |
| math | 477,46 | 3,058x | 5,42 |
| reasoning | 310,68 | 1,988x | 3,47 |
| roleplay | 214,38 | 1,373x | 2,37 |
| stem | 258,13 | 1,652x | 2,87 |
| writing | 203,08 | 1,301x | 2,24 |

Comprobación con muestreo no greedy (T=0,6, top_p=0,95, 16 prompts): objetivo en solitario 156,27 tok/s; borrador ganador con muestreo greedy del draft 266,10 tok/s (1,703x, aceptación 2,97); borrador ganador con --spec-draft-sampling probabilistic 261,61 tok/s (1,674x, aceptación 2,92).

## Requisitos de hardware

- VRAM pico medida: 6994 MiB con objetivo DeepSeek-R1-0528-Qwen3-8B-Q4_K_M, borrador ganador y caché KV q8_0 a -c 4096; el objetivo en solitario consume 5358 MiB, por lo que el overhead del borrador es de 1636 MiB.
- GPU de referencia del benchmark: RTX 4090. Cabe en GPU de consumo de gama alta con 8 GB o más de VRAM libre para el conjunto objetivo + borrador en Q4_K_M.
- GPU profesionales recomendadas para mayor contexto o concurrencia: A100, H100 y similares, aunque el autor no publica cifras para estas.
- Despliegue exclusivamente en llama.cpp upstream versión b12377 o superior, con los flags --spec-type draft-dflash2, --spec-draft-n-max 15, --spec-draft-p-min 0, -ngl 99, -ngld 99, -fa on y caché --cache-type-k/v q8_0.
- Compatible con llama-server y endpoints compatibles (tag endpoints_compatible); no requiere parches del motor ni cambios en el cliente.
- Throughput medido: 272,34 tok/s en la variante ganadora frente a 156,12 tok/s del objetivo en solitario en RTX 4090.
- El tamaño de los ficheros GGUF oscila entre 800,7 MB (d2t-32K Q4_0-mix) y 1,48 GB (Q8_0 d2t-98K), lo que condiciona el overhead de VRAM según variante.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceleración medida | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-DFlash2 (este) | Draft DFlash2 5 capas | 1,3 B | no disponible (validado a 4096) | 1,744x vs plain en RTX 4090 | apache-2.0 | GGUF en HF |
| ngram-mod (baseline en llama.cpp) | Decodificación especulativa por n-gramas | no aplica | no aplica | 1,004x vs plain | integrado en llama.cpp | incluido en llama.cpp |
| arbora-anon/arbora-qwen3-8b-dflash2-drafter | Draft DFlash2 (warm start) | no disponible | no disponible | no disponible | apache-2.0 | HF |
| Objetivo DeepSeek-R1-0528-Qwen3-8B en solitario | Modelo generativo | 8 B (Qwen3) | no disponible en esta ficha | 1,0x (baseline) | no disponible en esta ficha | HF / GGUF vía unsloth |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: sin el objetivo DeepSeek-R1-0528-Qwen3-8B no produce respuestas; su función es exclusivamente proponer tokens candidatos.
- Solo declara inglés como idioma; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Las variantes VocaTrim (d2t-32K, d2t-65K, d2t-98K) solo proponen tokens dentro de su vocabulario recortado; los tokens raros fuera de la tabla caen en verificación del objetivo, lo que puede reducir la tasa de aceptación en dominios con vocabulario poco frecuente.
- La carga del borrador añade peso y memoria de KV del draft: 1636 MiB de overhead medidos en el escenario de referencia, con el consiguiente compromiso entre memoria y contexto disponible.
- Requiere llama.cpp b12377 o superior; versiones anteriores no soportan --spec-type draft-dflash2.
- Las ganancias son muy dependientes de la categoría: en writing (1,301x) y roleplay (1,373x) el beneficio es modesto frente a math (3,058x) o extraction (2,126x).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez para este borrador; al heredar el comportamiento del objetivo, los sesgos del modelo grande se mantienen en la salida final.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/DeepSeek-R1-0528-Qwen3-8B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Checkpoint de warm start: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- GGUF del objetivo (Q4_K_M): https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF
- llama.cpp (requiere b12377 o superior): https://github.com/ggml-org/llama.cpp
