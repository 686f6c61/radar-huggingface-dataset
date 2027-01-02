# Saystroke/nemotron-labs-unified-asr-0.6b-gguf

## Resumen

Saystroke/nemotron-labs-unified-asr-0.6b-gguf es una distribucion en formato GGUF (cuantizacion Q8_0) del modelo de reconocimiento automatico del habla nvidia/nemotron-labs-unified-asr-0.6b, preparada por el usuario Saystroke para su uso con el runtime transcribe.cpp. Se trata de un modelo de speech-to-text de 627 millones de parametros (626.702.592 segun los metadatos del Hub) orientado a transcripcion en streaming, con deteccion automatica de idioma y marcas de tiempo, que cubre 25 codigos de idioma europeos.

El modelo esta pensado para inferencia local en el equipo del usuario: el fichero GGUF Q8_0 ocupa 740,4 MB en disco y se integra en la aplicacion Saystroke, que muestra texto parcial mientras se habla. Su relevancia radica en que ofrece un ASR multilingue pequeno y ejecutable sin GPU dedicada de gran tamano, con cobertura de idiomas que incluye espanol, portugues, frances, aleman, italiano, neerlandes, polaco y las lenguas nordicas y balticas, entre otras.

Esta ficha describe la ficha de la cuantizacion publicada por Saystroke, que redistribuye sin cambios la conversion GGUF realizada por handy-computer. Los datos de calidad proceden de mediciones upstream que Saystroke declara no haber reproducido de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automatico del habla; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 626.702.592 (627M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado: nemotron-labs-unified-asr-0.6b-Q8_0.gguf) |
| Idiomas soportados | 25 codigos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | model-specific (licencia propia del modelo, distinta de la licencia MIT de la app Saystroke) |
| Formato de pesos | GGUF |

Datos adicionales: tamano del repositorio 0,7 GB; tamano del fichero Q8_0 740,4 MB; SHA-256 del fichero `53af479a0b724cf53a4c60931bac1808f5cee6d3c0fe52bbd29a310ad8fd662c`; runtime declarado transcribe.cpp; pipeline automatic-speech-recognition.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base nvidia/nemotron-labs-unified-asr-0.6b en la documentacion proporcionada: no se detalla si emplea un encoder de audio tipo transformer, un decoder autoregresivo, una arquitectura hibrida ni el numero de capas o dimensiones. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del corpus, idiomas de entrenamiento, uso de RLHF o DPO) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

Lo unico documentado a nivel de sistema es el modo de funcionamiento: el modelo realiza transcripcion en streaming con deteccion automatica de idioma y generacion de marcas de tiempo, y esta empaquetado en GGUF Q8_0 para ejecutarse mediante transcribe.cpp. La cuantizacion Q8_0 es una conversion del modelo original de NVIDIA realizada por handy-computer y redistribuida sin modificaciones por Saystroke.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) en streaming, con visualizacion de texto parcial durante la locucion.
- Deteccion automatica del idioma de entrada entre los 25 codigos soportados.
- Generacion de marcas de tiempo (timestamps) en la transcripcion.
- Cobertura multilingue de 25 idiomas europeos: bulgaro, croata, checo, danes, neerlandes, ingles, estonio, finlandes, frances, aleman, griego, hungaro, italiano, leton, lituano, maltes, polaco, portugues, rumano, eslovaco, esloveno, espanol, sueco, ruso y ucraniano.
- Ejecucion local en el equipo del usuario mediante el runtime transcribe.cpp, sin envio de audio a servidores externos.
- No se documentan capacidades de vision, audio generativo, tool calling, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Subtitulado en directo de reuniones y videoconferencias: el modelo emite texto parcial mientras se habla y marcas de tiempo, lo que permite generar subtitulos incrementales en herramientas de reunion locales sin depender de servicios en la nube.
- Dictado por voz en aplicaciones de escritorio: con 740,4 MB de pesos y 627M de parametros, la transcripcion puede ejecutarse en el propio portatil del usuario, lo que resulta adecuado para notas personales y redaccion de documentos con requisitos de privacidad.
- Actas automaticas de clases y seminarios: la deteccion de idioma y las marcas de tiempo permiten segmentar grabaciones largas y asignar cada fragmento a un intervalo temporal concreto para su posterior revision.
- Atencion al cliente con registro de llamadas: la cobertura de 25 idiomas europeos hace viable transcribir llamadas entrantes en espanol, portugues, frances, italiano o aleman y almacenar el texto para analitica de calidad.
- Accesibilidad para personas con discapacidad auditiva: la generacion de subtitulos en tiempo real en el dispositivo evita la latencia y el coste de APIs externas de ASR.
- Archivado y busqueda de contenido audiovisual: transcribir grabaciones con marcas de tiempo permite indexar el texto y construir busquedas sobre el contenido hablado de podcasts, entrevistas o videos corporativos.
- Pipelines de investigacion en linguistica computacional: el modelo cubre idiomas con pocos recursos como maltes, esloveno, estonio o letvio, lo que facilita la creacion de corpus transcritos para estudio comparativo de lenguas minoritarias.

## Benchmarks y rendimiento

Los datos siguientes son mediciones upstream de la cuantizacion Q8_0 procedentes de handy-computer; Saystroke declara no haberlas reproducido de forma independiente. Menor tasa de error de palabras (WER) es mejor.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 1,69% |
| FLEURS - es | 3,39% |
| FLEURS - it | 3,28% |
| FLEURS - en | 4,74% |
| FLEURS - pt | 4,84% |
| FLEURS - de | 5,32% |
| FLEURS - fr | 6,21% |
| FLEURS - ru | 7,15% |
| FLEURS - pl | 7,24% |
| FLEURS - nl | 7,75% |
| FLEURS - uk | 9,31% |
| FLEURS - sk | 9,79% |
| FLEURS - hr | 10,44% |
| FLEURS - ro | 10,68% |
| FLEURS - bg | 11,6% |
| FLEURS - cs | 11,63% |
| FLEURS - fi | 12,47% |
| FLEURS - sv | 15,02% |
| FLEURS - et | 16,59% |
| FLEURS - hu | 16,94% |
| FLEURS - da | 17,89% |
| FLEURS - mt | 18,28% |
| FLEURS - lt | 19,96% |
| FLEURS - lv | 21,09% |
| FLEURS - sl | 22,63% |
| FLEURS - el | 29,03% |

No se han publicado resultados de otros benchmarks (tipo MMLU, HumanEval o GSM8K) porque el modelo no es de texto generativo general.

## Requisitos de hardware

- VRAM o memoria necesaria: el fichero Q8_0 ocupa 740,4 MB en disco; hay que anadir memoria para el motor de inferencia y los buffers de audio, por lo que el consumo total se situa por encima de 1 GB de RAM.
- GPU recomendadas: no disponible; la informacion proporcionada no especifica GPUs recomendadas ni aceleracion por GPU.
- Cabe en GPU de consumo: si, dado que los pesos Q8_0 son de 740,4 MB, caben en cualquier GPU consumer moderna (e incluso en GPU integradas con memoria compartida suficiente), aunque no hay datos publicados de rendimiento por modelo concreto.
- Opciones de despliegue: la documentacion cita transcribe.cpp como runtime del fichero GGUF y la aplicacion Saystroke (seccion Models, buscar "Nemotron Labs Unified ASR 0.6B", descargar y usar). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; no se publican cifras de latencia ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas documentados |
|---|---|---|---|---|---|
| Saystroke/nemotron-labs-unified-asr-0.6b-gguf | 627M | no disponible | GGUF Q8_0 | model-specific | 25 |
| nvidia/nemotron-labs-unified-asr-0.6b | 627M | no disponible | pesos originales (formato no detallado) | no disponible en la informacion proporcionada | 25 |
| handy-computer/nemotron-labs-unified-asr-0.6b-gguf | 627M | no disponible | GGUF | no disponible en la informacion proporcionada | 25 |

El repositorio de Saystroke es una redistribucion sin cambios de la conversion GGUF de handy-computer, por lo que funcionalmente es equivalente a esa cuantizacion; la diferencia esta en el empaquetado, la documentacion orientada a la app Saystroke y el enlace a su licencia y aviso de creditos. No se dispone en la informacion proporcionada de resultados comparativos con otros modelos ASR (por ejemplo Whisper) ni de datos de arquitectura o rendimiento de esos modelos que permitan una comparacion cifrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos por acento, genero, edad ni por idioma.
- Riesgo de alucinacion: propio de los sistemas ASR; no se documenta comportamiento en audio ruidoso, silencios, musica o voz solapada.
- Diferencias de rendimiento entre idiomas: los WER de FLEURS varian de forma sustancial, desde 3,28% en italiano hasta 29,03% en griego; los idiomas balticos y el esloveno superan el 19%. Para lenguas con WER alto, el modelo es menos fiable en produccion.
- Verificacion de calidad: las cifras de WER proceden de mediciones upstream y Saystroke declara explicitamente no haberlas reproducido; conviene validar con un conjunto propio del dominio objetivo.
- Restricciones de licencia: el modelo tiene licencia model-specific, distinta de la licencia MIT de la aplicacion Saystroke. Es obligatorio revisar el fichero LICENSE enlazado antes de cualquier uso comercial o redistribucion.
- Ambito de la cuantizacion: solo se publica Q8_0; no hay versiones Q4, Q5 ni otras con menor huella de memoria.
- Contexto y duracion: la informacion proporcionada no especifica longitud maxima de audio ni de contexto, por lo que no puede garantizarse el comportamiento con grabaciones muy largas.
- Runtime: la documentacion apunta a transcribe.cpp y a la app Saystroke; no consta soporte verificado en otros runtimes GGUF.
- Credito y trazabilidad: la redistribucion es sin cambios y el SHA-256 del fichero esta publicado, pero la responsabilidad del modelo base es de NVIDIA.

## Enlaces

- Hugging Face (repositorio de esta cuantizacion): https://huggingface.co/Saystroke/nemotron-labs-unified-asr-0.6b-gguf
- Modelo original: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Conversion GGUF original (handy-computer): https://huggingface.co/handy-computer/nemotron-labs-unified-asr-0.6b-gguf
- Fichero de pesos Q8_0: https://huggingface.co/Saystroke/nemotron-labs-unified-asr-0.6b-gguf/resolve/main/nemotron-labs-unified-asr-0.6b-Q8_0.gguf
- Licencia del modelo: https://huggingface.co/Saystroke/nemotron-labs-unified-asr-0.6b-gguf/blob/main/LICENSE
- Creditos y aviso: https://huggingface.co/Saystroke/nemotron-labs-unified-asr-0.6b-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Mediciones upstream citadas: https://huggingface.co/handy-computer/nemotron-labs-unified-asr-0.6b-gguf/blob/b4e9896606dea32ab54d35ad8751e54864fb1af2/README.md
