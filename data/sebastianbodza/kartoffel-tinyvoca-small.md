# SebastianBodza/Kartoffel-TinyVoca-Small

## Resumen

Kartoffel-TinyVoca-Small (v0.6, "Emotion-Drillinge") es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado para generar habla expresiva con control emocional en CPU. Con 13,06 millones de parámetros y un peso de 24,9 MB en fp16, es el miembro más grande de la familia Kartoffel-TinyVoca, que también incluye Nano (6,95 M) y Piko (1,92 M). El modelo resuelve el problema de disponer de TTS neuronal de calidad razonable sin GPU, con una velocidad de 13,9× tiempo real en un único hilo de CPU.

La propuesta técnica combina una arquitectura conformer con un decodificador MeanFlow de un solo paso y deltas AdaLN-Zero aditivos estrictamente desacoplados para la emoción. Ofrece 73 voces limpias y 8 emociones controlables (`neutral`, `happy`, `excited`, `sad`, `angry`, `fearful`, `surprised`, `disgusted`), más una escala continua `emotion_scale` de 0,0 a 1,5. Es relevante ahora porque demuestra que es posible transferir modulación emocional de tono y ritmo (3,69 semitonos) a voces de estudio con cero regresión en modo neutro y sin necesidad de hardware especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador MeanFlow de 1 paso y deltas AdaLN-Zero aditivos para estilo y emoción |
| Parametros totales | 13.055.394 (13,06 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (24,9 MB); el repositorio incluye pesos en safetensors, PyTorch y ONNX |
| Idiomas soportados | Alemán (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un backbone conformer (atención + convolución) junto con un decodificador MeanFlow de un solo paso, lo que permite sintetizar audio en una única iteración en lugar de requerir un proceso iterativo de difusión. El control de estilo y emoción se implementa mediante deltas AdaLN-Zero aditivos con la formulación `style(sp, emo, α) = style_mlp(voices(sp)) + α · (emotion_mlp(emo) − emotion_mlp(neutral))`, de modo que la emoción se suma como un delta independiente sobre la identidad de la voz, con `α` como escala continua (`emotion_scale`).

El entrenamiento de la emoción se realizó sobre 3.002 clips reales expresivos en alemán con alineación de dos pasadas, procedentes de `laion/tts-realspeech-sft-en-de` (subconjunto `emolia`), más 880 horas de replay de estudio. La transferencia emocional logra 3,69 semitonos de modulación de tono y ritmo independiente del hablante sobre las 73 voces de estudio, sin regresión en el modo neutro (UTMOS medio de 4,394 y puntuación `low_metal` de 1,83). No se indica en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Síntesis de voz en alemán con 73 voces identificadas (prefijos como `m10`, `f01`, `m22`, `s01`).
- Control de 8 emociones: `neutral`, `happy`, `excited`, `sad`, `angry`, `fearful`, `surprised`, `disgusted`.
- Escala continua de intensidad emocional (`emotion_scale`) de 0,0 (estrictamente neutro) a 1,5 (hiperexpresivo).
- Inferencia en CPU sin GPU, a 13,9× tiempo real en un solo hilo.
- Incluye un frontend de pronunciación alemán compartido con los modelos Nano y Piko.
- Exportación a ONNX además de PyTorch y safetensors.
- No se ha documentado soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (etiquetas think).

## Casos de uso

- Audiolibros y narración en alemán en servidores sin GPU: el modelo sintetiza a 13,9× tiempo real en una CPU, lo que permite generar capítulos completos en infraestructura básica y con control de emoción por escena.
- Asistentes de voz para aplicaciones de escritorio o embebidas: los 24,9 MB en fp16 y la exportación ONNX permiten integrar el TTS en aplicaciones de escritorio o dispositivos con recursos limitados.
- Atención al cliente telefónica automatizada: las 73 voces y la escala de emoción permiten adaptar el tono de la respuesta (neutro para información, `happy` para confirmaciones) en un mismo despliegue.
- Contenido de marketing y anuncios en alemán: el control de emociones (`excited`, `surprised`) y la escala `emotion_scale` permiten generar locuciones publicitarias con énfasis ajustable sin regrabar.
- Sistemas de accesibilidad y lectores de pantalla: la síntesis local sin GPU y con latencia baja facilita integrar TTS en aplicaciones de asistencia en tiempo real.
- Prototipado de videojuegos y experiencias interactivas: la variedad de voces y emociones permite generar diálogos con carácter emocional durante el desarrollo sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados de la suite de evaluación alemana de 48 frases (hold-out) con transcripción de Whisper `large-v3-turbo`:

| Modelo | Parámetros | Tamaño | Avg UTMOS ↑ | Avg WER ↓ | Tech WER ↓ | Avg Spk Sim ↑ | F0 Range (st) ↑ | Low `metal` ↓ | 1 hilo CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kartoffel-TinyVoca-v0.1 | 6,80 M | 26,0 MB | 4,197 | 6,00 % | 9,29 % | 0,7432 | 11,59 | 2,56 | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 6,80 M | 26,0 MB | 4,207 | 5,50 % | 8,20 % | 0,7569 | 12,39 | 1,95 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,80 M | 26,0 MB | 4,403 | 5,75 % | 8,20 % | 0,7536 | 12,58 | 2,44 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 (Teacher) | 31,52 M | 60,2 MB | 4,369 | 6,25 % | 9,29 % | 0,7480 | 14,32 | 1,70 | 10,6× RT |
| Kartoffel-TinyVoca-v0.5 (1-Step) | 12,96 M | 24,7 MB | 4,388 | 6,00 % | 8,74 % | 0,7474 | 13,32 | 2,60 | 12,8× RT |
| Kartoffel-TinyVoca-v0.6 (8 emociones) | 13,06 M | 24,9 MB | 4,394 | 5,25 % | 8,74 % | 0,7486 | 13,11 | 1,83 | 13,9× RT |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; la inferencia está pensada para CPU (24,9 MB en fp16).
- GPU recomendadas: no disponibles; el modelo no necesita GPU.
- Cabe en cualquier CPU de consumo moderno: 13,9× tiempo real en 1 hilo.
- Opciones de despliegue: PyTorch, ONNX Runtime y Hugging Face Spaces (demo oficial); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,9× tiempo real en un hilo de CPU; latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Emociones | Tamaño | Velocidad (1 hilo CPU) | Licencia |
|---|---:|---:|---:|---:|---|
| Kartoffel-TinyVoca-Small (este) | 13,06 M | 8 | 24,9 MB | 13,9× RT | CC-BY-4.0 |
| Kartoffel-TinyVoca-Nano | 6,95 M | 4 | no disponible | ~14× RT | no disponible |
| Kartoffel-TinyVoca-Piko | 1,92 M | 4 | no disponible | ~26× RT | no disponible |

Los tres modelos comparten frontend de pronunciación alemán y nombres de voz, y los tres funcionan sin GPU. Nano y Piko son alternativas del mismo autor; no se dispone de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta alemán (`de`); no se documenta multilingüismo.
- Es un modelo muy pequeño (13,06 M), lo que puede limitar la naturalidad en textos largos o complejos; no hay datos sobre esa dimensión.
- No se documentan sesgos específicos del conjunto de datos de entrenamiento.
- Riesgo de alucinación o errores de pronunciación en entidades, siglas o texto técnico: no disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución obligatoria.
- No se especifica la longitud máxima de texto por inferencia ni el manejo de entradas muy largas.
- La evaluación se realizó con Whisper `large-v3-turbo`, por lo que las métricas WER pueden incluir errores de transcripción ajenos al TTS.

## Enlaces

- [Hugging Face: SebastianBodza/Kartoffel-TinyVoca-Small](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small)
- [Space de demo: Kartoffel-TinyVoca](https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca)
- [Kartoffel-TinyVoca-Nano](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano)
- [Kartoffel-TinyVoca-Piko](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko)
