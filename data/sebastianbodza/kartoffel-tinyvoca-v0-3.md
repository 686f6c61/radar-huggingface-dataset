# SebastianBodza/Kartoffel-TinyVoca-v0.3

## Resumen

Kartoffel-TinyVoca-v0.3 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado como un sistema no autorregresivo extremadamente compacto: 6,8 millones de parámetros y un repositorio de apenas 0,1 GB. Su propuesta principal es ofrecer voces alemanas de calidad percibida alta (4,403 UTMOS medio según el autor) con inferencia en CPU, sin dependencias de la nube y sin `espeak-ng` en tiempo de ejecución, gracias a un G2P alemán nativo incluido.

El modelo forma parte de la familia Kartoffel-TinyVoca y esta versión v0.3 ("Drillinge") incorpora supervisión perceptiva y de timbre mediante WavLM-base-plus congelado, entrenamiento con contextos de prosodia más largos (128 frames, 1,37 s) y optimización diferenciable de SpeechMOS anclada con discriminadores multi-escala. El autor reporta 15,7× tiempo real en un solo hilo de CPU en inferencia extremo a extremo y 19,3× con el vocoder ONNX.

Es relevante ahora porque demuestra que un TTS alemán de 74 voces puede caber en 25,97 MB de pesos y ejecutarse en hardware modesto, abriendo casos de uso en dispositivos, aplicaciones offline y pipelines de audio donde el coste de GPU o de API en la nube no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS no autorregresivo con vocoder NSF-ISTFTNet; supervisión con WavLM-base-plus congelado |
| Parametros totales | 6.799.144 (6,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto; ventana de prosodia de 128 frames / 1,37 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX (vocoder), PyTorch |
| Tamano del repo | 0,1 GB (pesos principales 25,97 MB; vocoder ONNX 7,83 MB) |
| Pipeline | text-to-speech |
| Voces | 74 voces (perfiles m10, f01, m22, f29, m07, s01 entre otros) |
| Sample rate | no disponible |

## Arquitectura y entrenamiento

La arquitectura es un sistema TTS no autorregresivo que combina un modelo acústico con un vocoder NSF-ISTFTNet (Neural Source-Filter Inverse Short-Time Fourier Transform Network), una familia de vocoders que modela explícitamente la fuente glotal y el filtro espectral. El modelo acústico se entrena con supervisión perceptual y de timbre usando `microsoft/wavlm-base-plus` congelado: coincidencia de características multi-capa en las capas 2, 4, 6, 8, 10 y 12, más consistencia coseno de timbre de hablante en las capas 3 y 6.

El entrenamiento de la v0.3 se describe como un "hill-climb" guiado por literatura, con tres cambios principales respecto a la v0.2: contextos de prosodia más largos (128 frames, 1,37 s, con recortes de frases multi-palabra 2,7× más largos y 50 % de prosodia predicha de voz suave), optimización diferenciable de SpeechMOS anclada por 45× BigVGAN-v2 Multi-Scale Mel, 12× WavLM perceptual, 8× timbre de hablante, discriminadores MPD/Complex-STFT y una pérdida de fase anti-wrapping (APNet2). El autor indica que estos cambios no añaden coste de CPU en inferencia. No se especifica el número de tokens, horas de audio ni composición del dataset de entrenamiento.

## Capacidades

- Síntesis de voz en alemán a partir de texto, con 74 voces diferenciadas (masculinas graves, femeninas claras, narrador, presentador de noticias, cuentacuentos, etc.).
- G2P alemán nativo incluido (`dizione`, Apache-2.0), sin necesidad de `espeak-ng` en tiempo de ejecución.
- Inferencia en CPU con 15,7× tiempo real en un solo hilo (19,3× con vocoder ONNX).
- Manejo de anglicismos y vocabulario técnico alemán moderno (el autor reporta 4,397 UTMOS en su benchmark "Hard Tech/Anglicisms").
- Exportación a ONNX del vocoder para despliegue ligero.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- **Lectura de noticias y boletines en alemán**: con la voz `s01` (News Anchor) y contextos de prosodia de 1,37 s, el modelo puede generar locuciones de titulares y resúmenes en un servidor sin GPU, integrándose en un pipeline de publicación.
- **Audiolibros y narración offline**: la voz `f29` (Warm Storyteller) y `m07` (Male Narrator) permiten sintetizar capítulos largos por fragmentos en una CPU doméstica, sin coste de API ni envío de texto a la nube.
- **Asistentes de voz en dispositivos embebidos**: con 25,97 MB de pesos y 15,7× tiempo real en un hilo, cabe en Raspberry Pi o móviles para confirmaciones, avisos y respuestas cortas en alemán.
- **Accesibilidad y lectura de pantalla**: conversión de texto a voz para usuarios con discapacidad visual en aplicaciones de escritorio, aprovechando que no requiere conexión ni GPU.
- **Generación de audio para vídeo y podcast**: producción de locuciones de prueba o borradores con múltiples voces (`m10`, `f01`, `m22`) antes de una grabación humana, reduciendo coste de estudio.
- **Prototipado de interfaces conversacionales**: integración en chatbots o IVR en alemán para pruebas de UX, con la ventaja de que el modelo se ejecuta localmente y permite iterar sin latencia de red.
- **Síntesis de contenido técnico con anglicismos**: el benchmark del autor sobre vocabulario técnico alemán moderno lo hace adecuado para tutoriales, documentación hablada y formación en software.

## Benchmarks y rendimiento

El autor publica una suite de hold-out de 48 frases en alemán con cuatro ejes (UTMOS en masculino grave, femenino, técnico/anglicismos y promedio), además de métricas de artefactos y similitud de hablante.

| Version | Tamano | Low-Male UTMOS ↑ | Female UTMOS ↑ | Hard Tech/Anglicisms UTMOS ↑ | Avg UTMOS ↑ | Low hop14 ↓ | WavLM Spk Sim ↑ | Velocidad CPU 1 hilo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline TinyVoca (`expanded_all`) | 17,5 MB | 3,602 | 4,059 | — | — | -3,21 dB | — | 55,5× RT |
| Studio Ground Truth | — | 4,174 | 4,273 | — | — | -1,99 dB | — | — |
| Kartoffel-TinyVoca-v0.1 | 25,97 MB | 4,198 | 4,243 | — | — | -3,27 dB | — | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 25,97 MB | 4,223 | 4,229 | 4,168 | 4,207 | -3,87 dB | 0,7568 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 25,97 MB | 4,391 | 4,422 | 4,397 | 4,403 | -3,10 dB | 0,7537 | 15,7× RT (E2E) · 19,3× RT (ONNX Voc) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje; las métricas anteriores son las únicas proporcionadas por el autor.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible como dato oficial; con 6,8 M de parámetros y pesos de 25,97 MB, la huella en memoria es mínima (del orden de decenas de MB en FP32), por lo que la inferencia es viable en CPU sin GPU.
- **GPU recomendadas**: no se especifican; el modelo está optimizado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no es el objetivo declarado.
- **Consumer GPU**: sí, cualquier GPU consumer es sobrada; el caso de uso principal es CPU.
- **Opciones de despliegue**: PyTorch (`kartoffel_tinyvoca`), ONNX Runtime para el vocoder, Hugging Face Spaces, ejecución local con `huggingface_hub`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un TTS).
- **Latencia y throughput**: 15,7× tiempo real en un hilo de CPU en inferencia extremo a extremo y 19,3× con el vocoder ONNX; el baseline TinyVoca alcanzaba 55,5× RT.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el autor compara la v0.3 con sus propias versiones anteriores (v0.1 y v0.2) y con el baseline TinyVoca, tal como aparece en la tabla de benchmarks. No hay comparación pública con otros TTS alemanes (por ejemplo, sistemas basados en VITS, XTTS o Piper) en la información proporcionada.

| Modelo | Parametros | Contexto | Avg UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartoffel-TinyVoca-v0.3 | 6,8 M | no disponible | 4,403 | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-v0.2 | no disponible | no disponible | 4,207 | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-v0.1 | no disponible | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| Otros TTS alemanes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo alemán**: el modelo está entrenado exclusivamente para alemán (`language: de`); no se garantiza calidad en otros idiomas.
- **Riesgo de alucinación acústica**: como todo TTS, puede producir pronunciaciones incorrectas en nombres propios, siglas o extranjerismos no vistos; el G2P incluido mitiga pero no elimina este riesgo.
- **Métricas autoinformadas**: los UTMOS y la similitud de hablante proceden de la suite del propio autor (48 frases); no hay evaluación independiente publicada.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución; es necesario citar al autor y mantener la licencia en redistribuciones.
- **Voces**: las 74 voces son sintéticas y no se documenta si alguna se basa en hablantes reales con consentimiento; conviene verificar antes de uso comercial en contextos sensibles.
- **Contexto de prosodia limitado**: la ventana de 128 frames (1,37 s) puede afectar a la naturalidad en frases muy largas o con estructuras prosódicas complejas.
- **Repositorio muy reciente**: creado el 16 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay historial de uso en producción.
- **Documentación incompleta**: no se detallan datos de entrenamiento, sample rate, ni cuantizaciones disponibles; la integración requiere revisar el código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- WavLM-base-plus (supervisión): https://huggingface.co/microsoft/wavlm-base-plus
- Repositorio de `dizione` G2P: no disponible (mencionado en la model card como Apache-2.0)
- Paper o blog técnico: no disponible
