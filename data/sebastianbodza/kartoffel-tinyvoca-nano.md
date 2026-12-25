# SebastianBodza/Kartoffel-TinyVoca-Nano

## Resumen
Kartoffel-TinyVoca-Nano es un modelo de sintesis de voz (text-to-speech) en aleman desarrollado por SebastianBodza. Con apenas 6,84 millones de parametros, es una implementacion ultraligera de la familia TinyVoca que genera audio de voz en CPU a una velocidad aproximada de 15 veces el tiempo real usando un solo hilo de procesador.

El modelo resuelve el problema de la sintesis de voz de calidad en entornos con recursos muy limitados: no requiere GPU, no depende de espeak-ng en tiempo de ejecucion (incluye su propio G2P aleman `dizione`) y su repositorio completo ocupa solo 0,3 GB. La version v0.3.3 anade control de emociones (neutral, angry, happy, sad) con intensidad ajustable, manteniendo la misma arquitectura y tamano.

Es relevante ahora porque combina un vocoder NSF-iSTFTNet exportado a ONNX (7,83 MB), 74 voces disponibles y supervision perceptual con WavLM-base-plus, todo bajo licencia CC-BY-4.0, lo que facilita su integracion en aplicaciones embebidas, agentes de voz y sistemas sin acceso a hardware acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS acustico con vocoder NSF-iSTFTNet (ONNX) y encoders de texto/duracion/hablante |
| Parametros totales | 6.840.488 (6,84 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto por frase; entrenado con recortes de 128 frames, ~1,37 s) |
| Tipos de cuantizacion | no disponible (exportacion ONNX del vocoder incluida) |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento
El modelo sigue un diseno de TTS en dos etapas: un modelo acustico que predice caracteristicas de habla a partir del texto (con encoder de texto, predictor de duracion y embeddings de hablante) y un vocoder NSF-iSTFTNet que convierte esas caracteristicas en forma de onda. El G2P aleman `dizione` (Apache-2.0) va empaquetado con el modelo, eliminando la dependencia de espeak-ng. La version v0.3.1 anadio 483.000 clips sinteticos alemanes adicionales sobre el conjunto de v0.3 y entreno tambien el lado de texto: primero 20.000 pasos de fine-tuning del encoder de texto, predictor de duracion y embeddings de hablante, y despues 35.000 pasos con la receta GAN de v0.3.

Entre las innovaciones de la version v0.3 destacan la supervision perceptual y de timbre de hablante con `microsoft/wavlm-base-plus` congelado (coincidencia de caracteristicas en capas 2, 4, 6, 8, 10 y 12, y consistencia coseno de timbre en capas 3 y 6), el entrenamiento con contexto largo de 128 frames (~1,37 s) y 50 % de prosodia predicha, la optimizacion diferenciable de SpeechMOS (DiffRO) anclada con BigVGAN-v2 multi-escala, WavLM, discriminadores MPD/Complex-STFT y perdida de fase anti-aliasing (APNet2). La version v0.3.3 se fine-tuneo desde v0.3.1 sobre 3.204 clips emocionales generados con Qwen3-TTS, mezclados con los datos regulares: 20.000 pasos para el modelo acustico y 12.000 pasos GAN adicionales junto al vocoder. El control emocional se implementa como un pequeno desplazamiento aprendido sobre las caracteristicas de texto y de frame, escalado por el parametro `strength`, que modifica timing, tono, sonoridad y energia sin alterar directamente el timbre.

## Capacidades
- Sintesis de voz en aleman con 74 voces identificadas (por ejemplo `m10`, `f01`, `s01`).
- Control de emociones: neutral, angry, happy y sad, con intensidad ajustable mediante `strength` (por defecto 1,0).
- Inferencia en CPU a aproximadamente 15 veces el tiempo real en un solo hilo.
- Exportacion ONNX del vocoder (7,83 MB) para despliegue ligero.
- G2P aleman nativo empaquetado (`dizione`), sin dependencia de espeak-ng.
- Mejoras de limpieza de salida activadas por defecto: `voiced_vowels=True` evita vocales con caida a creak y un fade-out de 10 ms elimina el clic final.
- No dispone de capacidades de vision, audio de entrada, tool calling ni razonamiento multimodal; su unica tarea es la sintesis de voz a partir de texto.

## Casos de uso
- Asistentes de voz embebidos sin GPU: el modelo genera habla en CPU a ~15x tiempo real con un solo hilo, por lo que puede ejecutarse en Raspberry Pi, routers o dispositivos IoT con recursos muy limitados.
- Atencion al cliente automatizada en aleman: las 74 voces permiten asignar identidades sonoras distintas a diferentes flujos o marcas, y el control emocional permite responder con tono neutro o empatico segun el contexto.
- Generacion de avisos y notificaciones dinamicas: al pesar solo 6,84 M de parametros y ocupar 0,3 GB el repositorio, se puede integrar en aplicaciones moviles o de escritorio para leer alertas en tiempo de ejecucion sin servicios en la nube.
- Accesibilidad y lectores de pantalla: la baja latencia y el bajo uso de recursos permiten narrar texto en tiempo real en sistemas donde un TTS basado en GPU no es viable.
- Prototipado rapido de interfaces de voz: el espacio de Hugging Face incluido y la API simple (`tts.synthesize(texto, voice="m10", emotion="angry", strength=1.0)`) permiten evaluar voces y emociones sin infraestructura.
- Dooblaje y contenido sintetico de bajo coste: el control emocional con UTMOS de 4,26-4,43 segun emocion y CER del 0,0 % con Whisper facilita generar locuciones para videos, tutoriales o audiolibros en aleman.
- Generacion de datos sinteticos de voz: con 74 voces y emociones ajustables, puede usarse para aumentar datasets de ASR o de clasificacion emocional en aleman.

## Benchmarks y rendimiento
Evaluacion de la version v0.3.3 sobre 24 voces x 3 frases no vistas por emocion, con `strength` 1.0:

| Metrica | Neutral | Angry | Happy | Sad |
|---|---:|---:|---:|---:|
| UTMOS | 4,41 | 4,33 | 4,43 | 4,26 |
| Similitud de voz (ECAPA) | 106 % | 83 % | 92 % | 96 % |
| Tasa de error de caracteres (Whisper) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

Comparativa de versiones segun la model card:

| Version | Metricas clave |
|---|---|
| v0.3.1 | Similitud de hablante 0,776 (desde 0,764), UTMOS 4,303 (desde 4,254), WER 3,08 % (desde 3,14 %) en 353 clips de 72 voces; UTMOS medio 4,437 |
| v0.3 | UTMOS medio 4,403 |
| v0.2 | WER 5,50 %, Tech WER 8,20 % con 5.415 frases alemanas modernas |

Advertencia del autor: UTMOS forma parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela. En una prueba ciega informal, la diferencia de v0.3.1 frente a v0.3 fue sutil.

## Requisitos de hardware
- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. Con 6,84 M de parametros en precision habitual, la huella en memoria es de decenas de MB, mas el vocoder ONNX de 7,83 MB.
- GPU recomendadas: no son necesarias; cualquier CPU moderna es suficiente. Si se desea GPU, cualquier tarjeta consumer sirve dada la escala del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, aunque su ventaja principal es no necesitarla.
- Opciones de despliegue: PyTorch con la libreria del repositorio, exportacion ONNX (vocoder incluido), espacio de Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: aproximadamente 15 veces el tiempo real en un solo hilo de CPU. No se publican cifras de latencia por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Emociones | CPU | Licencia |
|---|---|---|---:|---|---|
| Kartoffel-TinyVoca-Nano | 6,84 M | Aleman | Si (4) | ~15x RT en 1 hilo | CC-BY-4.0 |
| Piper (alternativas ligeras de TTS) | no disponible en esta informacion | Multiidioma | no disponible | Si | MIT (segun conocimiento general; verificar) |
| XTTS-v2 / Coqui (calidad superior) | no disponible en esta informacion | Multiidioma | Control por referencia, no etiquetas | No recomendado | no disponible |
| Qwen3-TTS (generador de datos usado por el autor) | no disponible en esta informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica rigurosa con alternativas del mismo tamano; la model card no incluye tablas comparativas con otros modelos.

## Limitaciones y advertencias
- Solo soporta aleman; no hay evidencia de capacidad multilingue.
- Las voces agudas pueden sonar algo rasposas o roboticas con emociones fuertes (el propio autor cita `f01` en happy o `f29` en sad).
- Con `strength` por encima de 1,0 la voz se aleja del hablante original.
- UTMOS es parte del objetivo de entrenamiento, lo que puede sobreestimar la calidad percibida real.
- La evaluacion emocional se realizo con 24 voces y 3 frases por emocion; la cobertura es limitada.
- Los datos emocionales de entrenamiento se generaron sinteticamente con Qwen3-TTS, lo que puede introducir artefactos propios de esa fuente.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; debe cumplirse el requisito de atencion al autor. El G2P empaquetado `dizione` tiene licencia Apache-2.0.
- No incluye capacidades de entrada de audio (no es un sistema de clonacion de voz zero-shot) ni de control por referencia en tiempo de inferencia mas alla de las 74 voces.
- El control emocional modifica timing, tono, sonoridad y energia, no el timbre directamente; la similitud de voz cae al 83 % en angry.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Espacio de demostracion: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Rama v0.3.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.2
- Rama v0.3.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.1
- Rama v0.3: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3
- Rama v0.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.2
- Rama v0.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.1
- Rama baseline: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/baseline
