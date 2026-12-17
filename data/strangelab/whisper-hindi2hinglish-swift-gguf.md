# strangelab/Whisper-Hindi2Hinglish-Swift-GGUF

## Resumen

Whisper-Hindi2Hinglish-Swift-GGUF es una conversion a formato GGUF del modelo Oriserve/Whisper-Hindi2Hinglish-Swift, un sistema de reconocimiento automatico del habla (ASR) basado en la arquitectura Whisper de OpenAI, especializado en transcribir audio mixto hindi-ingles a texto en alfabeto latino (hinglish romanizado). Lo publica el usuario strangelab y esta pensado para dictado offline en la aplicacion Hex (version 3.8.1) y en el motor transcribe.cpp (version 0.6.0).

El modelo resuelve un problema concreto: cuando se habla hindi mezclado con ingles, los Whisper estandar tienden a producir texto en escritura devanagari, lo que rompe flujos de dictado que esperan caracteres latinos. Esta variante fuerza la salida romanizada (por ejemplo, "kal meeting hai" en lugar de "कल meeting है") sin necesidad de un segundo modelo de transliteracion.

Con 72.610.400 parametros y un archivo Q8_0 de aproximadamente 85 MB, es un modelo muy ligero que cabe en cualquier equipo, incluidos portatiles con Apple Silicon. Su relevancia radica en que ofrece una alternativa pequena y sin dependencias para dictado hinglish en local, con una evaluacion publicada sobre 123 clips mixtos de 21 hablantes adultos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), cuantizado a GGUF |
| Parametros totales | 72.610.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado, ~85 MB) |
| Idiomas soportados | hi, en (salida en alfabeto latino, estilo hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Oriserve/Whisper-Hindi2Hinglish-Swift, que a su vez se basa en la familia Whisper de OpenAI: un transformer encoder-decoder con atencion completa, disenado para transcripcion de audio de hasta 30 segundos por ventana. La variante "Swift" de Oriserve esta ajustada para emitir texto hinglish en caracteres latinos en lugar de devanagari cuando el habla mezcla hindi e ingles.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La unica transformacion documentada en esta ficha es la conversion del checkpoint original a GGUF en cuantizacion Q8_0 para su uso con Hex y transcribe.cpp. El autor indica que el archivo no requiere un segundo modelo y que, si se desea salida en devanagari, debe usarse otro reconocedor.

## Capacidades

- Reconocimiento automatico del habla para audio mixto hindi-ingles con salida en alfabeto latino (hinglish romanizado).
- Transcripcion offline sin dependencias de red ni modelos auxiliares de transliteracion.
- Soporte de marcas de tiempo opcionales en transcribe.cpp (flag `--timestamps none` para desactivarlas).
- Entrada de audio mono a 16 kHz en formato WAV para transcribe.cpp.
- Integracion directa en Hex 3.8.1 mediante la opcion "Add model file" y seleccion de idioma "English".
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado offline en escritorio: en Hex 3.8.1, el usuario importa el GGUF y dicta en hindi-ingles obteniendo texto latino directamente, sin conexion y sin pasar por un servicio en la nube.
- Notas de reunion bilingues: transcripcion de conversaciones donde se alterna hindi e ingles, manteniendo los terminos tecnicos en ingles en alfabeto latino y el hindi romanizado, lo que facilita la busqueda posterior.
- Subtitulado de contenido informal: generacion de subtitulos para videos o podcasts en hinglish con marcas de tiempo mediante transcribe.cpp, utiles para plataformas que no manejan bien devanagari.
- Entrada de voz en aplicaciones locales: integracion en herramientas de productividad o editores que necesitan capturar dictado hinglish sin depender de APIs externas, gracias a los 85 MB del archivo Q8_0.
- Procesado por lotes en equipos modestos: al ser un modelo de 72,6 M de parametros, puede ejecutarse en CPU o en GPU integrada para transcribir grandes volumenes de clips cortos en pipelines automatizados.
- Evaluacion comparativa de ASR romanizado: el modelo sirve como referencia ligera frente a Whisper large-v3-turbo o variantes mayores cuando el requisito es evitar caracteres no latinos en la salida.

## Benchmarks y rendimiento

Los datos proceden del model-index declarado por el autor sobre el conjunto HiACC adult test (123 clips mixtos de 21 hablantes, motor Hex 3.8.1). La metrica cuenta palabras de referencia en alfabeto latino (693 en total) que aparecen escritas igual en la salida, ignorando mayusculas, puntuacion y orden. No se evalua la precision del hindi ni la calidad de traduccion.

| Modelo y ajuste | Descarga | Palabras conservadas / 693 | Clips con todas las palabras / 123 | Clips con otros alfabetos / 123 |
|---|---:|---:|---:|---:|
| Swift Q8_0 · English | 85 MB | 557 | 50 | 0 |
| Apex Q8_0 · English | 886 MB | 591 | 66 | 15 |
| Hinglish Nano Q8_0 · English | 528 MB | 183 | 5 | 0 |
| Whisper large-v3-turbo Q8_0 · Auto | 886 MB | 410 | 29 | 60 |

El autor senala ademas que, en 61 grabaciones de tres guiones cortos con 450 palabras inglesas listadas, tanto este GGUF como el archivo Swift Q5_1 .bin de 60 MB conservaron 419 palabras. Hex 3.8.1 rechazo el .bin durante la importacion y acepto el GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (archivo de ~85 MB mas buffers de atencion y audio); en la practica cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en Apple M4 con Metal (configuracion usada por el autor), en GPUs integradas y en cualquier RTX o A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente todas, incluidas las de gama baja y portatiles.
- Opciones de despliegue: Hex 3.8.1 (importacion de modelo y CLI `hex transcribe`) y transcribe.cpp 0.6.0 (`transcribe-cli -m ... -l en`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (palabras latinas / 693) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Hindi2Hinglish-Swift-GGUF (este) | 72,6 M | no disponible | 557 | apache-2.0 | GGUF, 85 MB |
| Apex Q8_0 (variante mayor citada) | no disponible | no disponible | 591 | no disponible | GGUF, 886 MB |
| Hinglish Nano Q8_0 | no disponible | no disponible | 183 | no disponible | GGUF, 528 MB |
| Whisper large-v3-turbo Q8_0 | no disponible | no disponible | 410 | no disponible | GGUF, 886 MB |

La comparativa se limita a los datos del propio autor. Frente a Apex, este modelo pierde 34 palabras latinas pero no produce ningun clip con caracteres no latinos (0 frente a 15). Frente a Whisper large-v3-turbo, conserva mas palabras latinas (557 frente a 410) y evita los 60 clips con otros alfabetos, con un archivo diez veces menor.

## Limitaciones y advertencias

- La evaluacion solo mide palabras latinas conservadas; no puntua la precision del hindi, las palabras extra ni la calidad de traduccion.
- El modelo no genera devanagari: si se necesita escritura hindi nativa hay que usar otro reconocedor.
- Riesgo de errores en nombres propios, cifras y horas; el autor recomienda revisar esos campos antes de enviar una transcripcion.
- Alucinacion posible en audio ruidoso o silencioso, comun en modelos Whisper pequenos.
- Sesgos derivados de los datos de entrenamiento originales de Oriserve, no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y sus datos de origen deben verificarse por separado.
- La salida depende de seleccionar el idioma "English" en Hex aunque la mayor parte del habla sea hindi; otra configuracion puede degradar el resultado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Whisper-Hindi2Hinglish-Swift-GGUF
- Modelo base: https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Swift
- Hex 3.8.1: https://github.com/anomalyco/hex/releases/tag/v3.8.1
- Motor transcribe.cpp usado en la evaluacion: https://github.com/anomalyco/transcribe.cpp/tree/48a100638f108a5c65ebce08658fb05a08cdf000
- transcribe.cpp 0.6.0: https://github.com/handy-computer/transcribe.cpp/releases/tag/v0.6.0
- Dataset de evaluacion HiACC adult test: https://huggingface.co/datasets/Trelis/hiacc-adult-test-eval
- Corpus HiACC de Shruti Singh: https://zenodo.org/re (enlace truncado en la informacion disponible)
- Archivo alternativo Swift Q5_1 .bin: https://huggingface.co/rohitag13/whisper-hindi2hinglish-swift-GGUF
