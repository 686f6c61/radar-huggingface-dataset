# shefowl/nemotron-3.5-asr-streaming-0.6b-pl

## Resumen

Nemotron 3.5 ASR Streaming 0.6B — Polish es un ajuste fino (fine-tune) del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` para reconocimiento automatico del habla (ASR) en polaco. Lo publica el usuario `shefowl` y esta pensado especificamente para transcripcion en streaming de baja latencia, con un tamano de chunk de 560 ms. El modelo resuelve el problema de transcribir polaco en tiempo real con una calidad notablemente superior a la del modelo base multilingue, especialmente en dominios formales y medicos.

Arquitectura: FastConformer cache-aware con decodificador RNNT (transducer). Cuenta con 648.268.960 parametros totales (0,65 B) y esta entrenado sobre aproximadamente 1.500 horas de habla polaca en una unica GPU de consumo AMD. Es relevante ahora porque demuestra que es posible obtener mejoras sustanciales en un idioma concreto con recursos modestos, y porque en dictado medico supera incluso a su modelo profesor offline.

El autor lo publica como version experimental de investigacion. En habla parlamentaria y medica reduce los errores del modelo base entre un 52% y un 68%, mientras que en habla leida, conversacional y de campo lejano la mejora es de entre un 18% y un 40%. Sigue por detras de los mejores modelos offline en esos dominios mas dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware + RNNT (transducer) |
| Parametros totales | 648.268.960 (0,65 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto de atencion de streaming [56, 6], chunk de 560 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.nemo` (NeMo); repo de 5,1 GB |
| Libreria | NeMo |
| Modelo base | nvidia/nemotron-3.5-asr-streaming-0.6b |
| Relacion con el modelo base | fine-tune |
| Latencia de chunk | 560 ms |
| Tamano del repo | 5,1 GB |

## Arquitectura y entrenamiento

El modelo es un FastConformer con atencion cache-aware, disenado para inferencia en streaming con un contexto de atencion de `[56, 6]` y chunks de 560 ms. El decodificador es un RNNT (transducer), lo que permite emitir tokens de forma incremental conforme llega el audio sin necesidad de reprocesar la secuencia completa. El vocabulario multilingue del modelo base (unas 13.000 unidades) fragmenta las palabras polacas en una media de 3,8 tokens, frente a 2,8 del modelo offline de referencia, lo que el autor identifica como una de las causas de la brecha de precision en algunos dominios.

El entrenamiento se realizo sobre aproximadamente 1.500 horas de habla polaca en una unica GPU de consumo AMD, en varias etapas. Las etiquetas de entrenamiento incorporaron las salidas del modelo offline `parakeet-tdt-0.6b-v3` como profesor (destilacion). El autor indica que las etapas 2 y 3 anadieron unas 580 horas de habla nueva y solo movieron los resultados de habla leida y conversacional entre 1 y 2 puntos, lo que sugiere rendimientos decrecientes con mas datos en esos dominios. No se detalla la composicion exacta del dataset ni si hubo RLHF o DPO (no aplica en un modelo ASR). La innovacion principal es la combinacion de streaming cache-aware de baja latencia con un ajuste fino por dominio que supera al profesor offline en dictado medico.

## Capacidades

- Reconocimiento automatico del habla en polaco en modo streaming, con emision incremental de palabras.
- Transcripcion de habla parlamentaria y formal con alta precision (5,5% WER en el conjunto de validacion de sesiones del Sejm).
- Dictado medico en consulta y en portal online, con rendimiento superior al modelo offline profesor en hablantes no vistos.
- Manejo de audio telefonico de 8 kHz y de dialogos telefonicos.
- Robustez razonable en escenarios de campo lejano simulado (far-field).
- Escritura de numeros en digitos en la salida.
- Eliminacion de muletillas ("yy", "no") y falsos comienzos en la transcripcion.
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales (vision o audio mas alla del ASR).

## Casos de uso

- Subtitulado en directo y dictado en tiempo real: el modelo emite palabras a medida que se pronuncian con chunks de 560 ms, adecuado para captions en vivo donde la latencia importa mas que la precision maxima.
- Dictado medico en consulta: con un WER del 16,4% en hablantes no vistos de ADMEDVOICE en salas de clinica, es apto para transcribir notas dictadas por personal sanitario, superando al modelo offline profesor en ese dominio.
- Dictado medico via portal online: con un 18,4% de WER, sirve para transcripcion de informes medicos enviados por profesionales desde un portal web.
- Transcripcion de sesiones parlamentarias y reuniones formales: el 5,5% de WER en sesiones de comisiones del Sejm lo hace util para actas y transcripciones de organos legislativos o juntas.
- Primera pasada en streaming con rescoring offline: el autor propone usarlo como transcripcion rapida en streaming y despues rescoring con un modelo offline al final de cada enunciado, combinando latencia baja con precision final.
- Atencion telefónica y call centers: con un 57,1% de WER en audio de 8 kHz de DiaBiz, puede emplearse para transcripcion de llamadas y analitica de conversaciones, aunque con precision limitada en ese dominio.
- Transcripcion de entrevistas y conversaciones: con un 21,8% de WER en entrevistas (SpokesMix) y un 29,0% en conversaciones (SpokesBiz), resulta util para generar borradores de transcripcion que luego se revisan manualmente.

## Benchmarks y rendimiento

Resultados en WER (%, menor es mejor), texto en minusculas y sin puntuacion, ambos modelos en streaming a 560 ms de chunk:

| Conjunto de test | Modelo base | Este modelo | Errores eliminados |
|---|---|---|---|
| Parliament (sesiones del Sejm) | 17,5 | 5,5 | −68% |
| Dictado medico, salas de clinica (ADMEDVOICE, 6 hablantes) | 45,6 | 16,4 | −64% |
| Dictado medico, portal online (ADMEDVOICE, 7 hablantes) | 38,4 | 18,4 | −52% |
| Dictado medico, campo lejano simulado | 63,1 | 30,8 | −51% |
| CLARIN-PL Mobile, campo lejano simulado | 53,3 | 31,9 | −40% |
| Conversaciones (PELCRA SpokesBiz) | 45,5 | 29,0 | −36% |
| Conversaciones, campo lejano simulado | 65,4 | 42,2 | −36% |
| FLEURS, campo lejano simulado | 46,6 | 30,3 | −35% |
| CLARIN-PL Mobile (leido, telefono) | 25,6 | 17,0 | −33% |
| FLEURS pl (leido) | 21,1 | 14,5 | −31% |
| Dialogos telefonicos (LUNA) | 49,1 | 34,4 | −30% |
| Call center, 8 kHz (DiaBiz) | 74,4 | 57,1 | −23% |
| Entrevistas (PELCRA SpokesMix) | 27,7 | 21,8 | −21% |
| PWr AZON (leido) | 10,6 | 8,7 | −18% |

Comparacion con el modelo offline profesor `parakeet-tdt-0.6b-v3`:

| Conjunto de test | Este modelo (streaming) | parakeet-tdt-0.6b-v3 (offline) |
|---|---|---|
| Dictado medico, salas de clinica | 16,4 | 23,9 |
| Dictado medico, portal online | 18,4 | 22,4 |
| Dictado medico, campo lejano simulado | 30,8 | 31,9 |
| FLEURS pl | 14,5 | 7,3 |
| CLARIN-PL Mobile | 17,0 | 8,9 |
| Conversaciones (SpokesBiz) | 29,0 | 22,2 |
| Entrevistas (SpokesMix) | 21,8 | 14,9 |
| Dialogos telefonicos (LUNA) | 34,4 | 27,5 |
| Call center, 8 kHz (DiaBiz) | 57,1 | 45,9 |
| FLEURS, campo lejano simulado | 30,3 | 18,6 |
| CLARIN-PL Mobile, campo lejano simulado | 31,9 | 18,5 |
| Conversaciones, campo lejano simulado | 42,2 | 32,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 648 millones de parametros, el modelo en precision completa ocupa aproximadamente 2,6 GB de pesos (calculado como 648 M x 4 bytes); en fp16 unos 1,3 GB. El repo completo ocupa 5,1 GB.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabe en cualquier GPU de consumo con al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores.
- El autor lo entreno en una unica GPU de consumo AMD, lo que confirma que el modelo es manejable en hardware modesto.
- Opciones de despliegue: NeMo (script `speech_to_text_cache_aware_streaming_infer.py` y API Python `ASRModel.restore_from`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia: chunk de 560 ms con contexto de atencion `[56, 6]`.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Contexto/latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Nemotron 3.5 ASR Streaming 0.6B — Polish) | 0,65 B | Streaming (FastConformer-RNNT) | chunk 560 ms | OpenMDW-1.1 | Hugging Face, NeMo |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 0,6 B | Streaming | chunk 560 ms | no disponible en la informacion | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | Offline | utterance completa | no disponible en la informacion | Hugging Face |

Frente al modelo base, este fine-tune mejora en todos los conjuntos evaluados (entre un 18% y un 68% de errores eliminados). Frente a `parakeet-tdt-0.6b-v3`, pierde en habla leida, conversacional, telefonica y de campo lejano, pero gana en dictado medico (16,4 frente a 23,9 en clinica; 18,4 frente a 22,4 en portal) y en campo lejano medico (30,8 frente a 31,9), ademas de ofrecer streaming con baja latencia que el modelo offline no proporciona.

## Limitaciones y advertencias

- Version experimental de investigacion: el propio autor la califica como tal y advierte de que un modelo offline sera mas preciso si no se necesita streaming palabra a palabra.
- En habla leida y de campo lejano comete aproximadamente el doble de errores que los mejores modelos offline abiertos.
- El vocabulario multilingue del modelo base fragmenta el polaco en 3,8 tokens por palabra (frente a 2,8 del profesor), lo que limita la precision en algunos dominios.
- El modelo escribe numeros en digitos mientras algunas referencias los escriben con letras, lo que infla el WER medido.
- Elimina muletillas y falsos comienzos, lo que puede diferir de transcripciones literales esperadas.
- Solo soporta polaco; no hay capacidades multilingues.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado especificamente para ASR en la informacion disponible.
- Licencia OpenMDW-1.1: conviene revisar los terminos en el enlace oficial antes de uso comercial.
- El rendimiento en audio de 8 kHz de call center es bajo (57,1% WER), por lo que no es recomendable para produccion en ese dominio sin revision.
- No se documentan cuantizaciones ni formatos alternativos a `.nemo`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/nemotron-3.5-asr-streaming-0.6b-pl
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo profesor offline: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
