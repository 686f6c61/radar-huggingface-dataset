# showf/hebstt-he-v11-ct2

## Resumen

HebSTT Hebrew telephone model (v11, CTranslate2) es un modelo de reconocimiento automatico del habla (ASR) en hebreo, desarrollado por el usuario showf y afinado a partir de `ivrit-ai/whisper-large-v3-turbo`. Su especializacion es el audio telefonico real: dictados de buzon de voz a 8 kHz y comandos de voz cortos, un dominio donde los modelos Whisper genericos pierden precision por la baja calidad de la senal. El modelo se distribuye en formato CTranslate2 (float16, ~1,6 GB) para su uso directo con faster-whisper.

El modelo resuelve un problema concreto: la transcripcion fiable de llamadas telefonicas en hebreo, con una reduccion del 28 % en tasa de error de caracteres (CER) frente al modelo base en dictados telefonicos reales y del 56 % en dictados cortos de menos de 5 segundos. Esta en produccion diaria en un servicio de buzon de voz telefonico desde el 12 de diciembre de 2026.

Es relevante porque demuestra que un afinado especifico de dominio sobre un modelo turbo de Whisper puede mejorar sustancialmente el rendimiento en audio degradado sin aumentar el coste computacional, y porque se publica con licencia Apache-2.0 y un formato listo para despliegue en GPU de consumo (12 GB de VRAM). El repositorio original ha sido migrado a `kolai-he/KolAI-STT` con los mismos ficheros byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), convertido a CTranslate2 |
| Parametros totales | no disponible (modelo base Whisper large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | float16 (formato publicado en CTranslate2) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (`model.bin`, ~1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `ivrit-ai/whisper-large-v3-turbo`, un Whisper large-v3-turbo afinado para hebreo por ivrit.ai, y se convierte a CTranslate2 en precision float16 para inferencia con faster-whisper. La arquitectura subyacente es la de Whisper: un encoder-decoder transformer con atencion completa, disenado para transcripcion de audio en ventanas de 30 segundos.

El afinado se realizo con aproximadamente 75 horas de audio telefonico en hebreo: 14.669 dictados y 7.500 comandos de voz, cada transcripcion revisada dos veces, mas 1.173 muestras de silencio para que el modelo no invente texto ante ruido de linea. El audio y las transcripciones son privados y no se han publicado; solo se distribuye el modelo. No se indica en la informacion disponible si se empleo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Transcripcion de voz a texto en hebreo, optimizada para audio telefonico a 8 kHz.
- Manejo de dictados largos (buzon de voz) y comandos de voz cortos (menos de 5 segundos).
- Resistencia al ruido de linea: 0 transcripciones inventadas en 200 muestras de ruido puro sin habla.
- Integracion con faster-whisper mediante `beam_size=5` y `vad_filter=True`.
- Deteccion de incertidumbre mediante el log-probabilidad medio: si es inferior a -0.30, la transcripcion debe tratarse como dudosa.
- No soporta tool calling, agentes, vision ni audio multilingue; es un modelo ASR monoidioma (hebreo).

## Casos de uso

- Buzon de voz telefonico automatizado: el modelo transcribe dictados de llamadas reales a 8 kHz con un CER del 5,31 %, lo que permite generar resumenes o busquedas sobre los mensajes de voz. Es su caso de uso principal y esta en produccion desde diciembre de 2026.
- Atencion al cliente por telefono: transcripcion de llamadas entrantes en hebreo para alimentar sistemas de ticketing o analitica de calidad, aprovechando la reduccion del 28 % de CER frente al modelo base en audio telefonico.
- Enrutamiento por comandos de voz: los comandos cortos (menos de 5 s) alcanzan un CER del 2,18 %, adecuado para menus de voz con 10 opciones donde la precision en frases breves es critica.
- Servicio de transcripcion autoalojado: desplegado con HebSTT en una GPU alquilada (por ejemplo, Vast.ai) o en una RTX 3060 de 12 GB, sin depender de APIs externas.
- Analitica de calidad de call centers: procesamiento por lotes de grabaciones telefonicas en hebreo para extraer transcripciones y medir incidencias, con la ventaja de que el modelo cabe en GPU de consumo.
- Deteccion de audio sin habla: el modelo no inventa texto en ruido de linea (0 de 200 muestras), lo que permite filtrar llamadas vacias o buzones sin mensaje antes de procesarlos.
- Sistema de doble motor con umbral de confianza: cuando la log-probabilidad media baja de -0.30, la transcripcion se envia a un segundo motor o se solicita repeticion, un patron ya usado en produccion.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, menor es mejor), mismo audio para ambos modelos, `beam_size=5, vad_filter=True`, medido el 2026-12-11:

| Conjunto de prueba | Clips | ivrit.ai turbo oficial | Este modelo (v11) | Cambio |
|---|---:|---:|---:|---:|
| Dictados telefonicos reales, todos | 1.374 | 7,33 % | 5,31 % | -28 % |
| Dictados cortos (< 5 s) | 63 | 4,96 % | 2,18 % | -56 % |
| Dictados largos (>= 5 s) | 558 | 7,51 % | 5,37 % | -28 % |
| Comandos de voz (10 menus) | 753 | 6,80 % | 5,37 % | -21 % |
| Evaluacion humana de ivrit.ai, 8 kHz | 71 | 3,53 % | 3,46 % | aproximadamente igual |
| Ruido puro de linea (sin habla) | 200 | 0 inventados | 0 inventados | - |

La mejora se concentra en audio telefonico real (llamadas de prueba propias, nunca usadas en entrenamiento); en el conjunto de referencia general de ivrit.ai ambos modelos estan practicamente empatados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB de pesos en float16; con overhead de runtime, cabe holgadamente en 12 GB.
- GPU recomendadas: RTX 3060 (12 GB) con margen de sobra segun el autor; cualquier GPU con >= 4-6 GB de VRAM deberia ser suficiente en float16.
- Cabe en GPU de consumo: si, confirmado en RTX 3060.
- Opciones de despliegue: faster-whisper (libreria CTranslate2), servidor HebSTT autoalojado (despliegue en un clic en Vast.ai), o integracion directa via `WhisperModel` de faster-whisper.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | CER telefonico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HebSTT v11 (este modelo) | no disponible (base large-v3-turbo) | ventana Whisper 30 s | 5,31 % (real), 2,18 % (corto) | Apache-2.0 | HF: showf/hebstt-he-v11-ct2 y kolai-he/KolAI-STT |
| ivrit-ai/whisper-large-v3-turbo | no disponible (large-v3-turbo) | ventana Whisper 30 s | 7,33 % (real), 4,96 % (corto) | Apache-2.0 (segun este repo) | HF: ivrit-ai/whisper-large-v3-turbo |
| Whisper large-v3-turbo original de OpenAI | no disponible (turbo) | ventana Whisper 30 s | no disponible | MIT (segun informacion publica de OpenAI) | HF: openai/whisper-large-v3-turbo |

El modelo base de ivrit.ai es la alternativa directa; este afinado mejora el CER telefonico entre un 21 % y un 56 % segun el tipo de audio, a igualdad de formato y licencia. Frente al Whisper large-v3-turbo original no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo monoidioma: solo hebreo; no se ha evaluado para otros idiomas.
- El dominio de entrenamiento es telefonico (8 kHz); su comportamiento en audio de alta fidelidad (16 kHz o superior) no esta documentado.
- El audio y las transcripciones de entrenamiento son privados, por lo que no es posible auditar la composicion del dataset ni reproducir el afinado.
- Riesgo de alucinacion: el autor reporta 0 transcripciones inventadas en 200 muestras de ruido, pero no hay datos sobre otros tipos de audio degradado.
- El umbral de log-probabilidad de -0.30 es una recomendacion empirica de produccion, no una garantia; conviene validarlo en el dominio propio.
- El repositorio original `showf/hebstt-he-v11-ct2` ya no se actualiza; la version mantenida es `kolai-he/KolAI-STT` (mismos ficheros byte a byte).
- Licencia Apache-2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo base `ivrit-ai/whisper-large-v3-turbo` antes de un despliegue comercial.
- No dispone de datos publicados de latencia o throughput, por lo que el dimensionamiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/showf/hebstt-he-v11-ct2
- Repositorio migrado (KolAI-STT): https://huggingface.co/kolai-he/KolAI-STT
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Servidor HebSTT en GitHub: https://github.com/showf68/hebstt
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebstt/blob/main/colab/HebSTT_demo.ipynb
- Space en hebreo: https://huggingface.co/spaces/showf/hebstt
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
