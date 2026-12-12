# Trelis/voice-isolator

## Resumen

Trelis Voice Isolator es un modelo de aislamiento de voz y supresion de ruido desarrollado por Trelis, construido como un fine-tune del modelo base weya-ai/hush. Su funcion es eliminar voz de fondo y ruido ambiental de audio mono a 16 kHz, ejecutandose en CPU sin necesidad de una muestra de enrolamiento del hablante ni de un servicio de inferencia en la nube. El modelo se distribuye con una biblioteca compartida nativa (libweya_nc.so) y un paquete de pesos comprimido, junto con un script de inferencia en Python.

La relevancia del modelo radica en su orientacion a produccion en tiempo real: soporta procesamiento por streaming con estado persistente entre fragmentos, lo que permite integrarlo en pipelines de reconocimiento automatico del habla (ASR) o en sistemas de deteccion de interrupciones (barge-in). Segun los benchmarks publicados por el autor, reduce la tasa de error de palabra (WER) de un 23,16 % en audio original a un 8,00 % en su conjunto interno de 265 grabaciones, superando a alternativas como Hush y el Voice Isolator de Inworld en ese conjunto.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para despliegues en x86-64 Linux con glibc y Python 3.11 o superior. Su tamano de repositorio es de 0,0 GB, lo que sugiere un empaquetado compacto de pesos y runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de weya-ai/hush) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa fragmentos de 320 muestras, frames de 160 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | paquete comprimido voice-isolator.tar.gz con biblioteca nativa libweya_nc.so; script Python enhance.py |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se sabe que es un fine-tune de weya-ai/hush, un modelo de aislamiento de voz, y que el autor lo ha ajustado para un equilibrio entre supresion de ruido y preservacion del habla del interlocutor principal. El modelo opera sobre audio mono a 16 kHz y procesa frames de 160 muestras, con un buffer interno que permite devolver fragmentos de distinto tamano al recibido.

El entrenamiento se ha orientado a mejorar el WER tras ASR en escenarios de llamadas y oficina, y el autor indica que los benchmarks publicos utilizados (Dawn Chorus, DNS Challenge 5, VOiCES, LibriSpeech test-clean y AppTek Call-Center Dialogues) no se emplearon en el entrenamiento de esta version. No se especifican el numero de tokens de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye verificacion de hashes del modelo y del runtime en el script de ejemplo, y soporta fijacion de revision mediante hash de commit completo para despliegues reproducibles.

## Capacidades

- Aislamiento de voz: suprime voz de fondo y ruido ambiental en audio mono a 16 kHz.
- Procesamiento en tiempo real: soporta streaming por fragmentos con estado persistente entre llamadas.
- Ejecucion en CPU: no requiere GPU ni servicio en la nube.
- Sin enrolamiento de hablante: no necesita una muestra de referencia del hablante.
- Integracion previa a ASR: pensado para usarse antes de un sistema de reconocimiento del habla.
- Deteccion de interrupciones: existe una variante especifica (voice isolation for barge detection) empaquetada con Trelis Barge-In Detector, aunque el autor advierte que no es adecuada como aislador principal.
- Procesamiento por fragmentos: acepta chunks de microfono float32 mono a 16 kHz y bufferea frames incompletos de 160 muestras.
- Verificacion de integridad: el script de ejemplo comprueba hashes del modelo y del runtime.

## Casos de uso

- Preprocesado para reconocimiento del habla en atencion al cliente: el modelo se coloca antes del ASR para reducir el WER en llamadas con voz de fondo; en el benchmark interno de Call Center baja del 25,10 % al 8,15 %.
- Deteccion de interrupciones (barge-in) en asistentes de voz: usando la variante especifica para barge detection, el sistema puede determinar si el usuario esta hablando mientras el asistente responde, con un WER de 9,07 % en el conjunto interno.
- Transcripcion de reuniones y llamadas VoIP: en Dawn Chorus, con voz de fondo en llamadas telefonicas, reduce el WER del 20,6 % al 16,6 %, lo que mejora la calidad de las transcripciones automaticas.
- Limpieza de audio para notas de voz y grabaciones de movil: el modelo elimina ruido de hogar y oficina en audio de altavoz; en DNS Challenge 5 (ruido domestico y de oficina) obtiene un 24,3 % frente al 22,3 % sin aislamiento, por lo que su uso debe evaluarse por escenario.
- Pipelines de voz en produccion sobre CPU: al ejecutarse en x86-64 Linux sin GPU, permite desplegar aislamiento de voz en servidores de bajo coste o en el borde, con procesamiento por streaming y estado por sesion de microfono.
- Integracion en sistemas de transcripcion medica o legal: para grabaciones con ruido de fondo controlado, el modelo puede mejorar la inteligibilidad antes de un ASR especializado, aunque el autor advierte que en llamadas telefonicas limpias el audio original puede tener menos errores.
- Evaluacion de calidad de audio en tiempo real: el streaming con buffers de frames de 160 muestras permite monitorizar y limpiar audio de microfono en aplicaciones de comunicacion.

## Benchmarks y rendimiento

Benchmark interno (265 grabaciones: 96 Work, 106 Call Center, 63 Phone Calls), transcritas con NVIDIA Parakeet TDT 0.6B v2. Menor WER es mejor.

| Audio | Work | Call center | Phone calls | All recordings |
|---|---:|---:|---:|---:|
| Audio original, sin mejora | 29,15% | 25,10% | 3,95% | 23,16% |
| Hush | 16,17% | 9,26% | 5,93% | 10,91% |
| Inworld Voice Isolator, realtime | 26,06% | 24,76% | 3,90% | 22,00% |
| Voice isolation for barge detection (Trelis) | 9,97% | 8,21% | 10,23% | 9,07% |
| Trelis Voice Isolator (esta version) | 8,39% | 8,15% | 6,66% | 8,00% |

Benchmarks publicos (1.425 clips, 4,2 horas, cinco datasets no usados en entrenamiento). Menor WER es mejor.

| Condicion (dataset) | Clips | Sin aislamiento | Hush | Inworld realtime | Barge detection (Trelis) | Trelis Voice Isolator |
|---|---:|---:|---:|---:|---:|---:|
| Voz de fondo en llamadas telefonicas y VoIP (Dawn Chorus) | 450 | 20,6% | 17,3% | 19,9% | 23,2% | 16,6% |
| Interlocutor vecino en altavoz (DNS Challenge 5, dev) | 115 | 38,8% | 46,3% | 40,0% | 43,7% | 40,8% |
| Ruido de hogar y oficina en altavoz (DNS Challenge 5, dev) | 484 | 22,3% | 26,6% | 22,3% | 24,8% | 24,3% |
| TV, babble o musica en una habitacion (VOiCES) | 216 | 2,9% | 6,7% | 4,6% | 4,5% | 4,5% |
| Interlocutor silencioso a −45 dBFS (LibriSpeech test-clean) | 100 | 2,3% | 6,3% | 2,3% | 6,8% | 2,3% |
| Llamadas limpias de call center (AppTek Call-Center Dialogues) | 60 | 9,7% | 10,7% | 9,5% | 10,9% | 10,3% |

El autor advierte que los resultados no establecen una mejora general: en Phone Calls el audio original tiene menos errores que esta version, y en varios escenarios publicos el audio sin aislamiento obtiene mejor WER. La comparacion con la variante de barge detection mostro 1,07 puntos porcentuales menos de error para esta version (intervalo bootstrap del 95 %: −2,54 a +0,08).

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en CPU sin GPU, sobre x86-64 Linux con glibc.
- VRAM estimada: no aplica (ejecucion en CPU); no disponible para variantes en GPU.
- GPU recomendadas: no disponible; el autor menciona que las comparaciones se ejecutaron en GPU, pero no especifica modelos.
- Cabe en GPU consumer: no disponible.
- Requisitos de software: Python 3.11 o superior, uv, NumPy 2.4.4 y soundfile 0.13.1 en el ejemplo de uso.
- Opciones de despliegue: script enhance.py con entrada WAV mono a 16 kHz; API de streaming mediante runtime.HushModel con libweya_nc.so y voice-isolator.tar.gz.
- Latencia y throughput: no disponible; el procesamiento es por fragmentos con buffering de frames de 160 muestras, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / procesamiento | WER conjunto interno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis Voice Isolator | Aislamiento de voz, fine-tune de Hush | Streaming por fragmentos, CPU | 8,00% | Apache 2.0 | Hugging Face |
| weya-ai/hush | Aislamiento de voz (modelo base) | no disponible | 10,91% | no disponible | Hugging Face |
| Inworld Voice Isolator | Aislamiento de voz | Realtime y offline | 22,00% (realtime) | no disponible | Hugging Face |
| Voice isolation for barge detection (Trelis) | Aislamiento agresivo para barge-in | Streaming | 9,07% | Apache 2.0 (presumible, mismo autor) | Hugging Face (empaquetado con Barge-In Detector) |

## Limitaciones y advertencias

- El modelo no mejora el WER en todos los escenarios: en Phone Calls internas y en varios benchmarks publicos (DNS Challenge 5, VOiCES, LibriSpeech, AppTek) el audio original o Inworld obtienen mejores resultados.
- En llamadas telefonicas limpias, el audio original puede tener menos errores que el audio procesado; conviene evaluar por dominio antes de desplegar.
- La variante de barge detection no es adecuada como aislador principal: elimina demasiado habla del interlocutor (226 de 5.210 palabras perdidas en Phone Calls internas).
- Requiere audio mono a 16 kHz; no realiza resampling ni compensacion del retardo del modelo.
- No se especifican sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- El modelo no debe llamarse concurrentemente desde multiples hilos sobre el mismo stream; se requiere un stream por sesion de microfono.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento.
- El repositorio tiene un tamano de 0,0 GB, lo que puede indicar que los pesos no estan incluidos directamente en el repo o que el empaquetado es externo; verificar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/voice-isolator
- Modelo base weya-ai/hush: https://huggingface.co/weya-ai/hush
- Inworld Voice Isolator: https://huggingface.co/inworld/voice-isolator
- Trelis Barge-In Detector (incluye voice isolation for barge detection): https://huggingface.co/Trelis/barge-in-detector#packaged-ft8-voice-isolation
- Dataset Dawn Chorus: https://huggingface.co/datasets/ai-coustics/dawn_chorus_en
- DNS Challenge 5: https://github.com/microsoft/DNS-Challenge
- Dataset VOiCES: https://iqtlabs.github.io/voices/
- LibriSpeech: https://www.openslr.org/12
- Dataset AppTek Call-Center Dialogues: https://huggingface.co/datasets/apptek-com/apptek_callcenter_dialogues
