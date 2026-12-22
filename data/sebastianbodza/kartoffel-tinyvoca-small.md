# SebastianBodza/Kartoffel-TinyVoca-Small

## Resumen

Kartoffel-TinyVoca-Small (v0.6, "Emotion-Drillinge") es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado específicamente para funcionar en CPU con un único hilo a velocidades superiores al tiempo real. Con 13,06 millones de parámetros y un tamaño de 24,9 MB en fp16, el modelo combina una arquitectura Conformer con MeanFlow de un solo paso y modulación AdaLN-Zero para ofrecer control emocional discreto y continuo sobre 73 voces.

La propuesta diferencial del modelo es la síntesis expresiva con emociones controlables (`neutral`, `happy`, `excited`, `sad`, `angry`, `fearful`, `surprised`, `disgusted`) y un parámetro continuo `emotion_scale` que va de 0,0 (estrictamente neutro) a 1,5 (hiperexpresivo). Todo ello manteniendo un rendimiento de 13,9× tiempo real en un solo hilo de CPU, lo que lo hace adecuado para despliegues en dispositivos sin GPU.

El modelo se publica bajo licencia CC-BY-4.0 y está orientado a desarrolladores que necesitan TTS alemán de baja latencia y con matiz emocional en entornos con recursos limitados, sin depender de infraestructura GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con MeanFlow de 1 paso y modulación AdaLN-Zero |
| Parámetros totales | 13.055.394 (13,06 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (24,9 MB); exportación ONNX disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |
| Voces | 73 voces limpias |
| Emociones | 8 (neutral, happy, excited, sad, angry, fearful, surprised, disgusted) + `emotion_scale` continuo |
| Velocidad | 13,9× tiempo real en 1 hilo de CPU |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (convolución + atención) combinada con MeanFlow de un solo paso, una técnica de generación que permite sintetizar audio en una única iteración en lugar de requerir múltiples pasos de difusión. La modulación de estilo se realiza mediante deltas aditivos AdaLN-Zero estrictamente desacoplados: `style(sp, emo, α) = style_mlp(voices(sp)) + α · (emotion_mlp(emo) − emotion_mlp(neutral))`. Esta formulación permite transferir modulación emocional de tono y ritmo independiente del hablante (3,69 semitonos) a las 73 voces de estudio sin regresión en el modo neutro.

El entrenamiento se realizó sobre 3.002 clips reales expresivos en alemán con alineación de dos pasadas, procedentes de `laion/tts-realspeech-sft-en-de` (emolia), más 880 horas de replay de estudio. El modelo es un estudiante destilado de un teacher Conformer-RoPE de 31,52 M (v0.4) con flujo de dos pasos. Los resultados reportados incluyen un UTMOS medio de 4,394 y un valor bajo de `metal` de 1,83.

## Capacidades

- Síntesis de voz en alemán con 73 voces de estudio predefinidas.
- Control emocional discreto con 8 emociones etiquetadas.
- Escalado continuo de intensidad emocional mediante `emotion_scale` (0,0 a 1,5).
- Generación en un solo paso (MeanFlow), lo que reduce la latencia frente a modelos de difusión multi-paso.
- Inferencia en CPU con un único hilo a 13,9× tiempo real.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- Modulación de tono y ritmo independiente del hablante (transferencia de 3,69 semitonos).
- No soporta tool calling, agentes, visión ni otras modalidades; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en 24,9 MB y corre a 13,9× tiempo real en un hilo de CPU, por lo que puede integrarse en Raspberry Pi, routers o electrodomésticos conectados sin GPU.
- Audiolibros y narración expresiva en alemán: las 73 voces y el control de `emotion_scale` permiten narrar diálogos con matiz emocional ajustable según el contexto de la escena.
- Sistemas de atención al cliente telefónica: la baja latencia en CPU facilita respuestas habladas en tiempo real en centralitas virtuales sin depender de servicios en la nube.
- Generación de avisos y locuciones dinámicas: integrable en pipelines de CI/CD o sistemas de megafonía que generan mensajes en alemán con emoción configurable (por ejemplo, alertas en tono `fearful` o `surprised`).
- Prototipado de interfaces conversacionales: al ser un modelo pequeño y con licencia permisiva, es adecuado para experimentar con TTS expresivo en investigación sin coste de GPU.
- Contenido educativo y accesibilidad: lectura de textos en alemán con voz clara y control de estilo para materiales didácticos o lectores de pantalla.
- Pruebas A/B de prosodia y emoción: el parámetro continuo `emotion_scale` permite estudiar la percepción de expresividad en estudios de usuario sin reentrenar.

## Benchmarks y rendimiento

Resultados de la suite de hold-out de 48 frases en alemán evaluada con Whisper `large-v3-turbo`:

| Modelo | Params | Tamaño | Avg UTMOS ↑ | Avg WER ↓ | Tech WER ↓ | Avg Spk Sim ↑ | F0 Range (st) ↑ | Low `metal` ↓ | CPU 1 hilo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kartoffel-TinyVoca-v0.1 | 6,80 M | 26,0 MB | 4,197 | 6,00 % | 9,29 % | 0,7432 | 11,59 | 2,56 | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 6,80 M | 26,0 MB | 4,207 | 5,50 % | 8,20 % | 0,7569 | 12,39 | 1,95 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,80 M | 26,0 MB | 4,403 | 5,75 % | 8,20 % | 0,7536 | 12,58 | 2,44 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 (teacher) | 31,52 M | 60,2 MB | 4,369 | 6,25 % | 9,29 % | 0,7480 | 14,32 | 1,70 | 10,6× RT |
| Kartoffel-TinyVoca-v0.5 (1-step) | 12,96 M | 24,7 MB | 4,388 | 6,00 % | 8,74 % | 0,7474 | 13,32 | 2,60 | 12,8× RT |
| **Kartoffel-TinyVoca-v0.6 (8 emociones)** | **13,06 M** | **24,9 MB** | **4,394** | **5,25 %** | **8,74 %** | **0,7486** | **13,11** | **1,83** | **13,9× RT** |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa 24,9 MB en fp16 y puede ejecutarse íntegramente en RAM/CPU.
- GPU recomendadas: no son necesarias; cualquier GPU moderna (RTX 4090, A100, H100) aceleraría la inferencia, pero el diseño está optimizado para CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en CPU de un solo núcleo.
- Opciones de despliegue: PyTorch (librería nativa), ONNX Runtime para entornos sin PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: 13,9× tiempo real en 1 hilo de CPU, lo que implica que un segundo de audio se genera en aproximadamente 72 ms en ese entorno.

## Comparativa con modelos similares

| Modelo | Params | Tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|---|
| Kartoffel-TinyVoca-Small v0.6 | 13,06 M | 24,9 MB | no disponible | CC-BY-4.0 | Hugging Face | TTS alemán, 73 voces, 8 emociones, CPU 1 hilo |
| Kartoffel-TinyVoca-Nano (v0.1–v0.3) | 6,80 M | 26,0 MB | no disponible | CC-BY-4.0 | Hugging Face | Versión previa sin control emocional explícito |
| Kartoffel-TinyVoca-v0.4 (teacher) | 31,52 M | 60,2 MB | no disponible | CC-BY-4.0 | Hugging Face (rama v0.4) | Teacher de 2 pasos, mayor F0 range |
| Otros TTS alemanes open source | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta alemán; no hay capacidades multilingües documentadas.
- La evaluación se realizó con Whisper `large-v3-turbo` sobre 48 frases, una muestra reducida que puede no reflejar todos los dominios.
- El modelo está entrenado sobre clips reales de `laion/tts-realspeech-sft-en-de` y 880 h de replay de estudio; pueden existir sesgos de hablante o estilo presentes en esos datos.
- Riesgo de alucinación o artefactos acústicos en textos fuera de dominio (números, siglas, nombres propios poco frecuentes); el WER técnico reportado es del 8,74 %.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia en productos derivados.
- No es un modelo de propósito general: no genera texto, no razona ni soporta tool calling; es exclusivamente TTS.
- El control emocional se basa en deltas AdaLN-Zero; la intensidad percibida puede variar entre voces y no está garantizada la coherencia emocional en textos muy largos.
- No se documentan límites de longitud de texto de entrada ni de duración de audio generado.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Rama v0.5: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small/tree/v0.5
- Rama v0.4: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small/tree/v0.4
- Modelo Nano (v0.1–v0.3): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Dataset de referencia: `laion/tts-realspeech-sft-en-de`
