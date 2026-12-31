# SebastianBodza/Kartoffel-TinyVoca

## Resumen

Kartoffel-TinyVoca (Nano v0.3.4) es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por Sebastian Bodza, pensado para inferencia en CPU sin GPU. Con 6,95 millones de parámetros, es el miembro intermedio de la familia Kartoffel-TinyVoca, que también incluye las variantes Small (13,06 M) y Piko (1,92 M), todas con el mismo frontend de pronunciación alemana y los mismos nombres de voz.

El modelo resuelve el problema de generar voz alemana natural, rápida y ligera en entornos sin aceleración hardware: según la model card alcanza unas 14× veces tiempo real en un único hilo de CPU para 5 segundos de audio. La versión v0.3.4 añade control de emociones (neutral, angry, happy, sad) con intensidad ajustable, 74 voces y un vocoder NSF-ISTFTNet entrenado con más clips emocionales.

Es relevante ahora porque demuestra que un TTS con control emocional y calidad razonable cabe en menos de 7 M de parámetros y 0,4 GB de repositorio, con pesos en PyTorch, ONNX y safetensors y licencia CC-BY-4.0, lo que facilita su integración en aplicaciones locales, dispositivos embebidos y pipelines sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con modelo acústico y vocoder NSF-ISTFTNet; integra WavLM en el etiquetado de tags |
| Parametros totales | 6.975.138 (6,95 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto; la model card recomienda dividir textos largos en frases) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, ONNX y safetensors; no se documentan cuantizaciones concretas) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch, ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico que convierte texto en features de frame con un vocoder NSF-ISTFTNet que genera la forma de onda. El control emocional se implementa como un offset aprendido sobre las features de texto y de frame, escalado por el parámetro `strength`; afecta a timing, pitch, voicing y energía, no directamente al timbre, y la emoción `neutral` no añade offset. Los tags de la ficha mencionan también WavLM, empleado en el proceso de etiquetado o procesamiento de audio relacionado con emociones.

El entrenamiento de v0.3.4 se realizó sobre 1.687 horas de voz alemana sintética generada por modelos TTS más grandes, más 20.650 clips emocionales adicionales de Qwen3-TTS. La versión v0.3.3, base de la actual, se afinó desde v0.3.1 sobre 3.204 clips emocionales de Qwen3-TTS mezclados con los datos regulares: 20.000 pasos para el modelo acústico y después 12.000 pasos GAN junto al vocoder. En v0.3.4 las emociones se entrenaron también con la dispersión de los clips (no solo la distancia media) y con un pequeño crítico de validación, lo que según la model card mejora ritmo, pitch y sonoridad. El vocoder recibe todos los armónicos del pitch y este alcanza hasta 900 Hz (antes 600 Hz). No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de voz en alemán a partir de texto, con 74 voces identificadas por nombre (por ejemplo `m10`, `f01`, `s23`).
- Control de emociones: neutral, angry, happy y sad, con intensidad ajustable mediante `strength` (por encima de 1.0 la voz se aleja del hablante original, según la model card).
- Variación de lectura mediante `seed`, que modifica ligeramente ritmo y pitch.
- Inferencia en CPU sin GPU, con un rendimiento declarado de aproximadamente 13,9× tiempo real en un hilo de CPU para 5 segundos de audio.
- Opciones de limpieza de salida activadas por defecto: `voiced_vowels=True` evita caídas de vocales a creak y un fade-out de 10 ms elimina el clic final.
- Exportación a ONNX con entradas y salidas estables respecto a v0.3.3.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Audiolibros y lectura de documentos en alemán: el modelo sintetiza texto con 74 voces y emociones, útil para narrar artículos o capítulos largos divididos en frases; su velocidad en CPU permite procesar en un portátil sin GPU.
- Integración en aplicaciones locales o de escritorio: el paquete pesa 0,4 GB y funciona en un hilo de CPU, por lo que encaja en apps de escritorio alemanas que necesitan anunciar avisos o leer notificaciones sin depender de la nube.
- Dispositivos embebidos y sistemas sin GPU: con 6,95 M de parámetros y exportación ONNX, es candidato para Raspberry Pi o mini-PC que generan prompts de voz en tiempo casi real (~14× tiempo real).
- Asistentes de voz y automatización del hogar en alemán: las frases cortas de confirmación o estado se generan localmente con baja latencia y sin conexión.
- Pruebas y desarrollo de interfaces de voz con expresividad: el control de emociones y `strength` permite generar clips de prueba con distintos tonos (enfado, alegría, tristeza) para evaluar UX conversacional.
- Generación de contenido sintético y prototipado de datos: al estar entrenado con voz sintética y licencia CC-BY-4.0, puede usarse para crear clips de demostración o aumentación de datos en proyectos de investigación, respetando la atribución.
- Accesibilidad y locución de interfaces: lectura de textos de pantalla en alemán con voces diversas y cambio de ritmo mediante `seed` para evitar monotía en locuciones repetitivas.

## Benchmarks y rendimiento

La model card no publica comparativas frente a modelos externos, pero sí métricas internas de v0.3.4 frente a v0.3.3 y por emoción.

| Métrica | v0.3.3 | v0.3.4 |
|---|---:|---:|
| Distancia a los clips de referencia, 480 clips mixtos ↓ | 100 % | 97,2 % |
| Igual, 153 clips emocionales ↓ | 100 % | 94,2 % |
| Igual, 75 clips emocionales de voces agudas ↓ | 100 % | 87,1 % |
| Intensidad de la emoción (media de Qwen3-TTS = 1) ↑ | 0,74 | 0,85 |
| Distancia de ritmo, pitch y sonoridad a clips emocionales ↓ | 0,63 | 0,49 |
| Palabras erróneas, 168 frases (Whisper) ↓ | 2,7 % | 2,6 % |
| Similitud de voz (ECAPA) ↑ | 0,921 | 0,929 |
| UTMOS ↑ | 4,33 | 3,71 |
| Parámetros | 6,84 M | 6,95 M |
| Velocidad, 1 hilo de CPU, 5 s de audio | 14,6× | 13,9× |

Por emoción (24 voces × 3 frases no vistas, strength 1.0, v0.3.3):

| Métrica | Neutral | Angry | Happy | Sad |
|---|---:|---:|---:|---:|
| UTMOS | 4,41 | 4,33 | 4,43 | 4,26 |
| Similitud de voz | 106 % | 83 % | 92 % | 96 % |
| Tasa de error de caracteres (Whisper) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

La model card advierte que UTMOS forma parte del objetivo de entrenamiento de v0.3.3, por lo que debe interpretarse con cautela; los clips de referencia obtienen 3,51.

## Requisitos de hardware

- Inferencia en CPU: el caso principal del modelo; aproximadamente 13,9× tiempo real en un único hilo de CPU para 5 segundos de audio.
- VRAM estimada: no disponible; con 6,95 M de parámetros y formato ONNX/PyTorch, el modelo está diseñado para ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 4090) sería sobrada para este tamaño, aunque no hay datos publicados de rendimiento en GPU.
- Cabe en GPU consumer y en dispositivos sin GPU: sí, por tamaño (repo de 0,4 GB) y por el enfoque explícito `cpu-tts`.
- Opciones de despliegue: PyTorch y ONNX; existe un Space de Hugging Face para pruebas. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: ~14× tiempo real en 1 hilo de CPU; los textos largos ralentizan ligeramente el modelo, por lo que se recomienda dividirlos en frases.

## Comparativa con modelos similares

| Modelo | Versión | Parámetros | Emociones | Velocidad (1 hilo CPU) | Licencia |
|---|---|---:|---:|---:|---|
| Kartoffel-TinyVoca Small | v0.6 | 13,06 M | 8 | ~14× | no disponible en la información |
| Kartoffel-TinyVoca Nano (este) | v0.3.4 | 6,95 M | 4 | ~14× | CC-BY-4.0 |
| Kartoffel-TinyVoca Piko | v0.1 | 1,92 M | 4 | ~26× | no disponible en la información |

Las tres variantes comparten frontend de pronunciación alemana y nombres de voz. No se dispone de comparativas con modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las voces agudas pueden sonar ligeramente rasposas con emociones fuertes (por ejemplo, `s23` con emoción angry).
- Por encima de `strength` 1.0 la voz se aleja del hablante original.
- Los textos largos ralentizan el modelo; se recomienda dividirlos en frases.
- Solo soporta alemán; no hay soporte multilingüe documentado.
- UTMOS en v0.3.4 (3,71) es inferior a v0.3.3 (4,33) porque esta última se entrenó para subirlo; las métricas de emoción se basan en distancias a clips de referencia y en una prueba de escucha de una sola persona, según la propia model card.
- UTMOS de v0.3.3 forma parte del objetivo de entrenamiento y puede estar sesgado al alza.
- La similitud de voz cae con emociones fuertes (83 % en angry frente a 106 % en neutral, con la escala ECAPA descrita por el autor).
- Riesgo de alucinación o errores de pronunciación: la tasa de palabras erróneas medida con Whisper es del 2,6 % en 168 frases; no se documentan sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se documentan restricciones adicionales.
- El entrenamiento se basa en voz sintética generada por otros modelos (incluido Qwen3-TTS); conviene revisar las condiciones de uso de esos datos si el despliegue es comercial.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca
- Space de demostración: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Variante Small: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Variante Piko: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko
