# thelarryproject/larry-vocoder-v1

## Resumen

larry-vocoder-v1 es un vocoder mel-to-waveform desarrollado por thelarryproject. Convierte representaciones de mel-log de 16 kHz y 80 bandas en audio de forma de onda. Se trata de un modelo condicional de flow matching sobre una STFT compleja comprimida, entrenado con pérdida adversarial sobre salidas muestreadas. El objetivo es reconstruir audio inteligible y con calidad acústica cercana al original a partir de mels, una pieza clave en pipelines de text-to-speech (TTS) y conversión de voz.

El modelo se publica en la librería `larry` con licencia CC-BY-4.0, orientado exclusivamente al inglés. La versión de inferencia contiene 20.099.412 parámetros; el checkpoint publicado incluye además los discriminadores de entrenamiento (42.519.760 parámetros adicionales), que pueden descartarse mediante `inference_model()` en modo librería. El repo ocupa 0,3 GB en formato safetensors.

Su relevancia reside en el enfoque: el objetivo no es la forma de onda directa, sino una STFT compleja comprimida (magnitud^0.5 con fase), invertida mediante iSTFT. Se entrena con un generador de 6 bloques ConvNeXt condicionado por tiempo de flujo mediante adaptive layer norm, y discriminadores multiperiodo y de subbandas multirresolución. El modelo es reciente (creado en diciembre de 2026) y tiene un uso muy limitado en el Hub (0 descargas, 1 like).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching condicional con red de velocidad ConvNeXt (6 bloques, ancho 512, ancho interno 1536, kernel depthwise 7) + upsampling por convolucion transpuesta 2x; objetivo STFT compleja comprimida e iSTFT |
| Parametros totales | 62.646.132 en el checkpoint (20.099.412 de generador en inferencia + 42.519.760 de discriminadores de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto; entrada fija de mels 80 bandas a 16 kHz, 50 frames/s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una cadena de cuatro etapas: frontend de log-mel (16 kHz, 80 bandas, escala Slaney, FFT de 640 puntos, hop de 320 muestras, 50 frames/s, log10 con suelo 1e-5); una convolución transpuesta que duplica los mels a 100 frames/s; una red de velocidad compuesta por 6 bloques ConvNeXt (ancho 512, ancho interno 1536, kernel depthwise 7) condicionada por el tiempo de flujo mediante adaptive layer norm, más una ruta lineal desde el embedding de tiempo que escala la entrada ruidosa; y un objetivo de STFT comprimida (FFT de 640 puntos, hop de 160 muestras, magnitud elevada a 0.5 conservando la fase, partes real e imaginaria escaladas por 2,72, 642 canales) que se invierte con iSTFT hasta la forma de onda. La generación integra el flujo desde ruido en un número fijo de pasos.

El entrenamiento se realizó en dos fases sobre 37.231,2 horas de audio y 183,9 horas de validación. La mezcla ponderada incluye Libriheavy-large (0,45), Common Voice 27.0 (0,12), thelarryproject/scotus (0,09), HiFi-TTS other (0,15), HiFi-TTS clean (0,10), VCTK (0,06) y LJSpeech (0,03), todo con datos PD, CC0 o CC-BY (sin ND, NC ni SA). La fase 1 (0-15.000 pasos) usa solo flow matching durante 8,2 h; la fase 2 (15.000-100.000 pasos) añade pérdida adversarial, feature matching y L1 sobre mel muestreado durante 58,0 h. La fase 3 promedia uniformemente los pesos del generador de los checkpoints 91.000 a 100.000. Se entrenó con 2x RTX 4090 en bf16, optimizador Muon (LR 5e-4, warm-up 2.000 pasos, decaimiento coseno hasta 5e-5 en el paso 100.000, weight decay 0,1, clip de gradiente 1,0) y un discriminador multiperiodo (periodos 2, 3, 5, 7, 11) más un discriminador de subbandas multirresolución complejo (ventanas 1024, 512, 256; 5 bandas) con pérdida GAN de mínimos cuadrados. Las salidas falsas adversariales se generaron con 8, 16 o 32 pasos de muestreo, con gradientes a través de los dos últimos pasos.

## Capacidades

- Vocoder mel-to-waveform: convierte mels de 16 kHz y 80 bandas en audio de forma de onda.
- Generacion por flow matching con integracion en numero fijo de pasos (8, 16 o 32; la calidad publicada solo garantiza esos ajustes con coeficiente sway -1.0).
- Modelo condicional sobre la STFT compleja comprimida, con inversion por iSTFT.
- Uso como libreria Python (`larry`), con `inference_model()` para descartar los discriminadores de entrenamiento.
- Modelo monohablante en cuanto a idioma declarado: solo ingles.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento textual (no es un LLM).
- No se declara soporte multilingue ni control de hablante explicito.

## Casos de uso

- Sintesis de voz en pipelines TTS: integrado aguas abajo de un modelo texto-a-mel, el vocoder reconstruye el audio final con mels de 80 bandas a 16 kHz. Su diseño flow matching comprimido permite generar a 100 frames/s con pasos fijos.
- Conversión de voz (voice conversion): dada una mel generada por un sistema de conversion, el vocoder produce la forma de onda preservando la inteligibilidad medida (WER gap de +0,05 % con larry-speech-encoder y +0,59 % con wav2vec2-large-960h).
- Reconstruccion de audio para investigacion en modelos acusticos: al existir una metrica publicada de inteligibilidad y metricas de senal (ESTOI 0,927, M-STFT 0,851), sirve como referencia comparativa en experimentos de vocoders.
- Estandarizacion de audio en pipelines de speech-to-speech: conversiones intermedias mel pueden resintetizarse con el vocoder sin alterar metricas de reconocimiento.
- Evaluacion de conjuntos de datos mediante re-sintesis: aplicando el vocoder a mels de datasets de habla (Libriheavy, Common Voice, VCTK, HiFi-TTS, LJSpeech) se pueden comparar originales y reconstruidos con las metricas del modelo.
- Prototipado de asistentes de voz en ingles en entornos de investigacion, dado que el modelo es pequeno (20,1 M de parametros en inferencia) y ligero en memoria.
- Generacion orientada a calidad de pulses glotales en habla: los datos publicados muestran una reduccion del exceso de suavizado de pulsos respecto a un checkpoint individual (pulse sharpness gap de 1,60 frente a 1,82).

## Benchmarks y rendimiento

Inteligibilidad (100.000 pasos, 32 clips de validacion por fuente; WER generado menos original):

| Reconocedor | WER original | WER vocoder | WER gap | CER gap |
|---|---|---|---|---|
| larry-speech-encoder v1 (cabeza CTC) | 3,90 % | 3,95 % | +0,05 % | +0,06 % |
| facebook/wav2vec2-large-960h-lv60-self | 3,64 % | 4,23 % | +0,59 % | +0,21 % |

Metricas de senal (16 clips de validacion, 32 pasos, sway -1.0, media de 3 semillas de ruido):

| Metrica | v1 | Checkpoint unico paso 100.000 |
|---|---|---|
| Pulse sharpness gap, media absoluta | 1,60 | 1,82 |
| Pulse sharpness gap, fuentes limpias | -2,48 | -2,88 |
| CPP gap (dB) | -0,85 | -0,96 |
| ESTOI | 0,927 | 0,926 |
| M-STFT | 0,851 | 0,852 |
| Error mediano de F0 (cents) | 17,6 | 17,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: el generador tiene 20,1 M de parametros; en bf16 o fp16 ocupa alrededor de 40 MB de pesos, mas buffers de activacion. Deberia caber en cualquier GPU consumer con varios GB de VRAM; el checkpoint completo con discriminadores ocupa mas, aunque son descartables en inferencia.
- GPU recomendadas: no se especifican; el entrenamiento uso 2x RTX 4090, por lo que una RTX 4090 (o inferior) es suficiente en inferencia.
- Opciones de despliegue: libreria `larry` (Python). No se mencionan soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El modelo integra el flujo en 8, 16 o 32 pasos fijos y opera a 100 frames/s, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larry-vocoder-v1 | 20,1 M (generador); 62,6 M (checkpoint) | Mels 16 kHz, 80 bandas | WER gap +0,05 % (CTC), ESTOI 0,927 | CC-BY-4.0 | Hub, libreria `larry` |
| Checkpoint unico paso 100.000 (ablation del mismo proyecto) | 20,1 M | Igual | Pulse sharpness gap 1,82; ESTOI 0,926 | CC-BY-4.0 | No publicado como modelo separado |
| Vocoders convencionales tipo HiFi-GAN o BigVGAN | No disponible en la informacion | Mels 80 bandas | No disponible en la informacion | No disponible | No disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros vocoders de terceros; la unica comparacion disponible es la ablation interna frente al checkpoint individual.

## Limitaciones y advertencias

- La model card declara explicitamente que no se obtuvo consentimiento explicito de los titulares originales para el entrenamiento de IA y que se asume consentimiento basado en licencias PD, CC0 o CC-BY.
- Solo cubre ingles; no se declara soporte multilingue.
- La calidad publicada solo aplica a las configuraciones de integracion con 8, 16 o 32 pasos y sway -1.0; otros ajustes no estan validados.
- Los splits de validacion de Libriheavy y HiFi-TTS comparten hablantes con sus splits de entrenamiento; CV27, scotus, VCTK y librispeech son speaker-disjoint.
- El checkpoint incluye discriminadores de entrenamiento; si se cargan sin `inference_model()` se desperdicia memoria y computo.
- No se declara control de hablante, de prosodia ni de estilo; el modelo es un vocoder, no un TTS completo, y requiere un frontend externo que genere mels.
- No se dispone de datos de sesgos, riesgos de alucinacion (no aplica en sentido generativo de texto) ni de seguridad acustica resultados en la informacion proporcionada.
- Modelo reciente y sin adopcion observable en el Hub (0 descargas, 1 like), por lo que la robustez en produccion no esta validada de forma independiente.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero deben tenerse en cuenta las condiciones de los datasets derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelarryproject/larry-vocoder-v1
- Repositorio del proyecto: https://github.com/Mekadrom/larry
- Lineage/provenance: https://huggingface.co/thelarryproject/larry-vocoder-v1/resolve/main/docs/provenance.png
- Datasets citados: thelarryproject/libriheavy-large-index-vocoder, thelarryproject/common-voice-27-index-vocoder, thelarryproject/scotus-index-vocoder, thelarryproject/hifi-tts-all-index-vocoder, thelarryproject/vctk-index-vocoder, thelarryproject/lj-speech-index-vocoder, thelarryproject/libriheavy-test_clean_large-index-vocoder, thelarryproject/libriheavy-test_other_large-index-vocoder, thelarryproject/librispeech-asr-index-vocoder-validation
- Reconocedor citado en evaluacion: https://huggingface.co/facebook/wav2vec2-large-960h-lv60-self
