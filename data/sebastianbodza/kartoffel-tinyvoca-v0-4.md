# SebastianBodza/Kartoffel-TinyVoca-v0.4

## Resumen

Kartoffel-TinyVoca-v0.4 es un sistema de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado para funcionar íntegramente en CPU. Su arquitectura combina un codificador de texto Conformer-RoPE-SwiGLU de 6 capas, un predictor de duración ConvNeXt-v2, un predictor de prosodia expresiva de 3 capas y un decodificador acústico de 5 capas, todo ello con condicionamiento de estilo de hablante mediante AdaLN-Zero. La generación de mel-espectrogramas emplea un flujo rectificado residual de 2 pasos y un vocoder NSF-iSTFTNet.

El modelo cuenta con 31,52 millones de parámetros (60,1 MB en fp16) y ofrece 73 voces alemanas limpias. Su relevancia actual radica en que demuestra que un TTS de calidad competitiva puede ejecutarse a 10,6× tiempo real en un solo hilo de CPU, sin dependencia de la nube ni de GPU. Está entrenado sobre 880 horas de audio alemán (558 000 enunciados) y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-RoPE-SwiGLU + ConvNeXt-v2 + flujo rectificado de 2 pasos + vocoder NSF-iSTFTNet |
| Parametros totales | 31,52 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16; exportación ONNX disponible |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es un pipeline TTS completo compuesto por: un codificador de texto Conformer-RoPE-SwiGLU de 6 capas; un predictor de duración ConvNeXt-v2; un predictor de prosodia expresiva Conformer-RoPE de 3 capas; un decodificador acústico Conformer-RoPE de 5 capas; un generador de mel mediante flujo rectificado residual de 2 pasos (ConvNeXt-v2 con GRN y AdaLN-Zero); y un vocoder NSF-iSTFTNet antimetálico. Todas las capas incorporan condicionamiento de estilo de hablante AdaLN-Zero.

El entrenamiento se realizó en dos fases sobre 880 horas de audio alemán (558 000 enunciados, 73 voces limpias tras eliminar la voz defectuosa f04), con una mezcla de 90 % `expanded_all` y 10 % `modern_tech_74v`. La fase 1 consistió en 65 000 pasos DDP (bs=48) de preentrenamiento desde cero; la fase 2, en 20 000 pasos DDP (bs=16) de ajuste fino conjunto extremo a extremo del flujo de 2 pasos y el vocoder, con pérdidas perceptuales WavLM, de timbre de hablante, MS-Mel de BigVGAN-v2, MPD/STFT-D, fase antienvolvente y DiffRO anclado. El hardware fueron 2× NVIDIA RTX 3090 con PyTorch DDP. El autor indica que el diseño y entrenamiento fueron realizados de forma autónoma por Gemini Neon.

## Capacidades

- Síntesis de voz en alemán con 73 voces limpias (masculinas, femeninas y estilos como narrador, presentador de noticias o narrador cálido).
- Generación de audio a partir de texto con G2P alemán incluido (dizione, licencia Apache-2.0).
- Condicionamiento de estilo de hablante por voz seleccionable.
- Control de pasos de flujo (por defecto 2 pasos) para equilibrar calidad y velocidad.
- Inferencia en CPU a 10,6× tiempo real en un solo hilo (RTF = 0,0944).
- Exportación ONNX para despliegue en entornos sin PyTorch.
- No dispone de tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Lectura de noticias y artículos en alemán: el modelo sintetiza texto largo con voces de estilo presentador (por ejemplo, `s01`) a velocidad superior al tiempo real en CPU, adecuado para boletines automatizados.
- Audiolibros y narración: las voces `m07` (narrador) y `f29` (narradora cálida) permiten generar capítulos completos sin GPU ni servicios en la nube.
- Asistentes de voz locales en dispositivos: al ejecutarse en CPU con 60 MB de pesos, puede integrarse en aplicaciones de escritorio o móviles sin conexión.
- Accesibilidad y lectura de pantalla: conversión de texto a voz para usuarios con discapacidad visual en sistemas operativos o aplicaciones en alemán.
- Generación de contenido para pódcast y vídeo: producción de locuciones con múltiples voces y estilos sin coste de API.
- Sistemas de atención al cliente con voz sintética: respuestas habladas en alemán en entornos con recursos limitados, donde la latencia y el coste de GPU son críticos.
- Prototipado e investigación en TTS: el modelo sirve como base reproducible (código y pesos abiertos) para experimentar con flujo rectificado y vocoders antimetálicos.

## Benchmarks y rendimiento

Resultados sobre una suite de retención de 48 frases en alemán:

| Modelo | Arquitectura | Tamano | Low UTMOS ↑ | Fem UTMOS ↑ | Tech UTMOS ↑ | Low metal ↓ | Low Spk Sim ↑ | CPU 1 hilo |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline TinyVoca | 4,6M Cepstral | 17,5 MB | 3,602 | 4,059 | — | 4,91 | — | 55,5× RT |
| Kartoffel-TinyVoca-v0.1 | 6,8M + NSF-iSTFT | 26,0 MB | 4,198 | 4,243 | — | 2,46 | — | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,8M + WavLM+DiffRO | 26,0 MB | 4,391 | 4,422 | 4,397 | 2,46 | 0,7556 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 | 31,5M Conformer-RoPE + flujo 2 pasos | 60,1 MB | 4,333 | 4,429 | 4,361 | 1,50 | 0,7601 | 10,6× RT |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 60,1 MB de pesos en fp16 más buffers de inferencia (inferior a 1 GB de RAM en CPU).
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU. Cualquier GPU con PyTorch o ONNX Runtime puede ejecutarlo.
- Cabe en cualquier GPU de consumo y en CPU de un solo hilo.
- Opciones de despliegue: PyTorch (código incluido en el repositorio), ONNX Runtime, integración en aplicaciones locales mediante `snapshot_download`.
- Latencia y throughput: 10,6× tiempo real en un hilo de CPU (RTF = 0,0944); el baseline alcanza 55,5× RT pero con menor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (UTMOS aprox.) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kartoffel-TinyVoca-v0.4 | 31,5 M | no disponible | 4,33–4,43 | CC-BY-4.0 | Hugging Face, CPU/ONNX |
| Kartoffel-TinyVoca-v0.3 | 6,8 M | no disponible | 4,39–4,42 | CC-BY-4.0 | Hugging Face |
| Baseline TinyVoca | 4,6 M | no disponible | 3,60–4,06 | no disponible | Referencia interna del autor |
| Otros TTS alemanes open source (p. ej. Piper, Coqui) | no disponible en la información | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos con modelos externos en la información proporcionada; la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Solo soporta alemán; no hay capacidades multilingües.
- Es un modelo TTS puro: no genera texto, razonamiento, código ni visión.
- Riesgo de artefactos metálicos y de calidad inferior en voces graves, aunque el autor reporta mejoras (metal = 1,50 dB).
- La voz `f04` fue eliminada por defecto de calidad; no está disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor.
- El modelo fue entrenado con 73 voces y 880 horas; la generalización a voces o estilos fuera de ese conjunto no está garantizada.
- No se han publicado datos sobre sesgos, alucinaciones (en TTS, pronunciación errónea) ni evaluación con hablantes nativos fuera del conjunto de entrenamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Ejemplos de audio: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4/resolve/main/examples/m10_male_deep.wav (y demás archivos en `examples/`)
