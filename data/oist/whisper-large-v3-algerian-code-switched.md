# oist/whisper-large-v3-algerian-code-switched

## Resumen

Wv3-CC es un ajuste fino de openai/whisper-large-v3 para reconocimiento automatico del habla (ASR) en arabe argelino con cambio de codigo arabe-frances. Lo desarrolla el grupo oist y corresponde al mejor sistema del articulo "What WER Hides: A Closer Look at Algerian Code-Switched ASR" (ArabicNLP 2026, co-ubicado con EMNLP 2026). El modelo transcribe dialecto argelino y arabe estandar moderno (MSA) en escritura arabe, y mantiene el frances en escritura latina, resolviendo el problema de los sistemas multilingues genericos que degradan gravemente cuando el hablante alterna entre arabe dialectal y frances dentro de la misma frase.

Arquitectura transformer encoder-decoder de Whisper (1.543.490.560 parametros, unos 1.54 mil millones), con ventana de audio de 30 segundos por segmento. El ajuste fino es completo (encoder no congelado) sobre solo 3,81 horas de audio argelino, lo que lo convierte en un caso de adaptacion de bajo recurso sobre un modelo base grande. Su relevancia actual radica en que cuantifica con detalle el rendimiento por variedad linguistica (dialecto, MSA, MSA-dialecto, cambio de codigo y frances) sobre un conjunto de evaluacion etiquetado, algo poco habitual en ASR de dialectos arabes.

El checkpoint liberado es el de la epoca 8 (menor WER de validacion) de 10 epocas, en pesos fp16 convertidos al formato transformers. La licencia es bigscience-openrail-m, con restricciones de uso comercial que conviene revisar. No se han publicado datos de latencia ni throughput en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento; audio largo mediante chunking (chunk_length_s=30) |
| Tipos de cuantizacion | fp16 (pesos liberados); no se documentan otras cuantizaciones |
| Idiomas soportados | arabe (dialecto argelino y MSA) y frances (ar, fr) |
| Licencia | bigscience-openrail-m |
| Formato de pesos | safetensors (transformers), fp16 |

## Arquitectura y entrenamiento

Se parte de openai/whisper-large-v3, un transformer encoder-decoder con 1.543.490.560 parametros, y se realiza un ajuste fino completo con SpeechBrain 1.0.3, sin congelar el encoder; despues se convierte al formato transformers con pesos fp16. El entrenamiento usa AdamW con learning rate 1e-5, weight decay 0.01, schedule Noam con 500 pasos de calentamiento, recorte de gradiente a 2.0, batch de 4 con acumulacion de gradiente de 4, precision mixta fp16 y eliminacion de utterances de mas de 40 s. Se aplica aumento de datos sobre la forma de onda: perturbacion de velocidad (95, 100 y 105 %), frequency drop y chunk drop, conservando siempre el original. Se entrenan 10 epocas con semilla 1986 y se libera el checkpoint de la epoca 8.

Los datos de entrenamiento son 2.013 utterances y 3,81 horas en total: 1.600 utterances (1,91 h) de la porcion argelina del split train de NADI 2025 Subtask 2 y 413 utterances (1,90 h) de CAFE small v2. Los audios de CAFE se re-segmentaron en utterances mas cortas mediante alineamiento forzado con MahmoudAshraf/mms-300m-1130-forced-aligner, porque sus transcripciones originales eran demasiado largas para Whisper. La seleccion del checkpoint se hizo sobre la porcion argelina del split dev de NADI 2025 Subtask 2 (812 utterances, 0,95 h) junto con el dev de CAFE small v2 (34 utterances, 0,16 h). La configuracion de generacion fija el prompt `<|ar|><|transcribe|>` para todos los datos, incluidos los segmentos en frances, y la decodificacion es greedy.

## Capacidades

- Transcripcion de voz a texto en arabe argelino dialectal y en arabe estandar moderno, en escritura arabe.
- Transcripcion de frances en escritura latina bajo la misma etiqueta de idioma arabe, lo que permite manejar enunciados con cambio de codigo arabe-frances.
- Manejo de audio de mas de 30 segundos mediante chunking con la pipeline de transformers (chunk_length_s=30).
- Salida de texto con normalizacion implicita coherente con la empleada en evaluacion (eliminacion de diacriticos y tatweel, mapeo de caracteres dialectales, conversion de digitos).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio mas alla de la transcripcion.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de contenido politico en redes sociales: el modelo esta entrenado y evaluado sobre discurso politico argelino de redes sociales, por lo que es adecuado para monitorizar y archivar intervenciones donde los hablantes alternan dialecto y frances.
- Analisis de desinformacion en audio: el conjunto de evaluacion se centra en discurso politico y de desinformacion, de modo que el modelo sirve para pipelines de verificacion que necesitan transcribir clips cortos con vocabulario dialectal.
- Subtitulado de medios argelinos: con chunking a 30 s puede procesar entrevistas y programas donde el presentador usa MSA y los invitados dialecto, manteniendo el frances en alfabeto latino para su lectura directa.
- Investigacion linguistica sobre cambio de codigo: al conservar la distincion de escritura entre arabe y frances, facilita el analisis de frecuencias de alternancia y de prestamos lexicos en corpus orales.
- Generacion de datos de entrenamiento para otros sistemas: las transcripciones del modelo pueden usarse como pseudo-etiquetas para aumentar corpus argelinos, con revision humana dado el WER de partida.
- Atencion al cliente en centros de llamadas argelinos: para llamadas cortas y con vocabulario acotado, el modelo puede transcribir conversaciones mixtas arabe-frances, aunque el WER en segmentos de cambio de codigo (44,7 %) exige supervision.
- Archivado y busqueda de fondos audiovisuales: la transcripcion permite indexar grabaciones dialectales que los sistemas genericos transcriben mal (Whisper large-v3 sin ajuste da 60,1 % de WER en el mismo conjunto).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre oist/algerian-code-switched-asr-eval (335 segmentos), desglosados por variedad linguistica: DI (dialecto argelino), MSA-DI (mezcla de MSA y dialecto), MSA, CS (cambio de codigo arabe-frances) y FR (frances).

| Metrica | Todos | CS | DI | FR | MSA | MSA-DI |
|---|---|---|---|---|---|---|
| Segmentos | 335 | 19 | 74 | 32 | 83 | 127 |
| WER, articulo (decodificacion SpeechBrain) | 31,3 | 44,0 | 37,5 | 45,7 | 28,6 | 23,5 |
| WER, este repositorio con la pipeline indicada | 31,1 | 44,7 | 36,8 | 40,5 | 28,0 | 24,5 |
| CER, articulo (decodificacion SpeechBrain) | 14,4 | 25,6 | 13,7 | 34,0 | 11,3 | 8,5 |
| CER, este repositorio con la pipeline indicada | 14,0 | 26,6 | 13,5 | 28,7 | 10,8 | 8,8 |

Otros sistemas del articulo sobre el mismo conjunto (WER global, %): Whisper large-v3 sin ajuste fino 60,1; ajustado solo con QASR 59,1; solo con Casablanca 51,2; solo con CAFE 36,6; con Casablanca, CAFE, MLS y QASR 39,4.

Sobre los 843 clips argelinos del split de test de Casablanca, el modelo obtiene 53,7 de WER y 20,1 de CER con la normalizacion del autor (56,1 y 21,3 sin ella), usando model.generate; 788 de esos clips pertenecen al split dev de NADI 2025 Subtask 2 usado para seleccionar checkpoint, por lo que estas cifras son optimistas. Llamar directamente a model.generate en lotes de 16 da 31,4 de WER y 14,5 de CER, y coincide con la hipotesis del articulo en 317 de los 335 segmentos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos mas memoria de activaciones y buffers de audio; en la practica, entre 4 y 8 GB segun tamano de lote y longitud de audio.
- GPU recomendadas: A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o similares para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en fp16; en cuantizaciones de 8 bits o menores cabria en GPUs mas modestas, aunque no se documentan pesos cuantizados para este checkpoint.
- Opciones de despliegue: pipeline de transformers (ejemplo oficial con torch.float16 y device cuda:0), model.generate directo en lotes; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en el conjunto argelino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oist/whisper-large-v3-algerian-code-switched | 1.543.490.560 | 30 s por segmento (chunking) | 31,1 (global) | bigscience-openrail-m | Hugging Face |
| openai/whisper-large-v3 (sin ajuste) | 1.543.490.560 | 30 s por segmento | 60,1 (global) | MIT (modelo base) | Hugging Face |
| Whisper large-v3 ajustado solo con CAFE | 1.543.490.560 | 30 s por segmento | 36,6 (global) | no disponible | no disponible |
| Whisper large-v3 ajustado con Casablanca, CAFE, MLS y QASR | 1.543.490.560 | 30 s por segmento | 39,4 (global) | no disponible | no disponible |

## Limitaciones y advertencias

- El WER global del 31,1 % sigue siendo alto para produccion sin revision humana; en segmentos de cambio de codigo sube al 44,7 % y en frances al 40,5 %.
- El arabe argelino carece de ortografia estandar, por lo que WER y CER cuentan variantes de escritura validas como errores; las cifras infravaloran la calidad percibida.
- El entrenamiento se basa en solo 3,81 horas de audio, lo que limita la cobertura de vocabulario, acentos y condiciones acusticas; el dominio evaluado es discurso politico y de desinformacion en redes sociales.
- Las cifras sobre el split de test de Casablanca (53,7 WER) son optimistas porque 788 de los 843 clips pertenecen al dev usado para seleccionar checkpoint.
- La licencia bigscience-openrail-m impone restricciones adicionales al uso comercial; conviene revisar sus terminos antes de desplegar en producto.
- El prompt de generacion debe mantenerse en `<|ar|><|transcribe|>` incluso para segmentos en frances; cambiarlo puede alterar la escritura de salida.
- No se documentan sesgos demograficos ni geograficos especificos, pero la muestra reducida y de un unico dominio aconseja validacion propia antes de usar en otros contextos.
- Riesgo de alucinacion en audio con ruido, silencios largos o hablantes fuera de dominio, comun en modelos Whisper; se recomienda deteccion de silencios y verificacion de duraciones.
- No hay soporte documentado de tool calling, agentes ni otras modalidades; el uso esta acotado a transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oist/whisper-large-v3-algerian-code-switched
- Conjunto de evaluacion: https://huggingface.co/datasets/oist/algerian-code-switched-asr-eval
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Articulo "What WER Hides: A Closer Look at Algerian Code-Switched ASR": https://hal.science/hal-05741629
- NADI 2025 Subtask 2: https://nadi.dlnlp.ai/2025/
- Corpus CAFE: https://zenodo.org/records/16964503
- Alineador forzado usado para re-segmentar CAFE: https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner
- Libreria jiwer para el calculo de WER y CER: https://github.com/jitsi/jiwer
- Pagina institucional de OIST: https://www.oist.jp/
