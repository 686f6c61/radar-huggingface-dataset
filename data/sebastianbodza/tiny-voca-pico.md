# SebastianBodza/tiny-voca-pico

## Resumen

tiny-voca-pico es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por SebastianBodza como versión podada y destilada de n4ze3m/tiny-voca, un TTS ligero creado originalmente por Muhammed Nazeem. El modelo reduce el tamaño de 4,54 M a 1,69 M de parámetros manteniendo dos voces (F2 y M2), la misma interfaz de entrada y salida y una calidad prácticamente equivalente según las métricas publicadas.

La versión v3 sustituye la atención de los cinco bloques acústicos por convoluciones depthwise sobre 31 tramas, una idea inspirada en ConvNeXt, lo que mantiene la latencia estable en frases largas: rinde a 83x tiempo real con una sola hebra de CPU en frases de 23 s frente a 33x del modelo original. Incluye pesos en safetensors, PyTorch y varias cuantizaciones ONNX (float32, fp16, int8 y 4 bits) con ficheros de entre 4,9 y 9,8 MB.

Su relevancia radica en que permite TTS neuronal en inglés en dispositivos sin GPU, con un consumo de memoria mínimo y licencia Apache 2.0, lo que facilita su integración en aplicaciones de borde, sistemas embebidos y pipelines de audio a gran escala.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis acústica con encoder de texto y bloques de pitch con atención, y cinco bloques acústicos con convolución depthwise (estilo ConvNeXt) en lugar de atención |
| Parámetros totales | 1.686.895 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa una frase por llamada, el modelo original está entrenado con frases de hasta 23 s aproximadamente |
| Tipos de cuantización | float32, fp16, int8 y 4 bits (MatMulNBits en ONNX); safetensors en precisión completa |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (.pt) y ONNX (model.onnx, model_fp16.onnx, model_int8.onnx, model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo parte de n4ze3m/tiny-voca y aplica una poda estructurada: en el encoder de texto y en los bloques de pitch se conservan 2 de 4 cabezas de atención y 160 de 640 neuronas feed-forward, seleccionadas por su contribución a la señal medida sobre lotes de entrenamiento. Los cinco bloques acústicos eliminan la atención y usan una convolución depthwise sobre 31 tramas con 340 de las 640 neuronas; los bloques de pitch mantienen la atención porque sin ella la predicción de tono perdía estabilidad.

El entrenamiento se realizó en cuatro fases: 5.000 pasos de destilación de estados ocultos, duraciones, pitch, energía y parámetros de filtro del modelo original; 70.000 pasos sobre el conjunto de entrenamiento original (17,6 horas de audio) con las pérdidas espectrales y adversarias originales y el modelo original como guía con peso decreciente; y 10.000 pasos adicionales de entrenamiento con matrices redondeadas a 4 bits para generar `model_q4.onnx`, que tiene pesos propios. Se inspira en micro-voca (convoluciones ConvNeXt en la parte de audio) y en Pingo (entrenamiento consciente de baja precisión), aunque el código es propio y no se reutilizaron pesos de esos proyectos.

## Capacidades

- Síntesis de voz en inglés a 24 kHz a partir de texto fonemizado mediante el fonemizador dizione.
- Dos voces predefinidas: F2 (índice 0) y M2 (índice 1).
- Control de velocidad, desplazamiento de tono (pitch_shift) y rango de tono (pitch_range) como parámetros de entrada.
- Devuelve audio y duraciones por fonema, lo que permite alineamiento temporal.
- Inferencia en CPU sin GPU con una sola hebra a velocidades entre 83x y 115x tiempo real según la longitud de la frase.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Lectura de notificaciones y accesibilidad en aplicaciones de escritorio o móviles: el modelo cabe en 5-10 MB y se ejecuta en CPU, por lo que puede sintetizar avisos en tiempo real sin conexión ni GPU.
- Sistemas embebidos y dispositivos IoT con voz: con 1,69 M de parámetros y una huella de memoria inferior a 10 MB es viable integrarlo en Raspberry Pi o microcontroladores con ONNX Runtime.
- Generación de audiolibros o boletines en lote: la velocidad de 83x-115x tiempo real con una hebra permite generar horas de audio en minutos y escalar horizontalmente con procesos paralelos.
- Prévisualización de locuciones en herramientas de autoría de contenido: los controles de velocidad y pitch permiten ajustar la locución antes de pasar a un TTS de mayor calidad.
- Pruebas automatizadas de pipelines de audio: el modelo sirve como generador determinista de voz para validar sistemas de ASR, diarización o detección de voz sin depender de servicios externos.
- Asistentes de voz locales con presupuesto de cómputo mínimo: al no requerir GPU y mantener latencia estable en frases largas (hasta 23 s), encaja en asistentes de borde que priorizan privacidad y consumo.
- Doblaje rápido de prototipos y demos: dos voces y control de pitch permiten generar diálogos de prueba para vídeos o videojuegos en fase de desarrollo.

## Benchmarks y rendimiento

Los datos provienen de la model card y se evaluaron sobre los 594 clips del split de test del dataset original, comparando el audio sintetizado con las grabaciones de las mismas frases.

| Métrica | Grabaciones | tiny-voca | pico v2 | pico v3 (este) |
|---|---:|---:|---:|---:|
| Parámetros | — | 4.537.291 | 1.690.315 | 1.686.895 |
| Distancia de Fréchet WavLM (menor es mejor) | 0 | 8,0 | 8,8 | 8,2 |
| WER (Whisper large-v3-turbo) | 1,1 % | 1,0 % | 1,0 % | 0,9 % |
| Similitud de voz (WavLM) | 1 | 0,940 | 0,937 | 0,938 |
| Distancia mel DTW a la grabación (menor es mejor) | 0 | 0,721 | 0,727 | 0,722 |
| UTMOS | 4,44 | 4,34 | 4,37 | 4,37 |
| Velocidad ONNX, 1 hebra CPU, frase de 2 s | — | 72x tiempo real | 108x | 115x |
| Velocidad ONNX, 1 hebra CPU, frase de 8 s | — | 55x | 90x | 106x |
| Velocidad ONNX, 1 hebra CPU, frase de 23 s | — | 33x | 57x | 83x |

La model card indica que las diferencias de WER están dentro del ruido, que la diferencia de distancia de Fréchet frente al original (+0,24; IC 95 % de -0,44 a +0,92) no es significativa y que la diferencia frente a v2 (-0,61; IC 95 % de -1,29 a +0,07) tampoco lo es de forma clara. No se realizó prueba de escucha formal.

Calidad por fichero:

| Fichero | Tamaño | WER | Distancia de Fréchet |
|---|---:|---:|---:|
| `model.safetensors` | 6,8 MB | 0,9 % | 8,2 |
| `onnx/model.onnx` (float32) | 9,8 MB | 0,9 % | 8,0 |
| `onnx/model_fp16.onnx` | 6,8 MB | 0,9 % | 8,1 |
| `onnx/model_int8.onnx` | 5,6 MB | 1,0 % | 8,0 |
| `onnx/model_q4.onnx` | 4,9 MB | 0,9 % | 8,1 |

## Requisitos de hardware

- VRAM estimada: no necesita GPU; con 1,69 M de parámetros la huella en memoria es de decenas de MB como máximo entre pesos y activaciones.
- GPU recomendadas: cualquiera con soporte de PyTorch u ONNX Runtime, aunque el modelo está optimizado para CPU y no requiere aceleración.
- Cabe en cualquier GPU de consumo e incluso en CPU de gama baja o dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (recomendado, con los ficheros de `onnx/`), PyTorch con el paquete `tiny_voca` modificado incluido en el repositorio y el fonemizador dizione. `model_q4.onnx` requiere una versión reciente de onnxruntime por el operador `MatMulNBits`.
- Latencia y throughput: 115x tiempo real en frases de 2 s, 106x en frases de 8 s y 83x en frases de 23 s, medido con ONNX y una sola hebra de CPU. `model_fp16.onnx` guarda las matrices en media precisión pero calcula en float32, por lo que ahorra espacio, no tiempo.
- Solo las matrices de los bloques de red están cuantizadas; el oscilador de pitch y los filtros permanecen en float32.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| tiny-voca-pico (este) | 1.686.895 | en | Apache 2.0 | Hugging Face, ONNX y safetensors | 83x-115x tiempo real en CPU, dos voces |
| n4ze3m/tiny-voca (original) | 4.537.291 | en | no disponible en la información | Hugging Face | 33x-72x tiempo real en CPU, dos voces, referencia de calidad |
| micro-voca (Bryant Hargreaves) | no disponible | no disponible | no disponible | hargreaves.dev/micro-voca | Inspiración de la v3; usa convoluciones ConvNeXt en el audio |
| Pingo (semfence/pingo-en-edge) | no disponible | en (por el nombre del repo) | no disponible | Hugging Face | Inspiración de la v3; entrenado para pesos de baja precisión |

No se dispone de datos de benchmarks de los modelos comparables aparte de los del original tiny-voca incluidos en la tabla de rendimiento.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas y requiere un fonemizador específico (dizione) con el modo `DIZIONE_DATA=phonemizer`.
- Una frase por llamada ONNX y debe terminar en signo de puntuación; no está pensado para entradas largas sin segmentar.
- Riesgo de alucinación acústica o artefactos en entradas atípicas: no se han publicado pruebas de escucha formales y las métricas son automáticas (WER con Whisper, WavLM, UTMOS).
- Sesgos de voz: solo hay dos voces (F2 y M2) entrenadas sobre 17,6 horas de audio, lo que limita la diversidad de acentos y estilos.
- La licencia Apache 2.0 permite uso comercial, pero el código de inferencia PyTorch del repositorio es una modificación del proyecto original; el paquete sin modificar no puede cargar estos pesos.
- `model_q4.onnx` depende del operador `MatMulNBits` de ONNX Runtime; versiones antiguas no lo soportarán.
- El modelo no es MoE ni soporta tool calling, visión, agentes ni razonamiento multi-paso; cualquier caso de uso fuera de la síntesis de voz está fuera de su alcance.
- La cuantización a fp16 ahorra espacio pero no acelera la inferencia al calcular en float32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/tiny-voca-pico
- Modelo original: https://huggingface.co/n4ze3m/tiny-voca
- Código del proyecto original: https://github.com/n4ze3m/tiny-voca
- Dataset: https://huggingface.co/datasets/n4ze3m/tiny-voca
- Fonemizador dizione: https://github.com/n4ze3m/dizione
- micro-voca (inspiración): https://hargreaves.dev/micro-voca/
- Pingo (inspiración): https://huggingface.co/semfence/pingo-en-edge
- Paper ConvNeXt (inspiración arquitectónica): https://arxiv.org/abs/2201.03545
- Muestras de audio: https://huggingface.co/SebastianBodza/tiny-voca-pico/resolve/main/samples/F2-1.wav y https://huggingface.co/SebastianBodza/tiny-voca-pico/resolve/main/samples/M2-4.wav
