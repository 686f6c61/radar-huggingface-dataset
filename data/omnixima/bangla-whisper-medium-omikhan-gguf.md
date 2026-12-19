# omnixima/bangla-whisper-medium-omikhan-gguf

## Resumen
`omnixima/bangla-whisper-medium-omikhan-gguf` es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) `OmiKhan/bangla-asr-whisper-medium`, un fine-tune de Whisper Medium especializado en bengali. Lo publica el usuario omnixima dentro del ecosistema de herramientas `transcribe.cpp` y de la aplicacion de dictado offline Kothon, y se distribuye como un unico fichero cuantizado en Q8_0 de aproximadamente 0,8 GB.

El modelo resuelve la transcripcion de voz en bengali en entornos locales y sin conexion, un caso de uso poco cubierto por los Whisper genericos, cuyo rendimiento en bengali es limitado. Su relevancia practica radica en que permite ejecutar un Whisper Medium (763,9 millones de parametros) en CPU o GPU de gama media mediante `transcribe.cpp`, sin depender de servicios en la nube.

Se trata de una conversion de pesos, no de un entrenamiento nuevo: la arquitectura, el dataset y el proceso de ajuste corresponden al modelo base de OmiKhan, que a su vez parte de `bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium`. El autor advierte de que funciona mejor con audio muy limpio y que el modelo recomendado para maxima precision en Kothon es `omnixima/bengaliai-whisper-medium-gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Medium (transformer encoder-decoder para ASR) |
| Parametros totales | 763.874.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | bengali (bn); el vocabulario conserva todos los idiomas de Whisper, pero debe ejecutarse con el idioma fijado a bengali |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento
La arquitectura es la de Whisper Medium: un transformer encoder-decoder con 24 capas de encoder y 24 de decoder, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue sobre audio de 30 segundos. El modelo base `OmiKhan/bangla-asr-whisper-medium` es un fine-tune de `bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium`, orientado al bengali y a sus variantes regionales.

Esta version concreta se genero con el conversor de Whisper de `transcribe.cpp` (rama `kothon-striding`), manteniendo todos los idiomas en el vocabulario, y despues se cuantizo a Q8_0. No se dispone de informacion sobre el numero de tokens de audio utilizados en el fine-tune, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica relevante no esta en el modelo sino en el runtime: `transcribe.cpp` implementa decodificacion con *striding* para transcripciones de audio largo, y Kothon lo integra como motor de dictado offline.

## Capacidades
- Transcripcion de voz a texto en bengali (pipeline `automatic-speech-recognition`).
- Procesamiento de audio en ventanas de 30 segundos, con soporte de audio largo mediante la estrategia de decodificacion con striding de `transcribe.cpp`.
- Ejecucion totalmente offline en local, sin llamadas a API.
- Vocabulario multilingue heredado de Whisper, aunque el uso previsto es exclusivamente bengali.
- No soporta tool calling, function calling ni comportamiento de agente: es un modelo ASR puro.
- No dispone de modo de razonamiento ni de capacidades de vision o audio generativo.

## Casos de uso
- Dictado offline en escritorio: Kothon lo ofrece como modelo experimental para transcribir voz a texto en bengali sin conexion, usando el fichero Q8_0 en CPU o GPU de gama media.
- Transcripcion de reuniones y notas de voz en bengali: con audio limpio y un solo hablante, el modelo convierte grabaciones de 30 segundos o fragmentos concatenados mediante striding en texto util para actas.
- Subtitulado de contenido en bengali: integrado en un pipeline que segmenta el audio en ventanas y genera subtitulos SRT, aprovechando que el runtime gestiona audios largos.
- Archivado y busqueda de audio historico: transcripcion por lotes de grabaciones en bengali para indexarlas y hacerlas consultables por texto.
- Prototipado de asistentes de voz locales: como componente ASR en aplicaciones de voz en bengali que no pueden enviar audio a la nube por privacidad.
- Evaluacion comparativa de fine-tunes de Whisper: sirve como referencia Q8_0 para medir el impacto de la cuantizacion frente al modelo original en tareas de ASR en bengali.
- Investigacion en ASR de bajos recursos: base para experimentos de adaptacion de dominio en bengali con un modelo ya ajustado y con licencia permisiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,8-1 GB para el fichero Q8_0; con overhead de runtime, alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, y en CPU moderna con AVX2.
- Opciones de despliegue: `transcribe.cpp` (runtime previsto, rama `kothon-striding`), Kothon (aplicacion de dictado offline). No se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omnixima/bangla-whisper-medium-omikhan-gguf | 763,9 M | no disponible (30 s de audio por ventana) | sin benchmarks publicados | Apache-2.0 | GGUF en Hugging Face |
| OmiKhan/bangla-asr-whisper-medium | 763,9 M | no disponible (30 s de audio por ventana) | sin benchmarks publicados | Apache-2.0 | pesos originales en Hugging Face |
| omnixima/bengaliai-whisper-medium-gguf | no disponible | no disponible | recomendado por el autor como mas preciso | no disponible | GGUF en Hugging Face |
| bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium | no disponible | no disponible (30 s de audio por ventana) | sin benchmarks publicados | no disponible | pesos originales en Hugging Face |

## Limitaciones y advertencias
- El autor indica explicitamente que el modelo funciona mejor con audio muy claro; el ruido de fondo o los acentos marcados degradan la transcripcion.
- Es un modelo experimental dentro de Kothon; para maxima precision el autor recomienda `omnixima/bengaliai-whisper-medium-gguf`.
- Solo cubre bengali: aunque el vocabulario conserva todos los idiomas de Whisper, debe ejecutarse con el idioma fijado a bengali y no se garantiza un buen rendimiento en otros idiomas.
- Riesgo de alucinacion tipico de Whisper en segmentos de silencio o audio de baja calidad: puede generar texto inventado en pasajes sin voz.
- La cuantizacion Q8_0 puede introducir una perdida menor de precision frente a los pesos originales; no se han publicado mediciones al respecto.
- Licencia Apache-2.0, permisiva para uso comercial, pero el credito de entrenamiento corresponde a OmiKhan y BengaliAI.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de robustez en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/omnixima/bangla-whisper-medium-omikhan-gguf
- Modelo base: https://huggingface.co/OmiKhan/bangla-asr-whisper-medium
- Modelo original de BengaliAI: https://huggingface.co/bengaliAI/tugstugi_bengaliai-regional-asr_whisper-medium
- Modelo recomendado por el autor: https://huggingface.co/omnixima/bengaliai-whisper-medium-gguf
- Runtime transcribe.cpp: https://github.com/Omnixima/transcribe.cpp/tree/kothon-striding
- Aplicacion Kothon: https://github.com/Omnixima/kothon
