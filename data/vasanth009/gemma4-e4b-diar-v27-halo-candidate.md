# vasanth009/gemma4-e4b-diar-v27-halo-candidate

## Resumen

Gemma 4 E4B Diarization & ASR (Halo Edition v27) es un ajuste fino del modelo multimodal `google/gemma-4-E4B-it` desarrollado por Vasanth Sreeram dentro del proyecto White Circle Halo. El modelo está especializado en diarización de hablantes con solapamiento (overlapping speaker diarization) y transcripción con marcas de tiempo, todo en una sola pasada y sin depender de VAD, diarizador ni separador de ondas externos. Se distribuye como un modelo any-to-any que procesa audio e imagen-texto y genera texto transcrito con etiquetas de hablante.

El modelo parte de la arquitectura Gemma 4 en su variante E4B, con aproximadamente 4.500 millones de parámetros efectivos y 7.941 millones de parámetros totales según los metadatos del Hub (8,0B contando embeddings). El repositorio ocupa 15,9 GB en formato safetensors y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que aborda un problema clásico de los pipelines de ASR —la separación de hablantes que hablan a la vez— sin encadenar múltiples modelos, lo que simplifica el despliegue en producción.

El entrenamiento se realizó íntegramente dentro del framework Halo 1.3.0, con SFT sobre 4 GPU H200 en FSDP2, seguido de RLVR en dos regímenes y una fase final de SFT con hablantes densos (3-5) y RLVR con objetivo DER ajustado. El autor reporta resultados competitivos frente a sistemas considerablemente mayores, como Nemotron 30B combinado con diarizador o Cohere 2.0 con Pyannote, en benchmarks de reuniones reales y audio en condiciones salvajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, variante E4B); any-to-any audio/texto-imagen |
| Parametros totales | 7.941.100.874 (8,0B con embeddings) |
| Parametros activos | 4,5B efectivos (no es MoE; el termino "effective" se refiere a la configuracion E4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles: FLEURS-en, Earnings-22, acentos globales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 con capacidad de entrada de audio e imagen y salida de texto. El ajuste fino se realizó en tres fases dentro de Halo 1.3.0: primero un SFT con FSDP2 sobre 4 GPU H200 usando el wrapper FLCE (`HALO_WRAPPER_FLCE=1`), que el autor cifra en un +55,1% de throughput y −23,7 GB de VRAM; después un RLVR de doble régimen (v26); y finalmente una fase v27 de SFT con hablantes densos (3-5) y RLVR con objetivo DER ajustado, con cero deriva en el conjunto "Frozen Fortress" (0/790 tensores base alterados).

La innovación principal es la salida en formato de marcas de tiempo estrictamente monótonas hacia delante (`@SS.s <spkN> texto`), que reconstruye intervalos de hablantes solapados sin retroceder en el tiempo y mantiene la atribución de hablante con un error del 3,30% en RWB-100. El modelo produce TrueCase y puntuación de forma nativa, rechaza silencios con la etiqueta `[NO_SPEECH]` y no requiere VAD ni separador de ondas externo. El autor indica que el anclaje KL del RLVR preserva las capacidades de razonamiento del modelo base, con una mejora reportada en GSM8K de 36,0% a 78,0%.

## Capacidades

- Transcripción de audio con marcas de tiempo monótonas hacia delante en formato `@SS.s <spkN> texto`.
- Diarización de hablantes con solapamiento en una sola pasada, sin VAD ni separador de ondas externos.
- Soporte de 3 a 5 hablantes densos solapados (fase de entrenamiento v27).
- TrueCase y puntuación nativos (100,0% reportado en la model card).
- Rechazo de silencio mediante etiqueta `[NO_SPEECH]` (100,0% reportado).
- Procesamiento de entradas de audio e imagen-texto (pipeline any-to-any).
- Razonamiento matemático preservado (GSM8K 78,0% reportado).
- Capacidades multilingües: no documentadas explícitamente; la evaluación publicada es en inglés.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones corporativas: el modelo procesa audio de reuniones reales (evaluado en Microsoft NOTSOFAR con 59,73% cpWER) y separa hablantes solapados en una sola pasada, lo que elimina la necesidad de encadenar VAD, diarizador y ASR por separado.
- Actas y minutas automatizadas: gracias a las marcas de tiempo monótonas y la atribución de hablante, la salida puede convertirse directamente en un guion cronológico con intervenciones identificadas, útil para generar resúmenes posteriores.
- Subtitulado con identificación de hablante: la salida TrueCase con puntuación y anclajes temporales facilita la generación de subtítulos listos para revisión, sin postprocesado de mayúsculas ni puntuación.
- Análisis de llamadas de atención al cliente: la diarización permite separar agente y cliente en conversaciones telefónicas o de centro de contacto, incluso cuando hay interrupciones y solapamiento.
- Investigación cualitativa y análisis de entrevistas: transcripción de entrevistas grupales o focus groups con varios participantes, manteniendo la atribución de cada intervención y los tiempos.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps permite construir índices buscables sobre podcasts, grabaciones de clase o archivos de medios, con recuperación por hablante y momento.
- Evaluación de accesibilidad: generación de transcripciones con identificación de hablante para contenido audiovisual, útil en requisitos de accesibilidad y documentación de reuniones.
- Procesamiento de audio en condiciones difíciles: el modelo reporta buen rendimiento en audio lejano y silencioso (37,62% de recall en hablante lejano silencioso, el mejor de la comparativa), lo que lo hace adecuado para grabaciones de sala con micrófonos lejanos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las métricas de error (cpWER, WER, DER) son mejores cuanto más bajas; las de acierto (recall, exactitud de recuento, GSM8K) son mejores cuanto más altas.

| Benchmark | Base Gemma 4 E4B | E4B v27 (este modelo) | E2B v17i (hermano) | Nemotron 30B + Diar | Cohere 2.0 + Pyannote |
|---|---|---|---|---|---|
| Halo-300 cpWER ↓ | — | 53,69% (±0,41) | 51,92% | 59,05% | 70,40% |
| Halo-300 DER ↓ | — | 42,21% (±0,12) | 36,17% | 63,14% | 56,21% |
| NOTSOFAR meetings cpWER ↓ | — | 59,73% | 62,51% | — | — |
| RWB-100 DER ↓ | — | 25,50% | — | 25,02% | 33,48% |
| RWB-100 Whisper-norm cpWER ↓ | — | 50,01% | 58,61% | 40,90% | 43,89% |
| RWB-100 exact speaker count ↑ | — | 70,0% | — | 69,0% | 69,0% |
| Quiet far-speaker recall ↑ | — | 37,62% | — | 28,90% | 34,40% |
| Audio Lab DER ↓ (Gemini Cloud: 50,93%) | — | 38,97% | 35,79% | — | — |
| Audio Lab exact count ↑ (Gemini Cloud: 27,3%) | — | 45,5% | 54,5% | — | — |
| VoxConverse DER ↓ (salvaje, sin entrenamiento) | — | 29,89% | — | — | Pyannote Precision-3: 33,3% |
| FLEURS-en WER (Whisper-norm) ↓ | — | 7,12% | — | — | — |
| Earnings-22 WER (Whisper-norm) ↓ | — | 13,18% | — | — | — |
| GSM8K ↑ | 36,0% | 78,0% | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 7,941 millones de parámetros totales en safetensors, la inferencia en FP16 requeriría alrededor de 16 GB de VRAM solo para pesos, más memoria para activaciones y audio; en cuantizaciones de 8 bits o 4 bits el requisito bajaría, pero el autor no publica variantes cuantizadas.
- GPU recomendadas: el entrenamiento se realizó en 4× H200 con FSDP2; para inferencia se puede usar una GPU con al menos 24 GB de VRAM en FP16 (por ejemplo, RTX 4090, L40S, A100 40 GB) o GPUs de mayor capacidad (H100, H200) para mayor throughput.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) en FP16 ajustado o con cuantización, pero no se documenta oficialmente; en GPUs de 16 GB o menos requeriría cuantización, no publicada.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponibles. El autor menciona una mejora de +55,1% de throughput en entrenamiento con el wrapper FLCE, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B v27 (este modelo) | 4,5B efectivos (8,0B totales) | no disponible | Diarización + ASR en una pasada | Apache 2.0 | Hugging Face |
| Gemma 4 E2B v17i (hermano) | 2,3B efectivos (5,1B totales) | no disponible | Diarización densa 3-5 hablantes, bajo VRAM | Apache 2.0 | Hugging Face |
| Nemotron 30B + diarizador | 30B | no disponible | Pipeline ASR + diarización separado | no disponible | no disponible |
| Cohere 2.0 + Pyannote | no disponible | no disponible | Pipeline ASR + diarización separado | no disponible | no disponible |

En la comparativa publicada, este modelo supera a Nemotron 30B + diarizador en Halo-300 cpWER (53,69% frente a 59,05%) y a Cohere 2.0 + Pyannote (70,40%), y supera a Cohere en RWB-100 DER (25,50% frente a 33,48%). Frente a Nemotron 30B en RWB-100 cpWER, el modelo de 4,5B queda por detrás (50,01% frente a 40,90%), aunque el autor señala que en el subconjunto multi-hablante salvaje su cpWER es de 26,32%. La comparación directa con el hermano E2B v17i muestra que este último obtiene mejor DER en Halo-300 (36,17% frente a 42,21%) y mejor recuento exacto en Audio Lab, mientras que el E4B v27 destaca en TrueCase, reuniones reales y OOD salvaje.

## Limitaciones y advertencias

- La model card está redactada por el autor del ajuste fino y los benchmarks no están verificados de forma independiente; conviene tratar las cifras como resultados autoinformados.
- El modelo está especializado en inglés según la evaluación publicada; no se documenta el rendimiento en castellano ni en otros idiomas.
- No se publican datos sobre sesgos demográficos, acentos no evaluados ni comportamiento con audio de baja calidad más allá de los conjuntos citados.
- Riesgo de alucinación en la transcripción: como todo modelo generativo, puede producir texto no presente en el audio, especialmente con ruido o solapamientos extremos; la etiqueta `[NO_SPEECH]` mitiga pero no elimina este riesgo.
- La salida depende de un formato propietario (`@SS.s <spkN>`) que requiere parseo específico en producción.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- No se documenta la longitud de contexto, dato crítico para audios largos; habría que validar el comportamiento con grabaciones de varias horas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener términos adicionales de Google que conviene revisar antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint reciente y sin validación comunitaria.
- El autor lo etiqueta como "candidate" y "champion" en el contexto de una competición (White Circle Halo), por lo que puede tratarse de un artefacto de competición más que de un modelo con soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vasanth009/gemma4-e4b-diar-v27-halo-candidate
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Hermano E2B v17i: https://huggingface.co/vasanth009/gemma4-e2b-diar-halo-champion
- Demo interactiva (Audio Lab): https://huggingface.co/spaces/vasanth009/halo-gemma4-e2b-diarization
- Repositorio GitHub (rama work, ft-gemma): https://github.com/VasanthSreeram/halo/tree/work
- Optimización de kernel: https://huggingface.co/spaces/vasanth009/halo-opt-gemma-wrapper-flce
- Dataset de trayectorias de agente: https://huggingface.co/datasets/vasanth009/halo-gemma4-trajectories
- Perfil del autor: https://github.com/VasanthSreeram
