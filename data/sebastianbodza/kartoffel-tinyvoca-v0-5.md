# SebastianBodza/Kartoffel-TinyVoca-v0.5

## Resumen

Kartoffel-TinyVoca-v0.5 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por Sebastian Bodza, diseñado específicamente para inferencia en CPU. Se trata de un modelo compacto de 12,95 millones de parámetros derivado de un "teacher" más grande (Kartoffel-TinyVoca-v0.4, 31,52 millones de parámetros) mediante poda estructurada de canales y destilación con MeanFlow en un solo paso. El resultado es un modelo de 24,7 MB en fp16 que sintetiza voz en alemán con 73 voces limpias a 12,8 veces tiempo real en un único hilo de CPU.

Su relevancia radica en la combinación de tamaño reducido, velocidad en CPU y calidad objetiva: según la model card, supera a su propio teacher en UTMOS (4,388 frente a 4,369) con menos de la mitad de parámetros. Está pensado para despliegues locales sin GPU, como aplicaciones de escritorio, móviles o sistemas embebidos que necesiten TTS en alemán con baja latencia y sin dependencia de la nube.

La arquitectura combina un encoder-decoder tipo Conformer con RoPE, un módulo de prosodia y un campo de velocidad MeanFlow destilado a un solo paso de integración Euler, junto con un vocoder entrenado de forma diferenciable de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-RoPE encoder-decoder con modulo de prosodia y MeanFlow de 1 paso (destilado) |
| Parametros totales | 12.952.578 (12,95 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 128 frames en la etapa de fine-tuning E2E) |
| Tipos de cuantizacion | fp16 (24,7 MB); exportacion ONNX disponible segun tags |
| Idiomas soportados | Aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch y safetensors; ONNX segun tags del repositorio |

## Arquitectura y entrenamiento

El modelo parte de un teacher Conformer-RoPE de 31,52 millones de parámetros (v0.4) con generacion de flujo en 2 pasos. La poda estructurada de canales selecciona canales y capas por importancia L2/Taylor desde el teacher convergido, reduciendo dimensiones: `dim 320→224`, `flow 256→192`, encoder `6→4` capas, prosodia `3→2`, decoder `5→4` y flujo `4→3`. Sobre esa inicializacion se aplica destilacion MeanFlow/integral de velocidad en un solo paso: el campo de velocidad en `t=0` del estudiante salta directamente al endpoint del ODE de 2 pasos del teacher en una unica iteracion Euler, combinado con destilacion de logits de duracion y prosodia del teacher.

El entrenamiento se realizo en 2 GPU NVIDIA RTX 3090 con PyTorch DDP durante 3,5 horas en total, en dos etapas: 30.000 pasos DDP de inicializacion por poda estructurada, destilacion de duracion/prosodia y destilacion MeanFlow de 1 paso; y 12.000 pasos DDP de fine-tuning E2E diferenciable con contexto largo de 128 frames, vocoder anti-metalico, WavLM-base-plus congelado para percepcion multicapa y timbre de hablante, fase anti-wrapping y DiffRO anclado (4,60). Los datos de entrenamiento suman 880 horas (558.000 enunciados en aleman, 73 voces limpias sin `f04`, 85% `expanded_all` y 15% `modern_tech_74v`). La model card indica que el diseno y entrenamiento fueron realizados de forma autonoma por "Gemini Neon".

## Capacidades

- Sintesis de voz (text-to-speech) en aleman con 73 voces limpias predefinidas (masculinas, femeninas, narrador, presentador de noticias, etc.).
- Generacion de flujo en un solo paso (1-Step MeanFlow), lo que reduce la latencia de inferencia frente a modelos de difusion o flujo multi-paso.
- Inferencia en CPU a 12,8 veces tiempo real en un unico hilo, con modelo de 24,7 MB en fp16.
- Control de estilo y timbre mediante seleccion de voz (por ejemplo `m10`, `f01`, `s01`, `m22`, `f29`, `m07`).
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de noticias y articulos en aplicaciones de accesibilidad: el modelo sintetiza texto aleman con voces de presentador (`s01`) y narrador (`m07`) en CPU, adecuado para lectores de pantalla locales sin conexion.
- Asistentes de voz en dispositivos de escritorio o moviles: con 24,7 MB y 12,8 veces tiempo real en un hilo de CPU, puede integrarse en aplicaciones nativas que necesiten respuestas habladas en aleman sin enviar texto a la nube.
- Generacion de audiolibros y podcast: las 73 voces y el control de prosodia permiten narrar textos largos con voces calidas (`f29`) o masculinas profundas (`m10`) de forma local.
- Sistemas embebidos y Raspberry Pi: el reducido tamano y la inferencia en CPU sin GPU lo hacen viable en hardware limitado para avisos, menus o interfaces habladas en aleman.
- Prototipado rapido de interfaces conversacionales: la API de Python (`KartoffelTinyVocaV4.from_pretrained`) permite generar muestras en segundos durante el desarrollo de productos de voz.
- Automatizacion de contenidos de marketing o e-learning: sintesis por lotes de guiones en aleman con distintas voces para cursos, anuncios o videos corporativos sin coste de API externa.
- Pruebas de calidad de pipelines TTS: al ser un modelo pequeno y reproducible, sirve como referencia para comparar vocoders, cuantizaciones o despliegues ONNX frente a modelos mayores.

## Benchmarks y rendimiento

La model card publica una evaluacion de 6 ejes sobre un conjunto hold-out de 48 frases en aleman con Whisper `large-v3-turbo`:

| Modelo | Parametros | Tamano | UTMOS medio ↑ | WER medio ↓ | WER tecnico ↓ | Sim. hablante ↑ | Rango F0 (st) ↑ | `metal` bajo ↓ | CPU 1 hilo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kartoffel-TinyVoca-v0.1 | 6,80 M | 26,0 MB | 4,197 | 6,00% | 9,29% | 0,7432 | 11,59 | 2,56 | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 6,80 M | 26,0 MB | 4,207 | 5,50% | 8,20% | 0,7569 | 12,39 | 1,95 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,80 M | 26,0 MB | 4,403 | 5,75% | 8,20% | 0,7536 | 12,58 | 2,44 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 (teacher) | 31,52 M | 60,2 MB | 4,369 | 6,25% | 9,29% | 0,7480 | 14,32 | 1,70 | 10,6× RT |
| Kartoffel-TinyVoca-v0.5 (estudiante 1 paso) | 12,96 M | 24,7 MB | 4,388 | 6,00% | 8,74% | 0,7474 | 13,32 | 2,60 | 12,8× RT |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 24,7 MB en fp16 y puede ejecutarse en RAM de CPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizo en 2× NVIDIA RTX 3090.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: PyTorch (`KartoffelTinyVocaV4.from_pretrained`), exportacion ONNX segun los tags del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS de este tipo).
- Latencia y throughput: 12,8 veces tiempo real en un unico hilo de CPU con el modelo v0.5; el teacher v0.4 alcanza 10,6 veces tiempo real en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Kartoffel-TinyVoca-v0.5 | 12,96 M | 128 frames E2E; PyTorch, safetensors, ONNX | UTMOS 4,388; WER 6,00%; 12,8× RT en CPU 1 hilo | CC-BY-4.0 | Hugging Face (SebastianBodza/Kartoffel-TinyVoca-v0.5) |
| Kartoffel-TinyVoca-v0.4 (teacher) | 31,52 M | Conformer-RoPE; PyTorch | UTMOS 4,369; WER 6,25%; 10,6× RT en CPU 1 hilo | CC-BY-4.0 | Hugging Face (mismo autor) |
| Kartoffel-TinyVoca-v0.3 | 6,80 M | Conformer-RoPE; PyTorch | UTMOS 4,403; WER 5,75%; 15,7× RT en CPU 1 hilo | CC-BY-4.0 | Hugging Face (mismo autor) |

No se dispone en la informacion proporcionada de comparativas con otros modelos TTS alemanes de terceros (por ejemplo, XTTS, Piper o VITS); no disponible.

## Limitaciones y advertencias

- Solo soporta aleman; no se documenta multilingue.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero exige citar al autor y la licencia.
- El modelo se entrena con 73 voces concretas; no se documenta clonacion de voz zero-shot ni control fino de emociones.
- Riesgo de alucinacion o artefactos acusticos en textos fuera de dominio (terminos tecnicos, nombres propios, cifras) no cuantificado en la informacion disponible.
- La evaluacion se limita a 48 frases hold-out y a un unico ASR (Whisper `large-v3-turbo`); no hay validacion con oyentes humanos ni en otros conjuntos.
- La model card indica que el diseno y entrenamiento fueron autonomos ("Gemini Neon"); no se detallan auditorias externas ni revision por pares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- El codigo de inferencia se importa desde el propio repositorio (`kartoffel_tinyvoca_v4`), lo que implica ejecutar codigo del autor; conviene revisarlo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.5
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Ejemplos de audio en el repositorio: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.5/tree/main/examples
- Imagen del modelo: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.5/resolve/main/kartoffel.webp
