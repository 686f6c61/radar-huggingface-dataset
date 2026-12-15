# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed es una cuantizacion en formato GGUF (Q3 mixta) del modelo de reconocimiento automatico del habla japones Haas-ja v1.0, publicada por el usuario strangelab sobre el modelo base `cstr/Haas-ja-v1.0-GGUF`. El modelo realiza transcripcion de audio en japones y genera subtitulos en formato SRT, pensado para su uso con el motor CrispASR (una implementacion basada en ggml/GGUF para ASR).

El modelo cuenta con aproximadamente 616 millones de parametros y un peso de descarga de 295,1 MB, lo que supone una reduccion del 23,6 % frente a la cuantizacion estandar Q4_K del mismo modelo base (386,4 MB). Su interes principal es ofrecer transcripcion japonesa con subtitulado SRT en un tamano muy reducido, apto para equipos sin GPU dedicada, manteniendo una calidad de edicion de caracteres muy cercana a la de Q4_K en la mayoria de los conjuntos de prueba declarados por el autor.

La ficha se centra en esta variante cuantizada Q3 mixta, con licencia Apache 2.0 y soporte exclusivo del idioma japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla; libreria ggml/GGUF) |
| Parametros totales | 615.896.096 (~616 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 mixta (variante Q3/Q2); el modelo base dispone de Q4_K y Q8_0 como referencias |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Se trata de un modelo de reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) con aproximadamente 616 millones de parametros, distribuido en formato GGUF y destinado al motor CrispASR. El modelo base es `cstr/Haas-ja-v1.0-GGUF`, y esta variante es una cuantizacion derivada del mismo.

La cuantizacion Q3 mixta combina niveles Q3 y Q2 en distintas capas para reducir el peso a 295,1 MB (un 23,6 % menos que Q4_K). No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas especificas en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en japones (transcripcion de audio a texto).
- Generacion de subtitulos en formato SRT.
- Segmentacion de transcripciones en cues con tolerancia de cobertura de 250 ms (segun la metodologia de evaluacion del autor).
- Manejo de turnos de conversacion cortos (hasta un segundo) en dialogos japoneses.
- Procesamiento de audio de radio (FM Amagasaki, J-WAVE), conversaciones (IngCrowd) y lecturas continuas (LibriVox) segun los conjuntos de prueba declarados.
- Soporte de opciones de division de cues por caracteres (por ejemplo, division a 50 caracteres con puntuacion) en el motor CrispASR.
- No se declaran capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Subtitulado de programas de radio japoneses: el modelo transcribe audio de emisoras como FM Amagasaki o J-WAVE y genera SRT con cues segmentados, util para archivo y accesibilidad de contenido radiofonico.
- Generacion de subtitulos para videos en japones en equipos sin GPU: con 295,1 MB de pesos, el modelo cabe en CPU y permite procesar audio en local con CrispASR.
- Transcripcion de conversaciones y entrevistas en japones: los datos declarados sobre IngCrowd muestran manejo de dialogos multi-turno con turnos cortos, adecuado para actas y transcripciones de reuniones.
- Audiolibros y lecturas continuas: los resultados sobre LibriVox indican uso viable para transcribir lecturas largas en japones.
- Archivado y busqueda de contenido audiovisual japones: la salida SRT facilita indexar y buscar por texto en archivos de audio y video.
- Prototipado de pipelines ASR en japonés con bajo consumo de recursos: la variante Q3 mixta reduce el peso un 23,6 % frente a Q4_K con una degradacion minima en los conjuntos evaluados, adecuada para entornos con disco o ancho de banda limitados.
- Integracion en herramientas de edicion de subtitulos: el motor CrispASR permite ajustar la division de cues (por ejemplo, 50 caracteres con puntuacion) para adaptar la salida a estandares de subtitulado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de prueba Strange Lab — Japanese CrispASR Q3/Q2. Las metricas de edicion de caracteres son recuentos; menor es mejor.

| Metrica | Q3 mixta | Q4_K (referencia) |
|---|---|---|
| Peso de descarga (MB) | 295,1 | 386,4 |
| Reduccion de descarga vs Q4_K (%) | 23,6 | — |
| FM Amagasaki, ediciones (2540 caracteres de referencia) | 201 | 217 |
| J-WAVE, ediciones (2266 caracteres de referencia) | 163 | 154 |
| IngCrowd, ediciones (1969 caracteres de referencia) | 558 | 565 |
| Primeros 48 clips leidos/actuados, ediciones (1809 caracteres) | 78 | 76 |
| 48 clips adicionales leidos/actuados, ediciones (1844 caracteres) | 73 | 70 |
| LibriVox, ediciones (1109 caracteres) | 194 | 186 |

Evaluacion adicional declarada (IngCrowd/japanese-themed-dialogue, CrispASR 0.8.59 en macOS, 5 conversaciones, 581,26 s de audio, 3597 caracteres normalizados, 99 turnos de referencia de hasta un segundo):

| Metrica | Compacta | Q4_K original | Q4_K dialogue | Q8_0 dialogue |
|---|---|---|---|---|
| Ediciones de caracteres | 1089 | 1105 | 1225 | 1189 |
| Turnos cortos sin cue | 7 | 9 | 16 | 14 |
| Habla no cubierta (s) | 36,16 | 40,67 | 61,43 | 57,29 |

No se han publicado otros resultados de benchmarks (WER, CER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 295,1 MB de pesos en Q3 mixta, el modelo es apto para ejecucion en CPU.
- GPU recomendadas: no disponibles; el modelo esta pensado para el motor CrispASR basado en ggml, que permite inferencia en CPU y en GPU consumer.
- Cabe en GPU consumer: si, dado el tamano reducido de los pesos (295,1 MB), cualquier GPU consumer moderna puede alojarlo con holgura.
- Opciones de despliegue: CrispASR (motor principal, con CLI y editor), y en general runtimes compatibles con GGUF/ggml.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed (este) | ~616 M | no disponible | 295,1 MB; 201/163/558 ediciones en FM Amagasaki/J-WAVE/IngCrowd | Apache 2.0 | Hugging Face (GGUF) |
| Haas-ja-v1.0-GGUF Q4_K (modelo base) | ~616 M | no disponible | 386,4 MB; 217/154/565 ediciones en los mismos conjuntos | Apache 2.0 | Hugging Face (GGUF) |
| Haas-ja-v1.0-GGUF Q8_0 (modelo base) | ~616 M | no disponible | 1189 ediciones en dialogo IngCrowd (vs 1089 de la compacta) | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos sobre otros modelos ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta japones; no se declara soporte multilingue.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- La cuantizacion Q3 mixta introduce una ligera degradacion frente a Q4_K en algunos conjuntos (J-WAVE: 163 vs 154 ediciones; LibriVox: 194 vs 186; clips leidos/actuados: 78 vs 76 y 73 vs 70), aunque mejora en FM Amagasaki e IngCrowd.
- En la evaluacion de dialogos, la variante compacta deja 36,16 s de habla sin cubrir y 7 turnos cortos sin cue, lo que puede afectar a la completitud de subtitulos en conversaciones con turnos muy breves.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios distintos a los conjuntos de prueba declarados.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.
- Depende del ecosistema CrispASR/ggml para su despliegue; la compatibilidad con otros runtimes GGUF no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Mediciones y limitaciones del autor (README): https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed/blob/5443dc277a8e93e4f7297cba46ffd20ea561b652/README.md
