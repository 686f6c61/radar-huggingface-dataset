# SebastianBodza/Kartoffel-TinyVoca

## Resumen

Kartoffel-TinyVoca-Nano v0.3.2 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado para funcionar en CPU con un consumo mínimo de recursos. Con 6,84 millones de parámetros totales, es un modelo ultraligero que prioriza la eficiencia computacional sobre la calidad máxima, logrando una velocidad aproximada de 15 veces en tiempo real en un solo hilo de CPU.

La versión v0.3.2 introduce control de emociones (neutral, angry, happy, sad) mediante pequeños offsets aprendidos de aproximadamente 41.000 parámetros adicionales sobre las características de texto, frame y decoder. El modelo emplea una arquitectura NSF-iSTFTNet con un vocoder ONNX integrado de 7,83 MB y un sistema G2P alemán nativo (dizione, Apache-2.0) que elimina la dependencia de espeak-ng en tiempo de ejecución.

El modelo está orientado a aplicaciones donde los recursos son limitados: dispositivos embebidos, sistemas de atención al cliente en CPU, generación de audio en tiempo real sin GPU y prototipado rápido de aplicaciones de voz en alemán. Su licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NSF-iSTFTNet (text-to-speech) con encoder de texto, predictor de duración, decoder y vocoder ONNX |
| Parámetros totales | 6.840.488 (aproximadamente 6,8M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | No disponible (pesos en safetensors y ONNX; el vocoder ONNX ocupa 7,83 MB) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura NSF-iSTFTNet (Neural Source-Filter iSTFTNet), un tipo de red generativa para síntesis de voz que combina un modelo de fuente neural con un vocoder basado en iSTFT. El pipeline incluye un encoder de texto, un predictor de duración, un decoder acústico y un vocoder ONNX integrado. La versión v0.3 introdujo supervisión perceptual y de timbre de hablante mediante WavLM-base-plus congelado (capas 2, 4, 6, 8, 10 y 12 para coincidencia de características, y capas 3 y 6 para consistencia de timbre), entrenamiento con contexto largo de 128 frames (1,37 segundos) con prosodia predicha, optimización diferenciable de SpeechMOS anclada (DiffRO) con discriminadores MPD/Complex-STFT y pérdida anti-wrapping de fase (APNet2).

El entrenamiento de v0.3.1 añadió 483.000 clips sintéticos en alemán sobre el conjunto de v0.3, y por primera vez se ajustaron el encoder de texto, el predictor de duración y los embeddings de hablante (20.000 pasos), seguido de 35.000 pasos con la receta GAN de v0.3. La versión v0.3.2 se obtuvo con 8.000 pasos de fine-tuning adicionales sobre v0.3.1 usando 3.204 clips emocionales generados con Qwen3-TTS, mezclados con los datos de entrenamiento regulares. El vocoder no se modificó en v0.3.2. El modelo soporta 74 voces diferentes.

## Capacidades

- Síntesis de voz en alemán con 74 voces distintas (masculinas y femeninas, incluyendo estilos como "Deep Male · Tech", "Clear Female · Tech" y "News Anchor").
- Control de emociones: neutral, angry, happy y sad, con intensidad ajustable mediante el parámetro `strength`.
- Generación de audio en tiempo real en CPU (aproximadamente 15 veces en tiempo real en un solo hilo).
- G2P alemán nativo integrado (dizione, Apache-2.0), sin dependencia de espeak-ng.
- Vocoder ONNX integrado de 7,83 MB para despliegue ligero.
- Soporte de inferencia en PyTorch y exportación a ONNX.
- No soporta tool calling, agentes, visión ni audio de entrada (es un modelo TTS puro).
- Capacidades multilingües: únicamente alemán.

## Casos de uso

- Atención al cliente automatizada en alemán: el modelo puede generar respuestas de voz en tiempo real en servidores sin GPU, gestionando conversaciones multi-turno con latencia mínima gracias a su velocidad de 15x en tiempo real en CPU.
- Sistemas embebidos y dispositivos IoT: con 6,8M de parámetros y un vocoder ONNX de 7,83 MB, cabe en dispositivos con memoria limitada (Raspberry Pi, routers, altavoces inteligentes) donde no hay GPU disponible.
- Generación de audiolibros y contenido educativo en alemán: las 74 voces permiten asignar voces distintas a personajes o secciones, y el control emocional añade expresividad a la narración.
- Anuncios y avisos en transporte público o comercios: el modelo puede generar locuciones dinámicas en tiempo real en CPU, con control de emoción para adaptar el tono (urgente, informativo, amable).
- Prototipado rápido de aplicaciones de voz: los desarrolladores pueden integrar TTS alemán en prototipos sin infraestructura GPU, usando PyTorch o ONNX Runtime en cualquier máquina.
- Accesibilidad: lectura de texto en voz alta para personas con discapacidad visual en aplicaciones de escritorio o móviles, con funcionamiento offline en CPU.
- Generación de voces para videojuegos indie: 74 voces y control emocional permiten crear diálogos de personajes sin contratar actores de voz, con licencia CC-BY-4.0 que permite uso comercial con atribución.

## Benchmarks y rendimiento

| Métrica | v0.3.2 | v0.3.1 | v0.3 |
|---|---|---|---|
| UTMOS (neutral, 72 frases) | 4,295 | 4,367 | 4,403 |
| UTMOS promedio | No disponible | 4,437 | 4,403 |
| Similitud de hablante (ECAPA, 353 clips, 72 voces) | No disponible | 0,776 | 0,764 |
| WER (word error rate) | No disponible | 3,08% | 3,14% |
| Similitud de voz con emoción (strength 1.0) | Neutral 110%, angry 75%, happy 92%, sad 93% | No aplica | No aplica |
| Whisper CER (character error rate) con emociones | 0,0% en las cuatro emociones | No aplica | No aplica |

Nota: el autor advierte que UTMOS forma parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela. La similitud de voz se mide con ECAPA en 24 voces × 3 frases no vistas (0% = otra voz del mismo sexo, 100% = clon neutral de la misma voz).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (el modelo completo pesa aproximadamente 0,2 GB en el repositorio; el vocoder ONNX ocupa 7,83 MB).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer y en CPU de gama baja (aproximadamente 15x tiempo real en un solo hilo de CPU).
- Opciones de despliegue: PyTorch (biblioteca `pytorch`), ONNX Runtime (vocoder ONNX integrado), Hugging Face Spaces (demo disponible).
- Latencia y throughput estimados: aproximadamente 15 veces en tiempo real en un solo hilo de CPU; el throughput exacto en GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-Nano v0.3.2 | 6,8M | No aplica (TTS) | Alemán | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-Small (v0.4–v0.6) | 13M | No aplica (TTS) | Alemán | No disponible en la información | Hugging Face |
| Kartoffel-TinyVoca baseline | 4,56M | No aplica (TTS) | Alemán | No disponible en la información | Hugging Face (rama baseline) |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. El autor menciona que el modelo baseline (4,56M) obtenía un UTMOS bajo de 3,602, frente a los 4,295–4,437 de las versiones v0.3.x.

## Limitaciones y advertencias

- El habla emocional puede sonar ligeramente metálica, especialmente en el caso de la emoción "angry".
- Con `strength` superior a 1,0, la voz se aleja del hablante original.
- El habla neutral de v0.3.2 puntúa ligeramente peor que v0.3.1 (UTMOS 4,295 frente a 4,367 en 72 frases); para habla neutral se recomienda usar `revision="v0.3.1"`.
- El modelo solo soporta alemán; no hay capacidades multilingües.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la calidad de la síntesis puede degradarse con textos fuera de dominio o con estructuras gramaticales complejas.
- La similitud de voz con emociones a strength 1.0 cae al 75% en el caso de "angry", lo que puede afectar a la consistencia del hablante en aplicaciones que requieran identidad de voz estable.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero requiere citar al autor y la licencia.
- El autor advierte que UTMOS forma parte del objetivo de entrenamiento, por lo que las métricas de calidad perceptual deben interpretarse con cautela.
- No se han publicado datos sobre sesgos del modelo en la información disponible.
- El modelo está diseñado para TTS; no soporta tool calling, agentes, visión ni otras capacidades de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca
- Rama v0.3.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.1
- Rama v0.3: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3
- Rama v0.2: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.2
- Rama v0.1: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.1
- Rama baseline: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/baseline
- Modelo hermano (Small, 13M): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Imagen del modelo: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/kartoffel.webp
- Ejemplos de audio (emoción angry): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_angry_m10.wav
- Ejemplos de audio (emoción happy): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_happy_f01.wav
- Ejemplos de audio (emoción sad): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_sad_f29.wav
