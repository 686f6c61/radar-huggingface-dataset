# PrinceAlhassanNasamu/tekyerema-asr-ctc-ewe-v3

## Resumen

tekyerema-asr-ctc-ewe-v3 es un modelo de reconocimiento automatico del habla (ASR) para el idioma ewe, una lengua gbe hablada principalmente en Ghana y Togo. Lo desarrolla Prince Nasamu Alhassan en el contexto del servicio linguistico Tekyerema, un proyecto de investigacion originado en un hackathon y orientado a lenguas de Ghana con escasos recursos digitales. El modelo parte del checkpoint KhayaAI/w2v-bert-gjn_maw_gur_dag_dga_kus_lxn_wlx_xon_xsm_en, un bundle entrenado con varias lenguas del norte de Ghana en el que el ewe no esta presente.

Arquitectonicamente es un wav2vec2-BERT con cabeza CTC (AutoModelForCTC) y 605,7 millones de parametros, empaquetado en safetensors y consumible mediante la libreria transformers. La revision actual, publicada el 18 de octubre de 2026, es una continuacion del modelo de septiembre entrenada durante 2.128 pasos sobre 25.730 clips (96,5 horas) de WAXAL Ewe y audio de la Biblia en ewe, y reporta mejoras de WER en ambos conjuntos de prueba.

Su relevancia es doble: por un lado, aporta un reconocedor funcional para una lengua de bajos recursos; por otro, la propia model card documenta con detalle un resultado negativo previo y una correccion metodologica en la evaluacion, lo que lo convierte en un caso instructivo sobre bases de modelos inadecuadas, contaminacion de conjuntos de prueba y validacion en lenguas minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-BERT con cabeza CTC (AutoModelForCTC) |
| Parametros totales | 605.731.700 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada a 16 kHz mono) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewe (ee) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un wav2vec2-BERT afinado con objetivo CTC para transcripcion de audio a texto. La entrada es audio mono a 16 kHz procesado con AutoProcessor, y la salida son logits por fotograma que se decodifican con argmax y batch_decode. El checkpoint base es el bundle multilingue de KhayaAI para lenguas del norte de Ghana (gjn, maw, gur, dag, dga, kus, lxn, wlx, xon, xsm) mas ingles, en el que el ewe no figura; por ello, los caracteres propios del ewe como ɖ, ɗ y ƒ entraron en el vocabulario como embeddings inicializados aleatoriamente.

La revision de septiembre se entreno sobre waxal_ewe (14.050 filas) mas un corpus de navegacion en ewe (6.000), con LR 3e-5, 3 epocas, batch 64 y una perdida de validacion final de 0,4488 en 942 pasos. La revision de octubre continuo ese modelo durante 2.128 pasos sobre 25.730 clips (96,5 horas) de WAXAL Ewe y audio de la Biblia en ewe. No se documenta uso de RLHF ni DPO, ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de voz a texto en ewe a partir de audio mono de 16 kHz.
- Decodificacion CTC por fotograma con salida de logits y vocabulario especifico del ewe.
- Manejo de caracteres especiales del ewe (ɖ, ɗ, ƒ) tras el ajuste fino.
- Inferencia estandar en transformers con AutoProcessor y AutoModelForCTC.
- No dispone de tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio de entrada mas alla del ASR ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ewe; el resto de lenguas del modelo base no se evalua en esta ficha.

## Casos de uso

- Transcripcion de reuniones y actas comunitarias en ewe: el modelo convierte grabaciones de voz en texto para documentacion administrativa y archivo, aprovechando que el checkpoint de octubre se entreno con hablantes multiples de WAXAL Ewe.
- Subtitulado de contenido audiovisual en ewe: permite generar subtitulos automaticos para videos educativos o divulgativos, con la advertencia de que el WER en habla leida ronda el 0,24-0,34 y requiere revision humana.
- Digitalizacion de material religioso en ewe: la mejora reportada en el conjunto Bible Ewe (WER de 0,581 a 0,236) lo hace util para transcribir sermones y lecturas, siempre que se respete la licencia no comercial.
- Investigacion linguistica y creacion de corpus: sirve para alinear audio y texto en ewe y ampliar recursos de una lengua de bajos recursos, con la cautela de que la evaluacion se hizo sobre texto leido y traducido automaticamente.
- Prototipos de asistentes de voz para servicios publicos en Ghana: puede integrarse en una demo de dictado o busqueda por voz en ewe, aunque no existe corpus de comandos telefonicos naturales y el rendimiento en campo no esta medido.
- Evaluacion comparativa de arquitecturas ASR: el modelo documenta el efecto de partir de una base inadecuada frente a una base correcta, lo que lo hace util como referencia metodologica en experimentos de adaptacion de lenguas.
- Educacion y alfabetizacion: transcripcion de grabaciones de aula o materiales de lectura en ewe para generar ejercicios, asumiendo revision humana por el riesgo de errores en palabras con caracteres especiales.

## Benchmarks y rendimiento

Resultados publicados en la model card. La comparacion de septiembre se realizo el 2026-09-01 05:45 UTC con las mismas tres configuraciones, 100 clips y el mismo arnes de evaluacion, midiendo WER:

| Configuracion | tekyerema-asr-mms-ewe | Este modelo (septiembre) |
|---|---|---|
| bible_Ewe_ewe | 50,7 | 57,8 |
| jw_ewe_ewe | 70,9 | 76,7 |
| unicef_ewe | 56,9 | 58,9 |
| WER medio | 59,5 | 64,5 |
| CER medio | 17,8 | 18,8 |

Evolucion de la revision de octubre frente a la de septiembre:

| Conjunto de prueba | WER antes → despues | CER antes → despues |
|---|---|---|
| WAXAL Ewe (muchos hablantes) | 0,361 → 0,344 | 0,106 → 0,101 |
| Bible Ewe | 0,581 → 0,236 | 0,162 → 0,077 |

La model card retira explicitamente la cifra publicada de 54,8 / 16,1 para el modelo MMS, porque promediaba waxal_Ewe_ewe, su propio conjunto de entrenamiento, donde obtiene 40,5. La cifra honesta es 59,5 / 17,8.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 605,7 millones de parametros, en fp32 serian unos 2,4 GB de pesos y en fp16 unos 1,2 GB, mas activaciones y buffers de audio.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutar la inferencia en fp32 o fp16.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no hay medicion publicada.
- Opciones de despliegue: transformers con AutoProcessor y AutoModelForCTC es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no son las herramientas habituales para CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tekyerema-asr-ctc-ewe-v3 | 605,7 M | no disponible | WER 0,344 en WAXAL Ewe; 0,236 en Bible Ewe | cc-by-nc-4.0 | Hugging Face |
| tekyerema-asr-mms-ewe | no disponible | no disponible | WER medio 59,5; CER medio 17,8 en la evaluacion de septiembre | no disponible en esta ficha | Hugging Face |
| tekyerema-asr-ctc-ewe | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| KhayaAI/w2v-bert-gjn_maw_gur_dag_dga_kus_lxn_wlx_xon_xsm_en | no disponible | no disponible | no evaluado en ewe (lengua ausente del bundle) | no disponible en esta ficha | Hugging Face |

La propia model card recomienda tekyerema-asr-mms-ewe como el modelo a usar para ewe, pese a que la revision de octubre de este modelo mejora sus cifras en los conjuntos reportados.

## Limitaciones y advertencias

- La revision de septiembre fue rechazada por el autor y no debe presentarse como una mejora; se mantiene publica como registro de un resultado negativo.
- El modelo base no incluia el ewe, por lo que los caracteres ɖ, ɗ y ƒ partieron de embeddings aleatorios; esto limita la calidad en palabras que los contienen.
- El audio derivado de escrituras no generaliza al habla espontanea: los conjuntos con pocos narradores y divididos por clip en lugar de por hablante producen cifras enganosas. La cifra publica de 11,69 en bible_Kusaal se declara invalida y no debe citarse.
- La evaluacion se realiza sobre texto leido y traducido automaticamente; no existe corpus de comandos telefonicos naturales en estas lenguas, por lo que las cifras son optimistas en fraseo y pesimistas en cambio de codigo.
- Riesgo de alucinacion y de errores de transcripcion en audio ruidoso, con acentos no representados o con code-switching; se recomienda revision humana en produccion.
- La licencia cc-by-nc-4.0 prohibe el uso comercial.
- Es un trabajo de investigacion surgido de un hackathon, no un producto con soporte.
- No se han publicado datos sobre sesgos demograficos ni sobre el equilibrio de hablantes del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc-ewe-v3
- Modelo base: https://huggingface.co/KhayaAI/w2v-bert-gjn_maw_gur_dag_dga_kus_lxn_wlx_xon_xsm_en
- Modelo recomendado para ewe (MMS): https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-mms-ewe
- Version anterior de la linea CTC para ewe: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc-ewe
- Twi v1: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc
- Twi v2: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc-twi-v2
- Kusaal MMS: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-mms-kus
- Kusaal CTC v2: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-ctc-kus-v2
- Kusaal baseline de terceros: https://huggingface.co/PrinceAlhassanNasamu/kasa42-asr
- Dagbani MMS: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-mms-dag
- Hausa MMS: https://huggingface.co/PrinceAlhassanNasamu/tekyerema-asr-mms-hau
- Whisper large v3 turbo adaptado a ingles: https://huggingface.co/PrinceAlhassanNasamu/whisper-large-v3-turbo-tekyerema-eng
