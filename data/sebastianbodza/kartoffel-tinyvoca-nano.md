# SebastianBodza/Kartoffel-TinyVoca-Nano

## Resumen

Kartoffel-TinyVoca-Nano es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, con tan solo 6,95 millones de parámetros y capacidad para generar audio a aproximadamente 14 veces el tiempo real en un único hilo de CPU, sin necesidad de GPU. Modelo orientado a dispositivos sin aceleración gráfica (CPU), como dispositivos embebidos, Raspberry Pi o servidores con recursos limitados.

Forma parte de la familia Kartoffel-TinyVoca (Small, Nano y Piko), todos con el mismo frontend de pronunciación alemán y los mismos nombres de voz. El modelo ofrece 74 voces distintas con control de emociones (neutral, angry, happy, sad) con intensidad ajustable, e incluye un vocoder NSF-ISTFTNet integrado. La versión actual, v0.3.4, fue entrenada con 1.687 horas de habla alemana sintética y 20.650 clips emocionales adicionales generados por Qwen3-TTS.

La relevancia de este modelo radica en su eficiencia extrema: con menos de 7 millones de parámetros, ofrece una calidad de voz competitiva, soporte multilingüe (únicamente alemán) y una velocidad de inferencia mucho mayor que modelos TTS tradicionales, lo que lo hace adecuado para aplicaciones en tiempo real en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS (NSF-ISTFTNet para vocoder + frontend de pronunciación alemán) |
| Parámetros totales | 6.975.138 (~6,95 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch, ONNX, safetensors |
| Velocidad de inferencia | ~14× en tiempo real (1 hilo de CPU) |
| Voces disponibles | 74 |
| Emociones | neutral, angry, happy, sad (intensidad ajustable) |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 1.633 |
| Likes | 29 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de text-to-speech compuesta por un modelo acústico (que convierte texto en características acústicas) y un vocoder NSF-ISTFTNet (que convierte las características acústicas en forma de onda de audio). El frente de pronóstico (pronunciation frontend) del alemán está integrado en el modelo. El control de emociones funciona mediante offsets aprendidos sobre las características de texto y frame, escalados por el parámetro `strength`. La emoción modifican el ritmo, el tono, la sonoridad y la energía, pero no el timbre directamente.

El entrenamiento incluye 1.687 horas de habla alemana sintética (generada por modelos TTS más grandes) y 20.650 clips emocionales adicionales de Qwen3-TTS. La versión v0.3.4 se afinó sobre v0.3.1 y v0.3.3: 20.000 pasos para el modelo acústico y 12.000 pasos de GAN junto con el vocoder. Se incorpora un pequeño "critic" que valida la dispersión de los clips emocionales durante el desarrollo. El vocoder recibe todos los armónicos del tono, con un rango de tono ampliado hasta 900 Hz (antes 600 Hz).

## Capacidades

- Generación de voz en alemán a partir de texto.
- 74 voces distintas con diferentes características (masculinas, femeninas, de noticias, etc.).
- Control de emociones: neutral, angry, happy, sad, con intensidad ajustable mediante el parámetro `strength`.
- Eficiencia en CPU: ~14× en tiempo real en un único hilo de CPU.
- Cambio de semilla (`seed`) para variar ritmo y tono ligeramente.
- Voiced vowels (evita creaky voice) activado por defecto.
- Fade-out de 10 ms para eliminar clics al final.
- Soporte de ONNX para despliegue en producción.
- No incluye tool calling, agentes, visión, audio de entrada ni capacidades multilingües más allá del alemán.

## Casos de uso

- **Subtitulado y locución automatizada para vídeo**: el modelo puede generar narración en alemán en tiempo real sin GPU, útil para renderizar locuciones en plataformas de edición sobre CPU.
- **Atención al cliente telefónica**: con 74 voces y control emocional, el modelo puede producir respuestas habladas con tonalidad neutra o empática en sistemas IVR que corren en servidores sin GPU.
- **Asistentes de voz en dispositivos embebidos**: por su pequeño tamaño (0,4 GB de repo, 6,95 M de parámetros) y velocidad en CPU, puede integrarse en Raspberry Pi o dispositivos IoT para leer notificaciones o estados en alemán.
- **Accesibilidad**: lectura de textos en voz alta para personas con discapacidad visual en aplicaciones de escritorio o móvil, con cambio de voz y emoción según el contexto.
- **Generación de contenido educativo**: creación de audios con diferentes personajes y emociones para cursos de alemán o material didáctico.
- **Prototipado rápido de interfaces de voz**: los desarrolladores pueden probar respuestas de voz con emociones sin necesidad de infraestructura GPU, acelerando el ciclo de desarrollo.
- **Locución de noticias y podcasts sintéticos**: la voz `s01` (News Anchor) y otras voces permiten generar boletines informativos con ritmo adecuado y control de emociones.

## Benchmarks y rendimiento

Los datos comparativos de v0.3.3 frente a v0.3.4 sobre clips no vistos:

| Métrica | v0.3.3 | v0.3.4 |
|---|---:|---:|
| Distancia a los clips de referencia, 480 clips mixtos (↓) | 100 % | 97,2 % |
| Igual, 153 clips emocionales (↓) | 100 % | 94,2 % |
| Igual, 75 clips emocionales de voces agudas (↓) | 100 % | 87,1 % |
| Fuerza de la emoción (media de clip Qwen3-TTS = 1) (↑) | 0,74 | 0,85 |
| Distancia de ritmo, tono y sonoridad a clips emocionales (↓) | 0,63 | 0,49 |
| Palabras incorrectas, 168 frases (Whisper) (↓) | 2,7 % | 2,6 % |
| Similitud de voz (ECAPA) (↑) | 0,921 | 0,929 |
| UTMOS (↑) | 4,33 | 3,71 |
| Parámetros | 6,84 M | 6,95 M |
| Velocidad, 1 hilo CPU, 5 s de audio | 14,6× | 13,9× |

Resultados por emoción (v0.3.3, 24 voces × 3 frases no vistas por emoción, strength 1,0):

| Métrica | Neutral | Angry | Happy | Sad |
|---|---:|---:|---:|---:|
| UTMOS | 4,41 | 4,33 | 4,43 | 4,26 |
| Similitud de voz | 106 % | 83 % | 92 % | 96 % |
| Tasa de error de carácter (Whisper) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

Nota: el UTMOS de v0.3.4 es inferior porque v0.3.3 se entrenó para aumentarlo y v0.3.4 no. Los clips de referencia obtienen 3,51. El UTMOS forma parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela.

## Requisitos de hardware

- **VRAM estimada**: no aplica, el modelo está diseñado para CPU. No requiere GPU.
- **GPU recomendadas**: no necesarias. Funciona en CPU con un solo hilo.
- **Cabe en consumer GPU**: sí, pero no es necesario; está optimizado para CPU.
- **Opciones de despliegue**: PyTorch, ONNX Runtime, y presumiblemente llama.cpp no aplica (no es un LLM). Se puede usar en Hugging Face Spaces (hay Space oficial).
- **Latencia y throughput**: ~14× en tiempo real en un hilo de CPU para 5 segundos de audio (velocidad 13,9× en v0.3.4). En textos largos, la velocidad se reduce ligeramente; se recomienda dividir en frases.
- **Memoria**: el repositorio ocupa 0,4 GB; el modelo en sí es muy ligero (6,95 M de parámetros).

## Comparativa con modelos similares

| Modelo | Parámetros | Emociones | Velocidad (1 CPU hilo) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kartoffel-TinyVoca-Nano (v0.3.4) | 6,95 M | 4 | ~14× | CC-BY-4.0 | HF (este modelo) |
| Kartoffel-TinyVoca-Small (v0.6) | 13,06 M | 8 | ~14× | CC-BY-4.0 | HF (SebastianBodza/Kartoffel-TinyVoca-Small) |
| Kartoffel-TinyVoca-Piko (v0.1) | 1,92 M | 4 | ~26× | CC-BY-4.0 | HF (SebastianBodza/Kartoffel-TinyVoca-Piko) |
| Qwen3-TTS (usado para datos) | no disponible | no disponible | no disponible | no disponible | no disponible |

La familia Kartoffel-TinyVoca es un conjunto de modelos propios del mismo autor; no se dispone de comparativas con otros modelos TTS de código abierto en la información proporcionada.

## Limitaciones y advertencias

- **Voces agudas**: pueden sonar ligeramente "scratchy" con emociones fuertes (por ejemplo, `s23` angry).
- **Intensidad emocional**: por encima de `strength` 1.0, la voz se aleja de la voz original.
- **Textos largos**: ralentizan el modelo; se recomienda dividir en frases.
- **Idioma**: solo alemán; no soporta otros idiomas.
- **Calidad UTMOS**: v0.3.4 tiene un UTMOS inferior (3,71) comparado con v0.3.3 (4,33), aunque las métricas de similitud y emoción mejoran. El UTMOS está en el objetivo de entrenamiento de v0.3.3.
- **Riesgo de alucinación**: no aplica directamente (modelo TTS), pero puede generar pronunciaciones incorrectas en palabras raras; la tasa de error de palabras es del 2,6 % en pruebas con Whisper.
- **Licencia**: CC-BY-4.0 permite uso comercial con atribución. Es necesario citar al autor.
- **Entrenamiento sintético**: los datos son generados por modelos TTS más grandes, lo que puede introducir sesgos o artefactos de esos modelos.
- **Evaluación subjetiva**: las mejoras de ritmo y tono se valoraron en una prueba de escucha por una sola persona, no en un estudio formal.

## Enlaces

- [Hugging Face: SebastianBodza/Kartoffel-TinyVoca-Nano](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano)
- [Space oficial Kartoffel-TinyVoca](https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca)
- [Kartoffel-TinyVoca-Small](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small)
- [Kartoffel-TinyVoca-Piko](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko)
- [Imagen del modelo](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/kartoffel.webp)
- [Ejemplo de audio m10 (Deep Male · Tech)](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/m10_male_deep.wav)
- [Ejemplo de audio f01 (Clear Female · Tech)](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/f01_female_clear.wav)
- [Ejemplo de audio s01 (News Anchor)](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/s01_news_anchor.wav)
- [Ejemplo de emoción angry (m10)](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_angry_m10.wav)
- [Ejemplo de emoción happy (f01)](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_happy_f01.wav)
- [Ejemplo de emoción sad (f29)](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_sad_f29.wav)
