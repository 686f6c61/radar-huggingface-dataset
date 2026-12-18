# yeshh008/yulabs-telugu-tts

## Resumen

YuLabs Telugu TTS es un pipeline de inferencia para síntesis de voz en telugu construido sobre ai4bharat/IndicF5, un modelo flow-matching DiT de aproximadamente 336 millones de parámetros con vocoder Vocos. Lo desarrolla el usuario yeshh008 dentro del proyecto YuLabs, orientado a un agente de voz en telugu, y añade sobre el modelo base una selección de voces de estudio (16 clips SYSPIN de los que se eligen una voz femenina y una masculina), unos ajustes de generación optimizados (speed 0.9, 32 pasos de muestreo, CFG 2.0) y una estrategia de best-of-N que genera varias tomas por frase y conserva la mejor según UTMOS y la tasa de error de caracteres medida con su propio modelo STT.

El modelo resuelve el problema de obtener voz sintética en telugu con naturalidad y claridad competitivas frente a APIs comerciales como Sarvam Bulbul, manteniendo los pesos de IndicF5 sin modificar. Es relevante porque el telugu es un idioma con pocos recursos abiertos de TTS de calidad y porque el pipeline demuestra que el ajuste de inferencia y la selección de referencias pueden superar a un modelo base sin reentrenar. El contexto de uso es el de un agente de voz: conversión de texto a voz con clonación de tono emocional mediante clips de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT con vocoder Vocos (heredada de IndicF5) |
| Parametros totales | ~336 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | no disponible (se distribuye código Python y se apoya en los pesos de IndicF5) |

## Arquitectura y entrenamiento

El modelo base IndicF5 es un transformer de tipo Diffusion Transformer (DiT) con formulación de flow matching, acoplado a un vocoder Vocos para convertir las representaciones latentes en audio. YuLabs Telugu TTS no modifica los pesos de IndicF5: el autor indica explícitamente que el fine-tuning sobre el corpus Rasa empeoró la calidad de la voz en sus pruebas (variantes `yulabs-telugu-tts-parler-v1/v3`), por lo que el valor añadido está en la capa de inferencia.

Esa capa incluye: selección de voces de referencia a partir de 16 clips de estudio SYSPIN en telugu; ajustes de generación elegidos entre cinco configuraciones probadas (speed 0.9, 32 pasos, CFG 2.0); generación best-of-N con reordenación por UTMOS22 y por CER calculada con el STT YuLabs Telugu; y clonación de tonos mediante `add_voice()` a partir de clips de 4 a 10 segundos con su transcripción. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Síntesis de voz en telugu a partir de texto, con voces de referencia femenina y masculina seleccionadas.
- Clonación de voz y de tono emocional a partir de un clip limpio de 4 a 10 segundos y su transcripción.
- Tonos predefinidos derivados de clips de emoción de Rasa: storytelling, assistant, sad, disgust, fear, surprise, conversational, happy y angry.
- Generación best-of-N con reordenación automática por naturalidad (UTMOS22) y claridad (CER con STT propio).
- Modo rápido de una sola toma (`takes=1`, `rerank=False`) para agentes en tiempo real.
- Integración con el agente de voz YuLabs junto al modelo STT `yeshh008/yulabs-telugu-stt`.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni otros idiomas distintos del telugu.

## Casos de uso

- Agentes de voz en telugu en tiempo real: con `takes=1` el RTF es de 0.27, lo que permite responder en menos tiempo que la duración del audio generado y encajar en un bucle conversacional de baja latencia.
- Atención al cliente automatizada en telugu: el pipeline ofrece una voz de asistente con tono específico ("assistant", MOS 3.36, CER 0.33 %) y claridad medida, adecuada para mensajes informativos repetitivos.
- Audiolibros y narración: el tono "storytelling" obtiene el mejor MOS del conjunto (3.66) con CER de 0.33 %, lo que lo hace apto para lectura de textos largos en telugu.
- Locución con carga emocional: clonando clips de tristeza, miedo o sorpresa mediante `add_voice()` se pueden generar locuciones con matiz emocional para publicidad, dramatizaciones o contenidos educativos.
- Accesibilidad y lectura de contenidos: convertir artículos, noticias o documentación en telugu a audio para usuarios con discapacidad visual o para consumo en movilidad.
- Evaluación y benchmarking de TTS en telugu: el pipeline incorpora métricas reproducibles (UTMOS22 y CER con STT) que permiten comparar voces y configuraciones sobre un conjunto fijo de 30 frases de Rasa.
- Integración en pipelines de datos: generar corpus de audio en telugu para entrenar o evaluar modelos de reconocimiento de voz, aprovechando la clonación de voces para aumentar la diversidad de hablantes.

## Benchmarks y rendimiento

Evaluación sobre 30 frases de Rasa en telugu no vistas durante el desarrollo. Naturalidad medida con UTMOS22 (MOS predicho, 1 a 5), claridad como tasa de error de caracteres (CER) al transcribir con YuLabs STT, y RTF como tiempo de generación dividido por la duración del audio, medido en una H200.

| Voz | Naturalidad (MOS) ↑ | Claridad (CER %) ↓ | RTF ↓ |
|---|---|---|---|
| YuLabs Telugu TTS, best of 4 | 3.66 | 1.50 | 1.10 |
| Sarvam Bulbul v3 (API de pago) | 3.58 | 1.92 | 0.60 |
| Sarvam Bulbul v4-flash (API de pago) | 3.58 | 2.05 | 0.47 |
| YuLabs Telugu TTS, 1 toma (rápido) | 3.49 | 1.29 | 0.27 |
| Grabaciones humanas de estudio (Rasa) | 2.91 | 2.17 | n/a |
| ai4bharat Indic Parler-TTS | 3.14 | 2.3 | 1.25 |
| IndicF5 con voz Rasa por defecto (antes) | 2.30 | 1.75 | 0.29 |

Ajustes de generación probados (MOS): base 3.43, 64 pasos de muestreo 3.45, CFG 2.5 3.43, CFG 1.5 3.42, speed 0.9 3.49, best-of-4 con speed 0.9 3.66.

Rendimiento por tono (voz femenina, clonada de clips de emoción de Rasa, 5 frases por tono):

| Tono | MOS | CER % |
|---|---|---|
| storytelling (wiki) | 3.66 | 0.33 |
| assistant | 3.36 | 0.33 |
| sad | 3.36 | 1.34 |
| disgust | 3.24 | 1.34 |
| fear | 3.12 | 2.01 |
| surprise | 2.57 | 1.34 |
| conversational | 2.55 | 1.34 |
| happy | 2.17 | 1.34 |
| angry | 1.70 | 1.34 |

## Requisitos de hardware

- El modelo base tiene unos 336 M de parámetros, por lo que la inferencia cabe con holgura en GPU de consumo; no se publican cifras de VRAM en la información disponible.
- El benchmark se ejecutó en una NVIDIA H200; no se indican requisitos mínimos ni GPU alternativas.
- Con RTF de 0.27 en modo de una toma y 1.10 en best-of-4 sobre H200, el modo rápido es el adecuado para despliegue en tiempo real.
- Opciones de despliegue: el código se carga desde el repositorio de Hugging Face mediante `hf_hub_download` y requiere `git+https://github.com/ai4bharat/IndicF5.git`, `torch==2.5.1`, `torchaudio==2.5.1`, `transformers==4.49.0`, `pyarrow==17.0.0`, `soundfile`, `librosa`, `jiwer`, `pydub` y `huggingface_hub`.
- Es imprescindible fijar `transformers==4.49.0`: con versiones anteriores a 4.46, IndicF5 acelera el habla y omite palabras.
- No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de texto a voz.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Naturalidad (MOS) | Claridad (CER %) | RTF | Licencia |
|---|---|---|---|---|---|---|
| YuLabs Telugu TTS (best of 4) | ~336 M | telugu | 3.66 | 1.50 | 1.10 | MIT |
| YuLabs Telugu TTS (1 toma) | ~336 M | telugu | 3.49 | 1.29 | 0.27 | MIT |
| Sarvam Bulbul v3 | no disponible | telugu | 3.58 | 1.92 | 0.60 | API de pago |
| Sarvam Bulbul v4-flash | no disponible | telugu | 3.58 | 2.05 | 0.47 | API de pago |
| ai4bharat Indic Parler-TTS | no disponible | telugu | 3.14 | 2.3 | 1.25 | no disponible |
| IndicF5 (voz Rasa por defecto) | ~336 M | telugu | 2.30 | 1.75 | 0.29 | no disponible |

## Limitaciones y advertencias

- Los tonos emocionales son solo femeninos, porque los clips de emoción en telugu de Rasa tienen una única hablante.
- No hay risas, respiraciones ni muletillas: no existe datos abiertos en telugu que las etiqueten.
- El modo best-of-4 es aproximadamente el doble de lento que Sarvam; para agentes en tiempo real debe usarse `takes=1`.
- El best-of-N selecciona tomas con el mismo scorer UTMOS que se emplea en el benchmark, lo que puede introducir sesgo de selección; el autor recomienda una prueba de escucha humana como validación final.
- UTMOS penaliza las emociones fuertes, por lo que las puntuaciones de happy y angry subestiman cómo suenan realmente.
- Los clips de Rasa están restringidos (ai4bharat/Rasa) y no se redistribuyen; es necesario aceptar sus términos antes de usar clips emocionales con `add_voice()`.
- El modelo solo cubre telugu; no se documenta soporte multilingüe.
- La licencia MIT aplica al repositorio del pipeline; conviene verificar los términos del modelo base IndicF5 y de los corpus utilizados (SYSPIN, Rasa) para uso comercial.
- No se han publicado datos sobre sesgos, riesgo de alucinación acústica ni comportamiento con textos fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-tts
- Modelo base IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Repositorio IndicF5: https://github.com/ai4bharat/IndicF5
- Modelo STT asociado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Demo: https://huggingface.co/spaces/yeshh008/telugu-voice-demo
- Corpus SYSPIN Telugu: https://huggingface.co/arpit-tiwari/syspin-telugu-tts
- Corpus Rasa: https://huggingface.co/ai4bharat/Rasa
- UTMOS22 (SpeechMOS): https://huggingface.co/tarepan/SpeechMOS
