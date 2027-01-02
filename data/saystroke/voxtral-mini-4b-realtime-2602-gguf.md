# Saystroke/voxtral-mini-4b-realtime-2602-gguf

## Resumen

Voxtral Mini 4B Realtime es un modelo de reconocimiento automático del habla (ASR) orientado a transcripción en streaming, desarrollado por Mistral AI y redistribuido en formato GGUF por Saystroke. Con 4,4 mil millones de parámetros y una ventana de audio en tiempo real, el modelo convierte voz en texto de forma incremental, mostrando transcripciones parciales mientras el usuario habla, con detección automática de idioma entre 13 códigos lingüísticos.

Esta publicación concreta es una cuantización Q8_0 en GGUF de 4,73 GB del modelo base `mistralai/Voxtral-Mini-4B-Realtime-2602`, preparada para ejecutarse con el runtime `transcribe.cpp` de Saystroke. La redistribución conserva los pesos sin modificar y mantiene la licencia Apache 2.0 del modelo original, lo que facilita su uso tanto en aplicaciones locales como en servicios en producción.

Su relevancia radica en que permite transcripción en tiempo real de baja latencia sin depender de la nube: al caber en un único fichero GGUF de menos de 5 GB, es desplegable en GPUs de consumo y en equipos locales, algo poco habitual en modelos ASR de esta calidad (2,07 % de WER en LibriSpeech test-clean según las mediciones upstream citadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 4.429.707.024 (4,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (orientado a streaming de audio en tiempo real) |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | en, fr, es, de, ru, zh, ja, it, pt, nl, ar, hi, ko (13 codigos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Voxtral-Mini-4B-Realtime-2602-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `mistralai/Voxtral-Mini-4B-Realtime-2602` (tipo de encoder de audio, mecanismo de atencion, ni si emplea atencion causal para streaming). Se trata de un modelo de reconocimiento automático del habla con capacidad de transcripcion incremental ("live transcription"), lo que implica un procesamiento en linea del flujo de audio con salida parcial de texto mientras se habla. El modelo incluye deteccion automatica de idioma.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. La publicacion de Saystroke es una conversion a GGUF Q8_0 realizada por Handy y redistribuida sin cambios; no incluye informacion sobre el proceso de cuantizacion mas alla del formato final. El fichero tiene un SHA-256 verificable (`6fb22249463c1e7a600d920ad732e2dd0a231510e9db59fb8061d3d1d48d0c67`).

## Capacidades

- Transcripcion automatica del habla en tiempo real con salida parcial de texto mientras se habla.
- Reconocimiento en 13 codigos de idioma: ingles, frances, espanol, aleman, ruso, chino, japones, italiano, portugues, neerlandes, arabe, hindi y coreano.
- Deteccion automatica del idioma del audio.
- Inferencia local en el equipo del usuario mediante el runtime transcribe.cpp.
- Integracion en la aplicacion Saystroke (seleccion del modelo, descarga y uso con texto parcial visible).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo; el modelo es exclusivamente de speech-to-text.

## Casos de uso

- Transcripcion de reuniones y videollamadas en directo: el modelo puede emitir texto parcial mientras los participantes hablan, lo que permite subtitulos en vivo y actas casi inmediatas sin enviar audio a la nube.
- Subtitulado en tiempo real para accesibilidad: al soportar deteccion automatica de idioma y 13 lenguas, puede alimentar pipelines de subtitulos para contenidos en directo o eventos presenciales.
- Notas de voz y dictado en aplicaciones de escritorio: con un fichero GGUF de 4,73 GB y runtime local, encaja en apps que transcriben grabaciones o dictado sin conexion a Internet.
- Atencion al cliente con transcripcion de llamadas: puede convertir llamadas telefonicas en texto para analitica, busqueda y supervision de calidad, aprovechando el procesamiento incremental.
- Generacion de subtitulos para archivos de video y podcast: el modelo puede transcribir audio en lote con deteccion de idioma, sirviendo de paso previo a pipelines de traduccion o indexacion.
- Analisis de contenido audiovisual y moderacion: la transcripcion permite indexar y buscar palabras clave en grabaciones largas, facilitando la revision de contenido y la deteccion de terminos sensibles.
- Asistentes de voz para entornos sin conectividad: en escenarios industriales o de campo, la inferencia local con transcribe.cpp evita depender de servicios externos y reduce la latencia de respuesta.

## Benchmarks y rendimiento

La model card cita mediciones upstream para esta cuantizacion (Saystroke no las ha reproducido de forma independiente):

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,07 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (Multilingual LibriSpeech, Common Voice, FLEURS, etc.) ni comparativas con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 4,73 GB en disco; hay que sumar memoria para el motor de inferencia y los buffers de audio, por lo que se recomienda al menos 6-8 GB de VRAM o memoria unificada.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encaja en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) y en GPUs profesionales como A100 o H100 con holgura.
- Cabe en consumer GPU: si, en cualquier GPU con 8 GB de VRAM o mas; tambien es viable en Apple Silicon con memoria unificada de 8 GB o superior.
- Opciones de despliegue: el runtime indicado es `transcribe.cpp` (integrado en Saystroke). No se documentan en la informacion disponible soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo esta disenado para streaming con salida parcial mientras se habla.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos cuantitativos sobre modelos ASR comparables (parametros, contexto, WER, licencia) para construir una comparativa fiable. Como referencia cualitativa, el modelo base es `mistralai/Voxtral-Mini-4B-Realtime-2602` (Apache 2.0, 4,4B) y existe otra conversion GGUF del mismo original en `handy-computer/Voxtral-Mini-4B-Realtime-2602-gguf`. No se han incluido en la busqueda datos de alternativas como Whisper o Parakeet, por lo que la comparativa detallada queda como no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en audio ruidoso o con solapamiento de voces: como todo modelo ASR, puede generar palabras inexistentes en segmentos de baja calidad; no se aportan tasas de error fuera de LibriSpeech.
- Cobertura linguistica limitada a 13 idiomas; no se documenta rendimiento por idioma ni para variantes dialectales del espanol.
- La cuantizacion Q8_0 puede degradar ligeramente la precision frente al modelo original en float; Saystroke no ha reproducido las mediciones de WER citadas.
- No hay informacion en la informacion disponible sobre sesgos, datos de entrenamiento ni comportamiento en dominios especializados (medico, legal, jerga tecnica).
- Licencia Apache 2.0 del modelo, independiente de la licencia MIT de la aplicacion Saystroke; el uso comercial esta permitido, pero se debe conservar el aviso de licencia y atribucion.
- Requiere el runtime `transcribe.cpp` o un runtime compatible con GGUF ASR; no se garantiza compatibilidad con otros motores.
- El repo no tiene descargas ni likes en el momento de la consulta y no cuenta con verificacion independiente de la calidad por parte de Saystroke.
- No se detalla el contexto maximo de audio ni si hay limite de duracion por segmento en streaming.

## Enlaces

- [Hugging Face: Saystroke/voxtral-mini-4b-realtime-2602-gguf](https://huggingface.co/Saystroke/voxtral-mini-4b-realtime-2602-gguf)
- [Modelo base: mistralai/Voxtral-Mini-4B-Realtime-2602](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602)
- [Conversion GGUF de Handy](https://huggingface.co/handy-computer/Voxtral-Mini-4B-Realtime-2602-gguf/blob/b3e1c979e3775cbd0a49a65878a0ec7f06789ed7/README.md)
- [Fichero GGUF Q8_0](https://huggingface.co/Saystroke/voxtral-mini-4b-realtime-2602-gguf/resolve/main/Voxtral-Mini-4B-Realtime-2602-Q8_0.gguf?download=true)
- [Licencia](https://huggingface.co/Saystroke/voxtral-mini-4b-realtime-2602-gguf/blob/main/LICENSE)
- [Credits](https://huggingface.co/Saystroke/voxtral-mini-4b-realtime-2602-gguf/blob/main/NOTICE)
- [Saystroke en Hugging Face](https://huggingface.co/Saystroke)
- [Catalogo de modelos de voz de Saystroke](https://huggingface.co/Saystroke/speech-models)
