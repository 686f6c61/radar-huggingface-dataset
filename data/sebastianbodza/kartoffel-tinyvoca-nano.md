# SebastianBodza/Kartoffel-TinyVoca-Nano

## Resumen

Kartoffel-TinyVoca-Nano es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado para funcionar en CPU con un consumo de recursos mínimo. Con 6,8 millones de parámetros (25,97 MB en pesos) y una arquitectura no autorregresiva basada en NSF-iSTFTNet, el modelo genera audio a aproximadamente 15,7 veces el tiempo real en un solo hilo de CPU. La versión v0.3.1, publicada en diciembre de 2026, incorpora 483.000 clips sintéticos adicionales de alemán respecto a v0.3 y entrena también el codificador de texto, el predictor de duración y los embeddings de hablante.

El modelo soporta 74 voces distintas y alcanza un UTMOS medio de 4,437 en la evaluación de 353 clips sobre 72 voces, con una tasa de error de palabra (WER) del 3,08 %. Su relevancia radica en ofrecer TTS alemán de calidad aceptable sin dependencia de la nube, sin GPU y sin el motor `espeak-ng` en tiempo de ejecución, gracias a un G2P alemán nativo (`dizione`, licencia Apache-2.0) y un vocoder ONNX de 7,83 MB incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS no autorregresiva con NSF-iSTFTNet (vocoder neuronal) y supervisión perceptual WavLM-base-plus |
| Parametros totales | 6.799.144 (6,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; ventana de prosodia de 128 frames, 1,37 s) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; vocoder ONNX de 7,83 MB) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo es un sistema TTS no autorregresivo que combina un codificador de texto, un predictor de duración, embeddings de hablante (74 voces) y un vocoder NSF-iSTFTNet. La versión v0.3 introdujo supervisión perceptual y de timbre mediante `microsoft/wavlm-base-plus` congelado, con coincidencia de características en las capas 2, 4, 6, 8, 10 y 12 y consistencia coseno de timbre en las capas 3 y 6, siguiendo enfoques de StyleTTS 2 y SLM-TTS. También se entrenó con recortes de frases multi-palabra 2,7 veces más largos (128 frames, 1,37 s) y un 50 % de prosodia de voz suave predicha para reducir el sesgo de exposición entre entrenamiento y prueba.

El entrenamiento de v0.3.1 añadió 483.000 clips sintéticos de alemán al conjunto de v0.3. Primero se ajustaron durante 20.000 pasos el codificador de texto, el predictor de duración y los embeddings de hablante; después se aplicó la receta GAN de v0.3 durante 35.000 pasos. La optimización incluye DiffRO con anclaje perceptual (45× BigVGAN-v2 Multi-Scale Mel, 12× WavLM perceptual, 8× timbre de hablante), discriminadores MPD y Complex-STFT, y pérdida de fase anti-wrapping (APNet2). El G2P alemán `dizione` (Apache-2.0) y el vocoder ONNX están incluidos en el repositorio, eliminando la dependencia de `espeak-ng`.

## Capacidades

- Síntesis de voz en alemán con 74 voces distintas (masculinas, femeninas, narrador, presentador de noticias, etc.).
- Generación de audio no autorregresiva con latencia baja y alto rendimiento en CPU (aproximadamente 15,7× tiempo real en un hilo).
- Soporte de texto en alemán moderno, incluyendo anglicismos y términos técnicos (v0.2 añadió 5.415 enunciados de tecnología y anglicismos).
- G2P alemán nativo integrado (`dizione`), sin dependencia de `espeak-ng`.
- Vocoder ONNX incluido para despliegue ligero.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Asistentes de voz locales en dispositivos embebidos: el modelo cabe en 26 MB y funciona en CPU, por lo que puede integrarse en Raspberry Pi, routers o electrodomésticos para leer avisos en alemán sin conexión a la nube.
- Lectura de noticias y boletines: las voces de tipo presentador (`s01`) y narrador (`m07`) permiten generar resúmenes hablados de titulares o artículos con prosodia adecuada para contenido informativo.
- Audiolibros y narración de contenidos: la voz cálida de narradora (`f29`) y las voces masculinas permiten convertir texto largo en audio para podcasts o ficción, con la ventaja de generar a 15× tiempo real en CPU.
- Accesibilidad y lectura de pantalla: integración en lectores de pantalla o aplicaciones de accesibilidad para usuarios germanoparlantes, con 74 voces para personalizar el timbre.
- Atención al cliente telefónica o IVR: generación de respuestas habladas en alemán en sistemas de telefonía con recursos limitados, donde no hay GPU disponible.
- Prototipado y pruebas de UX: generación rápida de muestras de voz para maquetas de aplicaciones, vídeos explicativos o pruebas de usabilidad sin coste de API externa.
- Sistemas de megafonía y avisos en transporte o comercio: anuncios pregrabados dinámicamente en alemán para estaciones, aeropuertos o tiendas, ejecutados en hardware de bajo coste.

## Benchmarks y rendimiento

| Metrica | v0.3.1 | v0.3 | v0.2 | v0.1 | Baseline |
|---|---|---|---|---|---|
| UTMOS medio | 4,437 | 4,403 | No disponible | No disponible | 3,602 |
| UTMOS (353 clips, 72 voces) | 4,303 | 4,254 | No disponible | No disponible | No disponible |
| Similitud de hablante | 0,776 | 0,764 | No disponible | No disponible | No disponible |
| WER | 3,08 % | 3,14 % | 5,50 % | No disponible | No disponible |
| WER en términos técnicos | No disponible | No disponible | 8,20 % | No disponible | No disponible |
| Velocidad | ~15,7× tiempo real (1 hilo CPU) | ~15× tiempo real (1 hilo CPU) | No disponible | No disponible | No disponible |

Nota: el UTMOS forma parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela según el propio autor. En una prueba informal a ciegas, la diferencia entre v0.3 y v0.3.1 fue sutil.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo pesa 25,97 MB en pesos y el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. Puede ejecutarse en cualquier GPU, pero no es necesario.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU de un solo núcleo.
- Opciones de despliegue: PyTorch, ONNX Runtime (vocoder ONNX incluido), integración en aplicaciones Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a TTS).
- Latencia y throughput estimados: aproximadamente 15,7 veces el tiempo real en un hilo de CPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-Nano v0.3.1 | 6,8 M | No aplica (TTS) | Alemán | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-Small (v0.4–v0.6) | 13 M | No aplica (TTS) | Alemán | No disponible en la información | Hugging Face (mismo autor) |
| Otros modelos TTS alemanes (p. ej. Piper, Coqui) | No disponible en la información | No aplica | Alemán | No disponible en la información | No disponible en la información |

No se dispone de datos comparativos con otros modelos TTS alemanes en la información proporcionada. El hermano mayor del mismo autor, Kartoffel-TinyVoca-Small, ofrece 13 M de parámetros y emociones, pero no se detallan sus métricas en esta ficha.

## Limitaciones y advertencias

- Modelo exclusivamente en alemán; no soporta otros idiomas.
- El UTMOS está incluido en el objetivo de entrenamiento, por lo que las métricas de calidad pueden estar sesgadas al alza.
- La evaluación de calidad se basa en 353 clips de 72 voces; no hay evaluación exhaustiva en dominios externos.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede haber errores de pronunciación en palabras fuera del dominio de entrenamiento (anglicismos, nombres propios, siglas).
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia.
- El modelo está entrenado con datos sintéticos en gran parte (483.000 clips adicionales sintéticos en v0.3.1), lo que puede limitar la naturalidad frente a grabaciones humanas reales.
- No se han publicado datos sobre sesgos de género, acento o edad en las voces.
- La ventana de prosodia es de 128 frames (1,37 s), lo que puede afectar a la coherencia prosódica en frases muy largas.
- No se recomienda para aplicaciones que requieran clonación de voz zero-shot ni control emocional fino (eso corresponde al modelo Small).

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Space de demostración: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Modelo hermano (Small): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Rama v0.3: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3
- Rama v0.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.2
- Rama v0.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.1
- Rama baseline: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/baseline
- Ejemplos de audio: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/m10_male_deep.wav (y otros en la carpeta examples/)
