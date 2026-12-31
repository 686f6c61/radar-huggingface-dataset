# SebastianBodza/Kartoffel-TinyVoca-v0.1

## Resumen

Kartoffel-TinyVoca-v0.1 (identificado en la model card como Kartoffel-TinyVoca-Nano v0.3.4) es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza. Se trata de un modelo extremadamente pequeño, con 6,95 millones de parámetros, diseñado para ejecutarse en CPU sin GPU y a una velocidad aproximada de 14 veces el tiempo real en un solo hilo de CPU. Pertenece a la familia Kartoffel-TinyVoca, compuesta por tres variantes (Small, Nano y Piko) que comparten el mismo frontend de pronunciación alemana y los mismos nombres de voz.

El modelo resuelve el problema de la síntesis de voz local y ligera en alemán, con soporte para 74 voces y control de emociones (neutral, angry, happy y sad) ajustable mediante el parámetro `strength`. La arquitectura combina un modelo acústico con un vocoder de tipo NSF-ISTFTNet y utiliza representaciones de WavLM. Está entrenado sobre 1.687 horas de voz sintética en alemán generada por modelos TTS mayores, más 20.650 clips emocionales adicionales generados con Qwen3-TTS.

Su relevancia radica en que ofrece síntesis de voz en alemán de calidad razonable (UTMOS 3,71; similitud de voz ECAPA 0,929) en un paquete de menos de 0,4 GB, ejecutable en CPU, disponible en formatos PyTorch, ONNX y safetensors, y bajo licencia CC-BY-4.0. La versión publicada en este repositorio (v0.1) coincide con el release v0.3.4 de la model card, la más reciente de la variante Nano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico TTS con vocoder NSF-ISTFTNet y representaciones WavLM |
| Parámetros totales | 6.975.138 (6,95 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (disponible en PyTorch, ONNX y safetensors; cuantizaciones concretas no documentadas) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch, ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema text-to-speech de arquitectura ligera que combina un modelo acústico con un vocoder NSF-ISTFTNet. El vocoder recibe todos los armónicos de la frecuencia fundamental (pitch) como entrada, con un rango de pitch que llega hasta 900 Hz (frente a 600 Hz en versiones anteriores). El modelo utiliza representaciones de WavLM y un frontend de pronunciación alemana compartido con el resto de la familia Kartoffel-TinyVoca.

El entrenamiento se realizó sobre 1.687 horas de voz sintética alemana generada por modelos TTS mayores, más 20.650 clips emocionales adicionales obtenidos de Qwen3-TTS. El control emocional (neutral, angry, happy, sad) se implementa como un pequeño desplazamiento aprendido sobre las características de texto y de frame, escalado por el parámetro `strength`; la emoción neutral no añade nada. Según la model card, el ajuste emocional se realizó sobre 3.204 clips emocionales generados con Qwen3-TTS combinados con los datos de entrenamiento regulares: 20.000 pasos para el modelo acústico y después 12.000 pasos GAN junto con el vocoder. El modelo incluye además mejoras de salida como `voiced_vowels=True` (para evitar que las vocales caigan en un crujido) y un fade-out de 10 ms para eliminar el clic al final, ambas activadas por defecto.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán con 74 voces distintas identificadas por nombre (por ejemplo, `m10`, `f01`, `s01`, `f29`, `s23`).
- Control de emociones: neutral, angry, happy y sad, con intensidad ajustable mediante el parámetro `strength`.
- Variabilidad de lectura mediante el parámetro `seed`, que modifica ligeramente el ritmo y el pitch de la síntesis.
- Ejecución sin GPU en un solo hilo de CPU, a aproximadamente 14 veces el tiempo real.
- Generación de audio con temporalidad, pitch, voicing y energía controlados por la emoción seleccionada.
- Soporte de formatos PyTorch, ONNX y safetensors.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es exclusivamente un modelo TTS.

## Casos de uso

- Síntesis de voz embebida en aplicaciones de escritorio o móviles en alemán: el modelo puede generar voz localmente sin GPU (6,95 M de parámetros, ~14× tiempo real en un hilo de CPU), lo que permite integrar TTS en dispositivos con recursos limitados sin depender de servicios en la nube.
- Atención telefónica automatizada en alemán: las 74 voces y el control emocional permiten variar el tono (por ejemplo, `happy` o `sad`) según el contexto de la conversación, integrándose en sistemas de IVR que ejecutan el TTS en el propio servidor sin GPU.
- Audiolibros y narración de contenidos con matices emocionales: la combinación de voces como `s01` (news anchor) o `m10` (voz masculina grave) con emociones permite generar narraciones con distintas inflexiones y estilos.
- Prototipado rápido de asistentes de voz: el formato ONNX y la velocidad de inferencia en CPU facilitan la experimentación en pipelines de desarrollo sin necesidad de infraestructura GPU.
- Accesibilidad y lectura de textos en alemán: el modelo puede convertir textos en voz para personas con discapacidad visual o para interfaces de lectura en aplicaciones web o de escritorio, ejecutándose en el propio dispositivo.
- Generación de locuciones para vídeo o publicidad en alemán: el parámetro `seed` introduce variaciones de ritmo y pitch, lo que permite generar distintas tomas de una misma frase y elegir la que mejor encaje.
- Sistemas de atención al cliente que requieran respuestas más humanas: el control de emoción (`strength` hasta 1,0) modifica el ritmo, pitch y energía de la voz, aunque con la advertencia de que por encima de 1,0 la voz se aleja del hablante original.

## Benchmarks y rendimiento

La model card incluye comparativas internas entre las versiones v0.3.3 y v0.3.4 del modelo Nano, medidas sobre clips no vistos durante el entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares), ya que se trata de un modelo TTS.

| Métrica | v0.3.3 | v0.3.4 |
|---|---:|---:|
| Distancia a los clips de referencia, 480 clips mixtos ↓ | 100 % | 97,2 % |
| Igual, 153 clips emocionales ↓ | 100 % | 94,2 % |
| Igual, 75 clips emocionales de voces altas ↓ | 100 % | 87,1 % |
| Intensidad de la emoción (media de clip Qwen3-TTS = 1) ↑ | 0,74 | 0,85 |
| Distancia de ritmo, pitch y loudness a los clips emocionales ↓ | 0,63 | 0,49 |
| Palabras erróneas, 168 frases (Whisper) ↓ | 2,7 % | 2,6 % |
| Similitud de voz (ECAPA) ↑ | 0,921 | 0,929 |
| UTMOS ↑ | 4,33 | 3,71 |
| Parámetros | 6,84 M | 6,95 M |
| Velocidad, 1 hilo de CPU, 5 s de audio | 14,6× | 13,9× |

Medido sobre 24 voces × 3 frases no vistas por emoción, a strength 1,0 (datos de v0.3.3):

| Métrica | Neutral | Angry | Happy | Sad |
|---|---:|---:|---:|---:|
| UTMOS | 4,41 | 4,33 | 4,43 | 4,26 |
| Similitud de voz | 106 % | 83 % | 92 % | 96 % |
| Tasa de error de caracteres (Whisper) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

Según la model card, UTMOS es inferior en v0.3.4 (3,71 frente a 4,33) porque la versión v0.3.3 fue entrenada específicamente para maximizar esa métrica y la v0.3.4 no; los clips de referencia obtienen 3,51 en UTMOS.

## Requisitos de hardware

- VRAM estimada para inferencia: no requerida; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica (el modelo puede ejecutarse en CPU; no se documentan GPU recomendadas).
- Capacidad en GPU de consumo: sí, es ejecutable en CPU; en GPU de consumo el tamaño (6,95 M de parámetros, repositorio de 0,4 GB) es trivial.
- Opciones de despliegue: PyTorch y ONNX documentados en el repositorio; se incluye un Space de Hugging Face para probarlo (Small y Nano). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 14 veces el tiempo real (13,9× según la tabla de v0.3.4) en un solo hilo de CPU para 5 s de audio.

## Comparativa con modelos similares

La model card incluye la familia completa Kartoffel-TinyVoca como alternativa:

| Modelo | Versión | Parámetros | Emociones | Velocidad (1 hilo CPU) | Notas |
|---|---|---:|---:|---:|---|
| Kartoffel-TinyVoca-Small | v0.6 | 13,06 M | 8 | ~14× | el mayor, más emociones |
| Kartoffel-TinyVoca-Nano (este) | v0.3.4 | 6,95 M | 4 | ~14× | tamaño medio, release más reciente |
| Kartoffel-TinyVoca-Piko | v0.1 | 1,92 M | 4 | ~26× | el más pequeño y rápido |

No se dispone en la información proporcionada de comparativas con modelos TTS de terceros (por ejemplo, otros modelos TTS alemanes); no disponible.

## Limitaciones y advertencias

- Las voces altas pueden sonar ligeramente rasposas con emociones fuertes (por ejemplo, `s23` en modo angry).
- Por encima de `strength` 1,0 la voz se aleja del hablante original.
- Los textos largos ralentizan ligeramente el modelo; se recomienda dividirlos en frases.
- UTMOS es parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela.
- El modelo solo soporta alemán; no tiene capacidades multilingües.
- Entrenado con voz sintética generada por modelos mayores (1.687 horas más 20.650 clips emocionales de Qwen3-TTS), no con grabaciones humanas directas según la model card, lo que puede introducir sesgos del modelo generador.
- Licencia CC-BY-4.0: permite uso comercial y modificación con atribución.
- La versión v0.3.4 tiene menor UTMOS que v0.3.3 (3,71 frente a 4,33), por lo que en aplicaciones donde la métrica perceptual sea crítica conviene evaluar ambas.
- No se documentan datos sobre sesgos de género, edad o acento en las voces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1
- Space de demostración: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Familia Kartoffel-TinyVoca-Small: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Familia Kartoffel-TinyVoca-Piko: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko
- Modelo Nano (referenciado en la model card): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Ejemplos de audio: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_angry_m10.wav, https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_happy_f01.wav, https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/examples/emotion_sad_f29.wav
