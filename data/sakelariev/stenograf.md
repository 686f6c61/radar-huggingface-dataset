# sakelariev/stenograf

## Resumen

Stenograf (Стенограф, "estenógrafo" en búlgaro) es un modelo de reconocimiento automático del habla (ASR) en búlgaro desarrollado por el usuario de Hugging Face `sakelariev`. Está diseñado específicamente para habla espontánea —debates parlamentarios, entrevistas, podcasts y programas de radio y televisión— y no solo para frases leídas. El modelo se presenta como la mejor alternativa abierta para búlgaro espontáneo, con un 7,38 % de WER en su benchmark parlamentario, frente al 10,08 % de ElevenLabs Scribe v3 (API de pago) y al 14–19 % de los modelos basados en Whisper.

Técnicamente es un modelo CTC de 386 millones de parámetros construido sobre `google/embeddinggemma-2`, con decodificación por búsqueda en haz y un modelo de lenguaje de 4-gramas de 256 MB. Incluye dos modos de decodificación (rápido y con rescorer de 33M parámetros) y un modelo opcional de puntuación y mayúsculas basado en XLM-R (555 MB). Su principal atractivo es la eficiencia: funciona a unas 40× tiempo real en la CPU de un Apple M4 Pro y a 126× en GPU, sin necesidad de conexión a internet ni de API externa. La licencia es Apache 2.0 y el repositorio ocupa 2,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo CTC (reconocimiento del habla sin decodificación autorregresiva) sobre `google/embeddinggemma-2` |
| Parámetros totales | 386 M (modelo ASR); 33 M (rescorer de texto); 555 M (modelo de puntuación XLM-R); LM de 4-gramas de 256 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo incluye safetensors y pesos PyTorch; no se detallan cuantizaciones) |
| Idiomas soportados | Búlgaro (bg) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

Stenograf es un modelo CTC (Connectionist Temporal Classification) de 386 millones de parámetros afinado a partir de `google/embeddinggemma-2`. Al ser CTC, realiza una única pasada hacia delante seguida de una búsqueda en haz, sin decodificación autorregresiva, lo que explica su velocidad (unas 40× tiempo real en CPU y 126× en GPU). La decodificación se apoya en un modelo de lenguaje de 4-gramas de 256 MB y, de forma opcional, en un rescorer de texto de 33 millones de parámetros que reevalúa hasta 16 candidatos propuestos por la búsqueda en haz. Este rescorer reduce el WER entre 1 y 1,4 puntos en habla leída a cambio de un 10–20 % más de tiempo de cómputo.

El entrenamiento combina datos de Common Voice y transcripciones (estenogramas) del Parlamento Nacional de Bulgaria, con identificadores personales eliminados. El modelo de lenguaje se construyó únicamente con datos abiertos: Wikipedia, frases de Common Voice y estenogramas parlamentarios. No se entrenó con FLEURS. Un detalle distintivo es que el modelo aprende a producir texto limpio y editado, sin muletillas, tartamudeos ni falsos arranques, imitando el estilo de los estenógrafos parlamentarios. Como complemento opcional existe un modelo XLM-R separado (555 MB) que añade comas, puntos, signos de interrogación y mayúsculas sin modificar ninguna palabra.

## Capacidades

- Reconocimiento automático del habla en búlgaro para habla espontánea (debates, entrevistas, podcasts, radio y televisión).
- Decodificación CTC rápida con búsqueda en haz y modelo de lenguaje de 4-gramas.
- Modo con rescorer (`--tlm`) que mejora el WER en habla leída mediante un modelo de texto de 33M parámetros.
- Puntuación y mayúsculas opcionales mediante un modelo XLM-R independiente (`--punct`), sin alterar las palabras transcritas.
- Eliminación de muletillas y repeticiones, produciendo transcripciones limpias y editadas.
- Ejecución local sin API ni conexión a internet.
- No soporta tool calling, agentes, visión, audio de entrada más allá del ASR ni razonamiento multi-paso.

## Casos de uso

- Transcripción de sesiones parlamentarias y debates políticos: el modelo está entrenado con estenogramas del Parlamento Nacional de Bulgaria y obtiene un 7,38 % de WER en ese dominio, por lo que es adecuado para generar actas y transcripciones oficiales de forma local.
- Subtitulado y transcripción de podcasts y programas de radio o televisión: con un 6,00 % de WER en su conjunto interno de difusión, permite transcribir contenido de audio largo a unas 40× tiempo real en CPU.
- Periodismo y entrevistas: la capacidad de eliminar muletillas y falsos arranques reduce el trabajo de edición posterior en transcripciones de entrevistas.
- Dictado y habla leída: el modo con rescorer (`--tlm`) reduce el WER entre 1 y 1,4 puntos en habla leída, lo que lo hace útil para dictado y transcripción de textos leídos.
- Procesamiento por lotes en servidores sin GPU: al funcionar a 40× tiempo real en CPU, es viable para transcribir archivos de audio en equipos modestos sin depender de servicios en la nube.
- Aplicaciones con requisitos de privacidad o sin conectividad: al ejecutarse completamente en local, es apto para entornos con datos sensibles o sin acceso a internet.
- Generación de transcripciones con puntuación y mayúsculas: el modelo XLM-R opcional (`--punct`) añade puntuación y capitalización sin cambiar las palabras, útil para publicar transcripciones legibles.

## Benchmarks y rendimiento

WER en %, menor es mejor. Hipótesis y referencias pasan por el mismo normalizador: minúsculas, sin puntuación y dígitos escritos como palabras.

| Sistema | Abierto | Parliament benchmark | Broadcast† | FLEURS | Common Voice | Velocidad§ |
|---|---|---|---|---|---|---|
| Stenograf + rescorer | sí | **7,18** | 6,22 | 8,69 | 10,45 | ≈110 |
| **Stenograf, rápido (por defecto)** | sí | 7,38 | **6,00** | 9,63 | 11,84 | 126 |
| Stenograf, sin LM | sí | 10,16 | 9,96 | 15,57 | 17,38 | 135 |
| ElevenLabs Scribe v3 | no (API) | 10,08 | 11,20 | **3,77** | **5,82** | ≈20 (nube) |
| Zipformer transducer, offline (65M) | sí | 11,50 | 11,52 | 10,02* | 9,13* | 87 (CPU) |
| Zipformer transducer, streaming 640 ms (65M) | sí | 12,61 | 12,71 | 12,13* | 13,01* | 40 (CPU) |
| NVIDIA Canary-1b-v2 | sí | 13,99 | 14,11 | 9,17 | 18,31 | 6 (CPU) |
| whisper-bg (fine-tune de Whisper-large-v3-turbo) | sí | 14,26 | 21,01 | 10,33 | 15,80 | 14 |
| Parakeet-TDT 0.6B v3 (int6, Phonon) | sí | 15,24 | 14,63 | 12,75 | 16,38 | 114 |
| OpenAI whisper-large-v3-turbo | sí | 17,22 | 17,43 | 13,66 | 20,15 | 14 |
| BuzzASR bulgarian (fine-tune de Whisper-large-v3) | sí | 18,86 | 19,99 | 12,26* | 1,38‡ | 11 |

§ Velocidad en × tiempo real (mayor es más rápido) en un Apple M4 Pro, medida ejecutando los clips del benchmark: en GPU, salvo donde se indica CPU. Stenograf + rescorer se estima a partir del modo rápido (el rescorer añade un 10–20 %). Scribe se ejecuta en la nube de ElevenLabs, por lo que su velocidad depende de la red. Solo en CPU, Stenograf funciona a unas 40× (35× con el rescorer).

† Broadcast: conjunto de prueba interno del autor con podcasts, TV y radio (unos 50 minutos de noviembre de 2026), con referencias revisadas y corregidas a mano. No está publicado.

‡ BuzzASR se entrenó con datos de Common Voice 25 y FLEURS. Su model card no indica si los clips de test de Common Voice se reservaron, y un 1,4 % de WER en Common Voice frente a un 18,9 % en habla parlamentaria sugiere que no.

* Los modelos Zipformer y BuzzASR se entrenaron con datos de FLEURS y Common Voice, por lo que esas dos columnas son in-domain para ellos (este modelo también se entrenó con Common Voice, pero no con FLEURS). Los números de Zipformer corresponden a archivos ONNX int8 con sherpa-onnx, con los ajustes de decodificación de sus model cards, medidos el 23-11-2026.

Notas de lectura de la tabla: en habla leída (FLEURS, Common Voice), Scribe v3 es muy superior (aproximadamente la mitad de WER), ya que los datos de entrenamiento de Stenograf contienen poco habla leída. Entre los modelos abiertos, Stenograf + rescorer es el mejor en FLEURS (8,69, frente a 9,17 de Canary y 10,02 de Zipformer); en Common Voice, Zipformer y BuzzASR, ambos entrenados con datos de Common Voice, van por delante. Los pesos del rescorer se ajustaron en los conjuntos de desarrollo (Common Voice dev y un conjunto dev de habla espontánea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo ASR tiene 386 M de parámetros, el rescorer 33 M, el modelo de puntuación 555 M y el repo completo ocupa 2,4 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta 126× tiempo real en la GPU de un Apple M4 Pro.
- CPU: unas 40× tiempo real en CPU (35× con el rescorer), medido en un Apple M4 Pro; la puntuación añade unos 0,3 s por cada 6 minutos de audio en CPU.
- Cabe en GPU de consumo: no hay datos específicos sobre RTX 4090 u otras GPU de consumo; el tamaño de 386 M de parámetros sugiere que sí, pero no está confirmado en la información disponible.
- Opciones de despliegue: ejecución local con PyTorch (librería `pytorch`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 126× tiempo real en GPU (modo rápido), ≈110× con rescorer, 135× sin LM; 40× en CPU (35× con rescorer).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER Parliament | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Stenograf (rápido) | 386 M (+ LM 256 MB) | No disponible | 7,38 | 9,63 | Apache 2.0 | Abierto (HF) |
| Zipformer transducer offline | 65 M | No disponible | 11,50 | 10,02* | No disponible | Abierto (HF) |
| NVIDIA Canary-1b-v2 | No disponible | No disponible | 13,99 | 9,17 | No disponible | Abierto |
| whisper-bg (fine-tune) | No disponible | No disponible | 14,26 | 10,33 | No disponible | Abierto (HF) |
| OpenAI whisper-large-v3-turbo | No disponible | No disponible | 17,22 | 13,66 | No disponible | Abierto |
| ElevenLabs Scribe v3 | No disponible | No disponible | 10,08 | 3,77 | Propietaria (API) | Solo API de pago |

* Los modelos Zipformer se entrenaron con datos de FLEURS, por lo que esa métrica es in-domain para ellos. Stenograf destaca en habla espontánea (parlamento y difusión) y en velocidad; Scribe v3 es superior en habla leída (FLEURS y Common Voice).

## Limitaciones y advertencias

- Solo soporta búlgaro; no hay capacidades multilingües.
- En habla leída (FLEURS, Common Voice) es claramente inferior a ElevenLabs Scribe v3 (aproximadamente el doble de WER), porque sus datos de entrenamiento contienen poco habla leída.
- En Common Voice, los modelos Zipformer y BuzzASR, entrenados con esos datos, obtienen mejores resultados.
- El conjunto de prueba "Broadcast" es interno del autor, no está publicado y sus referencias se corrigieron a mano, por lo que no es reproducible de forma independiente.
- Los resultados de benchmarks declarados en el model-index no están verificados (`verified: false`).
- El rescorer mejora el WER en habla leída pero no aporta ventaja en conversaciones, entrevistas y difusión (±0,2).
- Los pesos del rescorer se ajustaron en los conjuntos de desarrollo, lo que puede introducir un sesgo de optimización sobre esos datos.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al ser un modelo CTC con LM de 4-gramas, la calidad depende del dominio de entrenamiento (parlamento y datos abiertos).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Common Voice, estenogramas parlamentarios) si se redistribuye el modelo.
- No se documentan requisitos de cuantización ni compatibilidad con frameworks de despliegue estándar (vLLM, llama.cpp, Ollama), lo que puede complicar la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakelariev/stenograf
- Dataset del benchmark parlamentario: https://huggingface.co/datasets/sakelariev/bg-parliament-asr-bench
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Zipformer transducer offline (comparativa): https://huggingface.co/preslaff/bulgarian-asr-zipformer
- Zipformer transducer streaming (comparativa): https://huggingface.co/preslaff/bulgarian-asr-zipformer-streaming
- BuzzASR bulgarian (comparativa): https://huggingface.co/BuzzASR/bulgarian
