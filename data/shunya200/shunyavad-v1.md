# ShUnYA200/ShunyaVAD-v1

## Resumen

ShunyaVAD v1 es un detector de actividad de voz (VAD) y de fin de turno (EoT) desarrollado por Shunya Studio, autor individual bajo el identificador ShUnYA200. El modelo resuelve dos problemas clásicos en asistentes de voz: distinguir voz de ruido de fondo y determinar cuándo el hablante ha terminado su turno, en lugar de reaccionar ante una pausa a mitad de frase. Está pensado para entornos ruidosos y para inglés, hindi y maratí.

La arquitectura es una red recurrente pequeña de 223.746 parámetros (0,90 MB en FP32 ONNX): un frontend de log-Mel causal de 64 bins, un codificador de tramas de dos capas y dos capas de GRU unidireccional con 128 unidades ocultas, con dos cabezas de salida (`p_speech` y `p_eot`). Se distribuye únicamente como ONNX y funciona en CPU sin PyTorch, lo que lo hace adecuado para dispositivos de borde y despliegues con requisitos mínimos de memoria.

Su relevancia actual reside en la combinación de tamaño, coste computacional y consistencia entre modos: el autor reporta una diferencia máxima de 0,00e+00 entre el procesamiento por lotes de un fichero completo y el modo de streaming con tramas de 20 ms, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend log-Mel causal de 64 bins (hop 20 ms, ventana 32 ms) + codificador de tramas de 2 capas LayerNorm+SiLU + 2 capas de GRU unidireccional (128 ocultos) + cabezas duales `p_speech` y `p_eot` |
| Parametros totales | 223.746 (0,90 MB en FP32 ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de estado recurrente con ventana causal; no se especifica una longitud de contexto en tokens) |
| Tipos de cuantizacion | No disponible (se publica FP32 ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en), hindi (hi), marati (mr); el modelo es acustico, por lo que el soporte de idioma se refiere a los datos de entrenamiento |
| Licencia | Apache 2.0 (codigo y pesos) |
| Formato de pesos | ONNX (FP32); no hay safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

El modelo procesa audio a 16 kHz con un frontend de log-Mel causal de 64 bins, con salto de 20 ms y ventana de 32 ms, lo que permite alimentar tramas de 320 muestras float32 en streaming. A la salida del frontend, un codificador de tramas de dos capas con LayerNorm y SiLU alimenta dos capas de GRU unidireccional con 128 unidades ocultas. Sobre el estado recurrente se colocan dos cabezas: una predice la probabilidad de voz (`p_speech`) y otra la probabilidad de fin de turno (`p_eot`). La naturaleza causal del frontend y la unidireccionalidad de las GRU son las que permiten obtener resultados idénticos en modo lote y en modo streaming, algo que el autor cifra en una diferencia máxima de 0,00e+00.

Según la model card, el entrenamiento utiliza voz abierta en inglés, hindi y maratí (LibriSpeech, AI4Bharat IndicVoices, Rasa y Kathbath), mezclada con ruido ambiental de ESC-50 (tráfico, ventiladores, lluvia, teclados, sirenas, tos, aplausos) y con reverberación de sala sintética, zumbido de corriente alterna a 50/60 Hz y pausas de duda a mitad de enunciado. No se documentan detalles sobre número total de horas de audio, duración del entrenamiento, tamaño de lote, tasa de aprendizaje ni si se empleó alguna fase de ajuste fino con preferencias.

## Capacidades

- Detección de actividad de voz en tramas de 20 ms con salida probabilística (`p_speech`).
- Predicción de fin de turno (`p_eot`) para distinguir una pausa a mitad de frase de una frase terminada.
- Procesamiento por lotes de ficheros completos con marcas de tiempo de los segmentos de voz.
- Streaming en tiempo real con consistencia bit-exacta respecto al modo por lotes.
- Inferencia en CPU pura con NumPy y ONNX Runtime, sin depender de PyTorch ni de GPU.
- Robustez a ruido ambiental real de ESC-50, zumbido de red eléctrica a 50/60 Hz y reverberación sintética.
- Soporte acústico orientado a inglés, hindi y maratí.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la detección de voz.

## Casos de uso

- Asistentes de voz con detección de fin de turno: usar `p_eot` con un umbral como 0,7 permite cerrar el turno del usuario antes de invocar al ASR, reduciendo la latencia percibida y evitando cortar frases con pausas naturales.
- Transcripción por lotes con marcas de tiempo: `get_speech_timestamps` devuelve segmentos con inicio y fin en segundos, de modo que un pipeline de ASR puede procesar solo las zonas con voz y ahorrar cómputo en ficheros largos.
- Telefonía y VoIP en dispositivos de borde: al costar 0,050 ms por trama de 20 ms (402× tiempo real con un hilo de CPU), el modelo consume menos del 0,25 % de un núcleo y puede ejecutarse en pasarelas o centralitas sin GPU.
- Preprocesado de corpus para entrenamiento de ASR en hindi y maratí: filtrar grabaciones con ESC-50 y ruido industrial, manteniendo una tasa de falsos positivos del 1,08 % en audio puramente ruidoso.
- Aplicaciones de accesibilidad en tiempo real: detección de voz en entornos domésticos con ventiladores, teclados y televisión de fondo a relaciones señal-ruido de 5 dB, donde el modelo mantiene un F1 de 94,99 %.
- Sistemas de captura en entornos con corriente alterna de 50/60 Hz (salas de servidores, plantas industriales): el entrenamiento incluye zumbido de red, lo que reduce falsos disparos frente a un VAD genérico.
- Modo de bajo consumo en microcontroladores o Raspberry Pi: el peso de 0,90 MB en ONNX y la ausencia de dependencias de PyTorch facilitan la integración en firmwares con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre clips reservados de inglés, hindi y maratí mezclados con ruido ambiental no visto de ESC-50:

| Condición | Speech F1 | Frame Accuracy |
|---|---|---|
| Limpio (EN / HI / MR) | 97,27 % | 97,42 % |
| 15 dB SNR (ruido real) | 96,38 % | 96,58 % |
| 5 dB SNR (ruido de fondo fuerte) | 94,99 % | 95,29 % |
| 0 dB SNR (ruido tan fuerte como el hablante) | 93,02 % | 93,52 % |
| Ruido puro ESC-50 (200 clips) | 1,08 % de tasa de falsos positivos | No disponible |
| Detección de fin de turno (EoT) | 94,42 % F1 | No disponible |

Rendimiento medido en MacBook Air M4 con un solo hilo de CPU:

| Modo | Latencia | Velocidad |
|---|---|---|
| Lote (audio de 60 s) | 30,1 ms | 1.991× tiempo real |
| Streaming (trama de 20 ms) | 0,050 ms/trama | 402× tiempo real |
| Diferencia máxima entre lote y streaming | 0,00e+00 | No aplica |

No se han publicado resultados de benchmarks en la informacion disponible para tareas comparables en el ecosistema VAD (por ejemplo, F1 frente a silero-vad o WebRTC VAD en los mismos conjuntos), ni se han publicado métricas en idiomas distintos de ingles, hindi y marati.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para CPU y su peso es de 0,90 MB en FP32.
- GPU: no requiere GPU; puede ejecutarse en cualquier CPU con ONNX Runtime.
- CPU de referencia reportada: MacBook Air M4 con un hilo, con 30,1 ms para 60 s de audio en modo lote.
- Consumo en streaming: 0,050 ms por trama de 20 ms, menos del 0,25 % de un núcleo de CPU.
- Opciones de despliegue: ONNX Runtime (CPU); el repositorio de GitHub incluye el script `shunya_vad.py` y un cuaderno de Colab. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni TensorRT.
- Latencia de extremo a extremo: no disponible más allá de la latencia por trama del modelo; el resto depende del pipeline de ASR y del sistema anfitrión.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShunyaVAD v1 | 223.746 (0,90 MB ONNX) | No disponible | 97,27 % F1 en voz limpia EN/HI/MR; 94,42 % F1 en EoT; 1,08 % FPR con ruido puro | Apache 2.0 | ONNX en Hugging Face y código en GitHub |
| Silero VAD | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada |
| WebRTC VAD | No disponible (basado en energía/GMM) | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada |
| TEN VAD | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos verificados de estos modelos alternativos dentro de la informacion proporcionada, por lo que no se establece comparacion numerica. La diferencia diferencial de ShunyaVAD v1 frente a VAD convencionales es la cabeza adicional de fin de turno y la consistencia bit-exacta entre lote y streaming.

## Limitaciones y advertencias

- El EoT es puramente acústico y no semántico: se basa en contornos de tono, energía y tiempos de pausa. Una pausa de 1,5 s a mitad de frase puede disparar un fin de turno falso, algo esperable en un modelo de 0,90 MB.
- La voz solapada o el televisor de fondo cuentan como voz humana, igual que en cualquier VAD.
- No hay evaluación publicada en idiomas distintos de inglés, hindi y maratí, ni datos sobre sesgo acústico según género, edad o acento.
- No se documentan resultados comparativos frente a otros VAD en los mismos conjuntos ni evaluaciones independientes de las cifras del autor.
- La licencia Apache 2.0 permite uso comercial, redistribución y modificación, siempre que se conserve el aviso de copyright y la licencia; no se indica ninguna restricción adicional para uso en producción.
- No se publican variantes cuantizadas (INT8, FP16), por lo que el despliegue en dispositivos muy restringidos requiere cuantizar el ONNX por cuenta del integrador.
- El repositorio indica un tamaño de 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto recién publicado sin validación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ShUnYA200/ShunyaVAD-v1
- Repositorio GitHub: https://github.com/Shunya2003/Shunya-VAD
- Cuaderno de demostración en Colab: https://colab.research.google.com/github/Shunya2003/Shunya-VAD/blob/main/demo_colab.ipynb
- Repositorio ShunyaVoice (TTS): https://github.com/Shunya2003/Shunya-audio
- Repositorio ShunyaSTT (ASR): https://github.com/Shunya2003/Shunya-STT
