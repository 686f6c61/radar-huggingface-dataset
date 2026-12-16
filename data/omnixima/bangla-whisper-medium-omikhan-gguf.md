# omnixima/bangla-whisper-medium-omikhan-gguf

## Resumen

`omnixima/bangla-whisper-medium-omikhan-gguf` es una conversion a formato GGUF del modelo `OmiKhan/bangla-asr-whisper-medium`, un fine-tune de Whisper Medium orientado al reconocimiento automatico del habla (ASR) en bengali. Lo publica el usuario omnixima como parte del ecosistema de [transcribe.cpp](https://github.com/omnixima/transcribe.cpp) y de la aplicacion de dictado offline Kothon, y esta pensado para ejecutar transcripciones en local sin depender de servicios en la nube.

El modelo base es un Whisper Medium de 763.874.400 parametros (aproximadamente 764 millones), derivado a su vez de `bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium`. La unica cuantizacion publicada es Q8_0, con un tamano de repositorio de 0,8 GB, lo que facilita su despliegue en equipos de consumo. La licencia es Apache-2.0, heredada del modelo original.

Su relevancia radica en que cubre un nicho poco atendido: ASR de calidad para bengali en un formato portable (GGUF) compatible con motores de inferencia locales, lo que permite integrarlo en aplicaciones de escritorio o moviles sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 763.874.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper Medium, 30 s por segmento) |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | bengali (bn); el vocabulario conserva todos los idiomas de Whisper, pero el fine-tune esta orientado a bengali |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper Medium, un transformer encoder-decoder disenado para transcripcion de audio, con aproximadamente 764 millones de parametros. El proceso de publicacion consistio en convertir el modelo `OmiKhan/bangla-asr-whisper-medium` mediante el conversor de Whisper de transcribe.cpp, conservando el vocabulario multilingue completo, y posteriormente cuantizarlo a Q8_0.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune original. El modelo base de partida es `bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium`, un fine-tune previo para ASR regional de bengali. Todo el merito del entrenamiento corresponde a OmiKhan y BengaliAI, segun indica la model card.

## Capacidades

- Reconocimiento automatico del habla en bengali (transcripcion de audio a texto).
- Ejecucion local y offline mediante transcribe.cpp y la aplicacion Kothon.
- Compatibilidad con el vocabulario multilingue de Whisper, aunque el rendimiento esperado fuera del bengali es limitado.
- Recomendado ejecutarlo con el idioma fijado explicitamente a bengali.
- Funciona mejor con audio muy claro; la model card lo describe como modelo experimental.
- No se documentan capacidades de traduccion, tool calling, agentes ni vision.

## Casos de uso

- Dictado offline en bengali: integrado en Kothon como modelo experimental para transcribir voz a texto en escritorio sin conexion a internet, aprovechando el formato GGUF y el bajo peso (0,8 GB).
- Transcripcion de reuniones y notas de voz: procesar grabaciones en bengali en local con transcribe.cpp, evitando enviar audio a servicios externos por privacidad.
- Subtitulado de contenido en bengali: generar subtitulos para videos o podcasts en bengali cuando la calidad del audio es alta.
- Aplicaciones educativas: transcripcion de clases o materiales didacticos en bengali para su posterior indexacion o busqueda.
- Prototipado de pipelines ASR: servir como punto de partida rapido para desarrolladores que necesiten un modelo Whisper en bengali en formato GGUF antes de evaluar alternativas mas precisas.
- Investigacion en ASR de bajo recurso: comparar el comportamiento de fine-tunes de Whisper Medium en bengali frente al modelo base y a otras variantes de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de Q8_0 con un archivo de aproximadamente 0,8 GB, la huella de memoria ronda 1-2 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion local mediante transcribe.cpp, por lo que puede funcionar en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM, aunque no hay datos confirmados.
- Opciones de despliegue: transcribe.cpp (motor principal), Kothon (aplicacion de dictado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omnixima/bangla-whisper-medium-omikhan-gguf | 763.874.400 | no disponible | sin benchmarks publicados | Apache-2.0 | GGUF (transcribe.cpp) |
| omnixima/bengaliai-whisper-medium-gguf | no disponible | no disponible | recomendado como modelo preciso por Kothon | no disponible | GGUF |
| OmiKhan/bangla-asr-whisper-medium | no disponible | no disponible | sin benchmarks publicados | no disponible | pesos originales |

La model card senala que `omnixima/bengaliai-whisper-medium-gguf` es el modelo preciso recomendado por Kothon, mientras que esta variante se ofrece como experimental.

## Limitaciones y advertencias

- Modelo experimental segun la model card; funciona mejor solo con audio muy claro.
- Orientado exclusivamente a bengali; el rendimiento en otros idiomas no esta garantizado aunque el vocabulario los conserve.
- No hay benchmarks publicados que respalden su precision frente a alternativas.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos Whisper, especialmente con audio ruidoso o acentos no vistos en entrenamiento.
- Sesgos conocidos: no disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/omnixima/bangla-whisper-medium-omikhan-gguf
- Modelo base: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Modelo de partida: https://huggingface.co/bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium
- Motor transcribe.cpp: https://github.com/omnixima/transcribe.cpp
- Aplicacion Kothon: https://github.com/Omnixima/kothon
- Modelo alternativo recomendado: https://huggingface.co/omnixima/bengaliai-whisper-medium-gguf
