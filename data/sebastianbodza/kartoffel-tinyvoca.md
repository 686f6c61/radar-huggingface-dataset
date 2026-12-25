# SebastianBodza/Kartoffel-TinyVoca

## Resumen

Kartoffel-TinyVoca (publicado bajo el identificador SebastianBodza/Kartoffel-TinyVoca) es un modelo de síntesis de voz (text-to-speech) en alemán de tamano extremadamente reducido: 6,84 millones de parámetros y un repositorio de 0,3 GB. Lo desarrolla el autor independiente SebastianBodza y su propuesta principal es ofrecer TTS alemán de calidad razonable ejecutable íntegramente en CPU, con un rendimiento declarado de aproximadamente 15 veces tiempo real en un único hilo de CPU.

La versión actual, v0.3.3, anade control de emociones (neutral, angry, happy, sad) con intensidad ajustable sobre 74 voces predefinidas. El modelo combina un modelo acústico con un vocoder NSF-iSTFTNet y se distribuye con pesos en safetensors y ONNX, además de un módulo G2P alemán nativo (dizione) que elimina la dependencia de espeak-ng en tiempo de ejecución.

Su relevancia reside en la combinación de licencia permisiva (CC-BY-4.0), tamano minimo, soporte ONNX y ejecución en CPU sin GPU, lo que lo hace adecuado para despliegues embebidos, aplicaciones de escritorio y entornos sin aceleración hardware donde otros modelos TTS de mayor tamano no son viables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico TTS con vocoder NSF-iSTFTNet (anti-metallic); supervisión perceptual con WavLM-base-plus congelado |
| Parámetros totales | 6.840.488 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS); entrenado con recortes de 128 frames (1,37 s) de prosodia predicha |
| Tipos de cuantización | No disponible (se distribuyen pesos PyTorch/ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX (vocoder ONNX de 7,83 MB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS de dos etapas: un modelo acústico que predice características a partir del texto (con codificador de texto, predictor de duración y embeddings de hablante) y un vocoder NSF-iSTFTNet que convierte dichas características en audio. La versión v0.3 introdujo supervisión perceptual y de timbre mediante WavLM-base-plus congelado (coincidencia de características multicapa en las capas 2, 4, 6, 8, 10 y 12, y consistencia coseno de timbre en las capas 3 y 6), entrenamiento con recortes de prosodia predicha de 128 frames, optimización perceptual SpeechMOS anclada (DiffRO) con pérdidas multi-escala mel de BigVGAN-v2, pérdida anti-wrapping de fase (APNet2) y discriminadores MPD/Complex-STFT.

En v0.3.1 se amplió el conjunto de datos con 483.000 clips sintéticos adicionales en alemán y se fine-tuneó también el lado de texto (codificador de texto, predictor de duración y embeddings de hablante) durante 20.000 pasos, seguido de 35.000 pasos del recetario GAN de v0.3. En v0.3.3 se anadió el control de emociones fine-tuneando desde v0.3.1 con 3.204 clips emocionales generados con Qwen3-TTS mezclados con los datos regulares: 20.000 pasos para el modelo acústico y 12.000 pasos GAN junto con el vocoder. Cada emoción se implementa como un pequeño offset aprendido sobre las características de texto y de frame, escalado por el parámetro strength, que modifica timing, tono, sonoridad y energía sin alterar directamente el timbre. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de voz en alemán a partir de texto con 74 voces predefinidas.
- Control de emociones: neutral, angry, happy y sad, con intensidad ajustable mediante el parámetro strength.
- Ejecución en CPU: aproximadamente 15 veces tiempo real en un solo hilo de CPU, según el autor.
- Exportación a ONNX, incluido un vocoder ONNX de 7,83 MB.
- Módulo G2P alemán nativo (dizione, Apache-2.0) empaquetado, sin dependencia de espeak-ng.
- Mejoras de limpieza de salida activadas por defecto: voiced_vowels=True (evita caídas de vocales a creak) y fade-out de 10 ms para eliminar clics finales.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Sistemas embebidos y dispositivos sin GPU: el modelo puede sintetizar voz alemana en un único hilo de CPU a ~15× tiempo real, lo que permite integrarlo en Raspberry Pi, routers, electrodomésticos o paneles industriales con recursos muy limitados.
- Aplicaciones de escritorio y asistentes locales: al caber en 0,3 GB de repositorio y ejecutarse en CPU, es viable empaquetarlo dentro de aplicaciones offline que necesiten retroalimentación por voz en alemán sin conexión a la nube.
- Atención al cliente con respuestas habladas: las 74 voces permiten asignar timbres distintos a diferentes flujos o departamentos, y el control de emociones (happy, sad, angry) permite ajustar el tono de las respuestas según el contexto de la conversación.
- Accesibilidad y lectura de texto: conversión de notificaciones, correos o contenidos web a audio en alemán para usuarios con discapacidad visual, aprovechando la baja latencia en CPU para lectura casi instantánea.
- Generación de locuciones para vídeo y contenidos: producción de narraciones en alemán con voces como s01 (news anchor) para prototipado rápido o vídeos internos, con la ventaja de licencia CC-BY-4.0 y sin coste por carácter.
- Pruebas y doblaje de videojuegos o aplicaciones: síntesis de líneas de diálogo con variación emocional para prototipos, donde la calidad no requiere voces de estudio pero sí coherencia de hablante entre frases.
- Sistemas de megafonía o anuncios automatizados: integración en pipelines que generan avisos dinámicos en alemán (transportes, comercios, fábricas) con requisitos mínimos de hardware.

## Benchmarks y rendimiento

El autor publica métricas de evaluación subjetiva y objetiva en la model card (medidas sobre 24 voces × 3 frases no vistas por emoción, con strength 1.0):

| Métrica | Neutral | Angry | Happy | Sad |
|---|---:|---:|---:|---:|
| UTMOS | 4,41 | 4,33 | 4,43 | 4,26 |
| Similitud de voz (ECAPA) | 106 % | 83 % | 92 % | 96 % |
| Tasa de error de caracteres (Whisper) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

Además, la model card reporta para v0.3.1, sobre 353 clips y 72 voces, una similitud de hablante de 0,776 (frente a 0,764 en v0.3), UTMOS de 4,303 (frente a 4,254) y WER de 3,08 % (frente a 3,14 %). La versión v0.3 reporta UTMOS medio de 4,403 y v0.3.1 de 4,437; v0.2 reporta WER de 5,50 % (8,20 % en términos técnicos). El autor advierte que UTMOS forma parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, con 6,84 M de parámetros el modelo ocupa del orden de decenas de MB en pesos, aunque no se publican cifras exactas de memoria de inferencia.
- GPU recomendadas: no se especifican; el diseño está optimizado para CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) sería sobrada, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: sí, con enorme margen, dado el tamano del modelo; no obstante, el caso de uso principal es CPU.
- Opciones de despliegue: PyTorch (librería pytorch), ONNX Runtime (vocoder ONNX incluido) y Hugging Face Spaces (el autor proporciona un Space de demostración). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: aproximadamente 15× tiempo real en un único hilo de CPU según el autor; el resto de cifras no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kartoffel-TinyVoca v0.3.3 | 6,84 M | Alemán (de); TTS | CC-BY-4.0 | Hugging Face, Space, ONNX |
| v0.3.1 / v0.3 (mismo modelo, revisiones) | 6,84 M | Alemán (de); TTS | CC-BY-4.0 | ramas/tags en el Hub |
| Otros modelos TTS ligeros (p. ej. Piper, VITS) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento o especificaciones de modelos comparables de terceros, por lo que la comparativa se limita a las revisiones del propio modelo.

## Limitaciones y advertencias

- Solo soporta alemán; no hay evidencia de capacidades multilingües.
- Las voces agudas pueden sonar ligeramente ásperas o robóticas con emociones fuertes (por ejemplo, f01 happy o f29 sad), según el autor.
- Por encima de strength 1.0 la voz se aleja del hablante original.
- El control emocional modifica timing, tono, sonoridad y energía, no el timbre; no equivale a un cambio real de estilo vocal.
- UTMOS forma parte del objetivo de entrenamiento, por lo que las métricas pueden estar sesgadas al alza y deben tomarse con cautela.
- El conjunto de entrenamiento incluye una proporción significativa de datos sintéticos (483.000 clips adicionales en v0.3.1 y 3.204 clips emocionales generados con Qwen3-TTS en v0.3.3), lo que puede introducir artefactos propios del modelo generador.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar al autor y la licencia; no hay cláusulas adicionales documentadas.
- No se documentan sesgos específicos ni tasas de alucinación, aunque en TTS el riesgo se manifiesta como errores de pronunciación o prosodia, no como contenido inventado.
- Al ser un modelo pequeño (6,84 M), la calidad puede degradarse en textos largos, extranjerismos o estructuras gramaticales complejas no representadas en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca
- Space de demostración: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Repositorio del modelo (variante Nano referenciada en la model card): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Rama v0.3.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.2
- Rama v0.3.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.1
- Rama v0.3: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3
- Rama v0.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.2
- Rama v0.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.1
- Ejemplos de audio (emociones): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_angry_m10.wav, https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_happy_f01.wav, https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_sad_f29.wav
- Referencias técnicas citadas en la model card: StyleTTS 2, SLM-TTS, DiffRO, BigVGAN-v2, APNet2, dizione (G2P alemán, Apache-2.0), WavLM-base-plus (microsoft/wavlm-base-plus)
