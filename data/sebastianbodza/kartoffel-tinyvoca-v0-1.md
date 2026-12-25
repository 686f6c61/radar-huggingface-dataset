# SebastianBodza/Kartoffel-TinyVoca-v0.1

## Resumen

Kartoffel-TinyVoca-v0.1 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, un proyecto comunitario e independiente del ecosistema Hugging Face. Con solo 6,84 millones de parámetros, está diseñado para inferencia en CPU: el autor declara una velocidad aproximada de 15 veces tiempo real usando un único hilo de CPU.

El modelo prioriza un despliegue ligero: el repositorio ocupa unos 0,3 GB e incluye un vocoder ONNX de 7,83 MB, además de un módulo G2P nativo para alemán (`dizione`, Apache-2.0) que elimina la dependencia de `espeak-ng` en tiempo de ejecución. El pipeline es de texto a voz con soporte de 74 voces y control de emociones (neutral, angry, happy, sad) con intensidad ajustable.

Es relevante por su relación calidad-tamaño: demuestra que un modelo de 6,8 M de parámetros puede ofrecer inteligibilidad y naturalidad razonables sin GPU, lo que abre la puerta a TTS embebido, en navegador o en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acústica neuronal con vocoder NSF-iSTFTNet (ONNX) |
| Parametros totales | 6.840.488 (≈6,84 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch, safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico neuronal con un vocoder NSF-iSTFTNet (Neural Source-Filter + iSTFTNet) exportado a ONNX. Incorpora un módulo G2P nativo para alemán (`dizione`, bajo licencia Apache-2.0), lo que elimina la dependencia de `espeak-ng` y simplifica el despliegue en entornos sin herramientas externas de fonemización.

El entrenamiento se basa en datos sintéticos en alemán generados con Qwen3-TTS. La versión v0.3.1 añadió 483 000 clips alemanes sintéticos sobre el conjunto inicial y ajustó primero el codificador de texto, el predictor de duración y los embeddings de hablante (20 000 pasos), seguido de 35 000 pasos del receta GAN v0.3. La versión v0.3.3 (borrador actual) añade control emocional: se afinó sobre 3 204 clips emocionales (20 000 pasos en el modelo acústico y 12 000 pasos GAN junto con el vocoder).

Entre las técnicas descritas por el autor se incluyen la supervisión perceptual y de timbre mediante `microsoft/wavlm-base-plus` congelado (capas 2, 4, 6, 8, 10 y 12 para correspondencia de características, y capas 3 y 6 para consistencia de timbre), contexto extendido a 128 fotogramas (1,37 s) con prosodia predicha, optimización difrenciable SpeechMOS anclada (DiffRO con 45× BigVGAN-v2 Multi-Scale Mel, 12× WavLM perceptual, 8× speaker-timbre y discriminadores MPD/Complex-STFT) y una pérdida anti-envolvente de fase (APNet2).

## Capacidades

- Síntesis de voz en alemán de texto a audio.
- 74 voces predefinidas con variedad de tono, género y estilo (m10, f01, s01, f29, entre otras).
- Control de emociones: neutral, angry, happy y sad, con intensidad ajustable mediante el parámetro `strength`.
- Salida con voz natural para frases multi-palabra, con prosodia predicha a 128 fotogramas (1,37 s).
- Inferencia rápida en CPU (aproximadamente 15× tiempo real en un hilo de CPU según el autor).
- Ejecución sin `espeak-ng` gracias al G2P nativo `dizione` en alemán.
- Exportación ONNX del vocoder para despliegue ligero.

## Casos de uso

- Audioguías y sistemas embebidos: el modelo cabe en un repositorio de 0,3 GB y puede ejecutarse en CPU a 15× tiempo real, lo que lo hace apto para dispositivos sin GPU o con recursos muy limitados.
- Asistentes de voz en alemán para aplicaciones de escritorio: con 74 voces disponibles, es posible asignar perfiles de voz distintos a personajes o flujos y añadir emociones (happy, sad, angry) para respuestas expresivas.
- Generación de locuciones para contenido educativo y tutoriales: la inferencia ligera permite sintetizar narración en alemán sin depender de servicios en la nube.
- Prototipos de interfaz conversacional: el control emocional y la baja latencia facilitan pruebas rápidas de UX de voz en entornos de desarrollo locales.
- Producción de audiolibros o boletines breves: el agrupamiento de frases con prosodia predicha a 1,37 s mejora la naturalidad en párrafos cortos.
- Pipelines de accesibilidad: conversión de texto a voz para lectores de pantalla o notificaciones locales en alemán sin conexión a internet.
- Sistemas de notificación y automatización industrial: generación de avisos hablados en alemán en equipos con CPU integrada y sin acelerador gráfico.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 24 voces × 3 frases no vistas por emoción, con `strength` a 1,0 (versión v0.3.3):

| Métrica | Neutral | Angry | Happy | Sad |
|---|---:|---:|---:|---:|
| UTMOS | 4,41 | 4,33 | 4,43 | 4,26 |
| Similitud de voz | 106 % | 83 % | 92 % | 96 % |
| Tasa de error de caracteres (Whisper) | 0,0 % | 0,0 % | 0,0 % | 0,0 % |

Además, en la versión v0.3.1, sobre 353 clips y 72 voces, el autor reporta una similitud de hablante de 0,776 (frente a 0,764 en v0.3), UTMOS de 4,303 y una tasa de error de palabras de 3,08 % (3,14 % en v0.3).

Advertencia del autor: UTMOS forma parte del objetivo de entrenamiento, por lo que debe interpretarse con cautela. Los resultados no comparan con modelos de referencia externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está optimizado para CPU y no requiere GPU.
- GPU recomendadas: no disponible; no se requiere GPU, aunque puede ejecutarse en cualquier GPU por compatibilidad con PyTorch.
- ¿Cabe en GPU de consumo?: sí; con 6,84 M de parámetros y un vocoder ONNX de 7,83 MB, el modelo es muy ligero para cualquier GPU moderna.
- Opciones de despliegue: PyTorch, ONNX Runtime, ejecución directa en CPU y entornos de Hugging Face Spaces.
- Latencia y throughput: el autor indica aproximadamente 15× tiempo real en un único hilo de CPU, lo que implica latencia muy baja para frases cortas.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos similares en la información proporcionada; el autor no incluye tablas de comparación con Piper, Coqui TTS, XTTS-v2 ni otros sistemas de TTS en alemán. Por tanto, no es posible ofrecer una comparativa numérica fiable.

## Limitaciones y advertencias

- Las voces agudas pueden sonar ligeramente raspadas o robóticas con emociones intensas (por ejemplo, `f01` con happy o `f29` con sad).
- Con valores de `strength` superiores a 1,0 la voz se aleja del hablante original.
- La salida se ha evaluado solo en alemán; no hay datos sobre otros idiomas o acentos.
- Riesgo de alucinación o artefactos de pronunciación en texto fuera del dominio de entrenamiento, especialmente en anglicismos o palabras técnicas poco frecuentes.
- El entrenamiento se basa en datos sintéticos generados con Qwen3-TTS, lo que puede introducir sesgos o artefactos propios del modelo generador.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de crédito en productos derivados.
- Las métricas UTMOS están incluidas en el objetivo de entrenamiento y no deben tomarse como evaluación independiente.
- La versión citada en la model card (v0.3.3) corresponde a una rama/etiqueta del repositorio; el modelo publicado como v0.1 difiere del conjunto de características descrito.

## Enlaces

- [Hugging Face: SebastianBodza/Kartoffel-TinyVoca-v0.1](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.1)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca)
- [Repositorio relacionado Kartoffel-TinyVoca-Nano](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano)
- [Rama/etiqueta v0.3.2](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.2)
- [Rama/etiqueta v0.3.1](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3.1)
- [Rama/etiqueta v0.3](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.3)
- [Rama v0.2](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.2)
- [Rama v0.1](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/v0.1)
