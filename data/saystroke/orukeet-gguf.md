# Saystroke/orukeet-gguf

## Resumen

Orukeet (en su variante GGUF redistribuida por Saystroke) es un modelo de reconocimiento automatico del habla (ASR) orientado a la transcripcion posterior a la grabacion, con 627 millones de parametros y soporte para 25 codigos de idioma, entre ellos el espanol. El modelo original lo desarrolla oruk (`oruk/orukeet`); Saystroke lo redistribuye sin cambios en cuantizacion Q8_0 para su uso dentro de la aplicacion Saystroke, con inferencia local mediante el runtime `transcribe.cpp`.

La relevancia de esta ficha reside en que permite transcripcion multilingue en local con un peso en disco de 739,5 MB, sin depender de servicios en la nube. Incluye deteccion automatica de idioma y generacion de marcas de tiempo, y publica mediciones de tasa de error de palabra (WER) por idioma sobre LibriSpeech y FLEURS.

Hay que tener presente que se trata de una redistribucion de terceros: Saystroke no ha reproducido de forma independiente las puntuaciones publicadas, que proceden de la conversion GGUF de Handy Computer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de speech-to-text, sin detalle arquitectonico en la informacion proporcionada) |
| Parametros totales | 627 M (627.052.166 segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repositorio) |
| Idiomas soportados | 25 codigos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (`orukeet-Q8_0.gguf`, 739,5 MB en disco) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (no se indica si es un transformer encoder-decoder, un CTC, un modelo de atencion etc.), ni el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Lo unico documentado es que se trata de un modelo de reconocimiento automatico del habla de 627 millones de parametros, con deteccion automatica de idioma y produccion de marcas de tiempo.

La variante distribuida aqui es una conversion a GGUF con cuantizacion Q8_0 realizada por Handy Computer a partir de `oruk/orukeet`, y redistribuida sin cambios por Saystroke. El fichero incluye un hash SHA-256 publicado (`68cd64b2a6c3c747f0a9f109884ed75b277c266c0fb8e5888c5a9f4d824fb9f7`), lo que permite verificar la integridad de la descarga. El runtime de ejecucion es `transcribe.cpp`.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas, incluidos espanol, ingles, frances, aleman, italiano, portugues, ruso, polaco, neerlandes y la practica totalidad de las lenguas oficiales de la UE.
- Deteccion automatica del idioma de la pista de audio.
- Generacion de marcas de tiempo sobre la transcripcion.
- Flujo de uso orientado a la transcripcion posterior a la grabacion: se graba y, al detener la grabacion, el modelo produce el transcript.
- Inferencia completamente local, sin envio de audio a servicios externos.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento explicito; el modelo es puramente ASR.

## Casos de uso

- Trabajo local dentro de Saystroke: el usuario descarga el modelo desde el catalogo de modelos de la aplicacion (buscar "Orukeet", pulsar Download y luego Use) y obtiene el transcript al detener la grabacion. Es el caso de uso principal documentado por el autor de la redistribucion.
- Actas y notas de reuniones multilenguaje: con deteccion automatica de idioma y marcas de tiempo, se pueden procesar reuniones en las que participan hablantes de distintos idiomas sin configurar el idioma manualmente.
- Subtitulado offline: las marcas de tiempo permiten alinear el texto con el audio y generar subtitulos sin depender de un servicio cloud, algo relevante por privacidad y por entornos sin conectividad.
- Dictado de documentos en espanol o en las lenguas europeas de cobertura: el WER publicado en FLEURS para espanol es del 3,75 %, lo que lo hace adecuado para dictado asistido y revision posterior.
- Transcripcion de soporte o atencion al cliente con requisitos de privacidad: al ejecutarse en local, la leyenda puede entrar como pista de audio en un flujo sin salida a internet.
- Procesamiento por lotes de archivos de audio personales o de investigacion: con 739,5 MB en disco, cabe en portatiles y en servidores ligeros, lo que permite transcripciones masivas sin coste por minuto.
- Normalizacion y busqueda de contenido audiovisual: transcripcion multilingue combinada con marcas de tiempo para indexar archivos de audio.

## Benchmarks y rendimiento

Las mediciones proceden de la documentacion aguas arriba (conversion GGUF de Handy Computer) y Saystroke indica expresamente que no las ha reproducido de forma independiente. Se trata de tasa de error de palabra (WER), donde valores mas bajos son mejores.

| Evaluacion | WER |
|---|---:|
| LibriSpeech test-clean | 1,86 % |
| FLEURS · bg | 11,14 % |
| FLEURS · hr | 11,26 % |
| FLEURS · cs | 10,22 % |
| FLEURS · da | 16,58 % |
| FLEURS · nl | 6,93 % |
| FLEURS · en | 4,43 % |
| FLEURS · et | 15,16 % |
| FLEURS · fi | 11,88 % |
| FLEURS · fr | 6,17 % |
| FLEURS · de | 5,64 % |
| FLEURS · el | 33,12 % |
| FLEURS · hu | 13,53 % |
| FLEURS · it | 3,11 % |
| FLEURS · lv | 19,53 % |
| FLEURS · lt | 17,72 % |
| FLEURS · mt | 17,18 % |
| FLEURS · pl | 7,35 % |
| FLEURS · pt | 4,56 % |
| FLEURS · ro | 10,86 % |
| FLEURS · ru | 6,7 % |
| FLEURS · sk | 8,99 % |
| FLEURS · sl | 24,0 % |
| FLEURS · es | 3,75 % |
| FLEURS · sv | 13,26 % |
| FLEURS · uk | 6,53 % |

No hay en la informacion proporcionada resultados de benchmarks comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El fichero Q8_0 ocupa 739,5 MB en disco y la documentacion indica que hay que reservar memoria adicional para el motor de inferencia y los buffers de audio, sin cifrarlo.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion local en el ordenador del usuario mediante `transcribe.cpp`.
- Si cabe en GPU de consumo: por tamano de pesos (739,5 MB en Q8_0) deberia caber con holgura en tarjetas de consumo con 4 GB o mas de VRAM; no obstante, la documentacion no publica requisitos minimos ni pruebas de funcionamiento en GPU concretas.
- Opciones de despliegue: el runtime documentado es `transcribe.cpp`, integrado en la aplicacion Saystroke. No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI para este fichero.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada que permitan contrastar Orukeet con alternativas ASR (segun calidad WER, soporte multilingue, licencia o despliegue). El propio autor de la redistribucion sugiere comparar resultados solo sobre el mismo idioma y el mismo conjunto de prueba, pero no publica dicha comparativa.

| Modelo | Parametros | Idiomas | Formato | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| Orukeet (GGUF Q8_0, Saystroke) | 627 M | 25 | GGUF | CC BY-SA 4.0 | WER 1,86 % en LibriSpeech test-clean; 3,75 % en FLEURS es |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una redistribucion sin cambios; la calidad depende integramente del modelo original `oruk/orukeet` y de la cuantizacion Q8_0 de Handy Computer.
- Las metricas de WER no han sido reproducidas de forma independiente por Saystroke. Deben considerarse cifras del autor de la conversion GGUF.
- Calidad muy desigual por idioma: el WER en FLEURS varia entre el 3,11 % (italiano) y el 33,12 % (griego); esloveno (24,0 %), leton (19,53 %), lituano (17,72 %), maltes (17,18 %) y danes (16,58 %) presentan errores altos para uso en produccion sin revision.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta especificamente para ASR, aunque cualquier modelo de transcripcion puede generar texto incorrecto o repetido en audio ruidoso o con hablantes fuera de la distribucion esperada; no hay evidencia publicada en esta ficha.
- Longitud de contexto y duracion maxima de audio procesable: no disponible, es una limitacion practica por decidir en produccion.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribucion, indicacion de cambios y compartir bajo la misma licencia las obras derivadas. Debe revisarse si se integra el modelo en un producto propietario.
- La licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke; ambas deben respetarse por separado.
- Requisitos de memoria: los 739,5 MB son el tamano en disco; hay que sumar la memoria del motor y los buffers de audio, no cuantificados.
- No hay documentacion de arquitectura interna, datos de entrenamiento, context window, latencia ni throughput, lo que limita la evaluacion tecnica y la planificacion de capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/orukeet-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/orukeet-gguf/resolve/main/orukeet-Q8_0.gguf?download=true
- Licencia del repositorio: https://huggingface.co/Saystroke/orukeet-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/orukeet-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/oruk/orukeet
- Conversion GGUF de referencia: https://huggingface.co/handy-computer/orukeet-gguf/blob/ab8536716c3aa03d49c4c36c0dae6a3da71210b8/README.md
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
