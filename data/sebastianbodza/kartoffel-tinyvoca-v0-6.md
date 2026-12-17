# SebastianBodza/Kartoffel-TinyVoca-v0.6

## Resumen

Kartoffel-TinyVoca-v0.6 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, diseñado para generar audio expresivo con control emocional sobre un conjunto de 73 voces. Con 13,06 millones de parámetros y un peso de solo 24,9 MB en fp16, el modelo resuelve el problema de la síntesis de voz emocional de alta calidad en entornos con recursos muy limitados, ejecutándose a 13,9 veces tiempo real en un único hilo de CPU.

La arquitectura combina un codificador de tipo Conformer con un decoder MeanFlow de un paso y modulación AdaLN-Zero desacoplada, lo que permite controlar ocho emociones (neutral, happy, excited, sad, angry, fearful, surprised, disgusted) y una escala continua de intensidad emocional (`emotion_scale`). Su relevancia actual radica en que ofrece TTS expresivo en alemán sin necesidad de GPU, con una licencia permisiva CC-BY-4.0 y un tamaño compatible con despliegues en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer + MeanFlow (1-step) con AdaLN-Zero desacoplado |
| Parametros totales | 13.055.394 (13,06 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; longitud limitada por la frase de entrada) |
| Tipos de cuantizacion | fp16 (24,9 MB); exportación ONNX disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch, safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un codificador Conformer junto con un decoder MeanFlow de un solo paso, una variante de flow matching que permite generar audio en una única iteración en lugar de requerir múltiples pasos de difusión. La modulación emocional se implementa mediante deltas aditivos AdaLN-Zero estrictamente desacoplados, entrenados con la formulación `style(sp, emo, α) = style_mlp(voices(sp)) + α · (emotion_mlp(emo) − emotion_mlp(neutral))`, lo que permite transferir modulación emocional de tono y ritmo independiente del hablante a las 73 voces de estudio sin regresión en el modo neutral.

El entrenamiento se realizó sobre 3.002 clips reales expresivos en alemán con alineación de dos pasadas, procedentes de `laion/tts-realspeech-sft-en-de` (emolia), más 880 horas de replay de estudio. El ajuste fino se llevó a cabo en 2× NVIDIA RTX 3090 con PyTorch DDP durante aproximadamente 1,5 horas partiendo de la versión v0.5, y según la model card fue diseñado y entrenado de forma autónoma por Gemini Neon. El modelo transfiere 3,69 semitonos de modulación emocional de tono y ritmo independiente del hablante.

## Capacidades

- Síntesis de voz en alemán con 73 voces distintas identificadas por etiquetas como `m10`, `f01`, `m22` o `s01`.
- Control de 8 emociones: neutral, happy, excited, sad, angry, fearful, surprised y disgusted.
- Escala continua de intensidad emocional (`emotion_scale`) de 0,0 (estrictamente neutral) a 1,5 (hiperexpresivo).
- Generación en un solo paso (1-step MeanFlow), lo que reduce la latencia frente a modelos de difusión multi-paso.
- Inferencia en CPU a 13,9× tiempo real en un único hilo, sin requerir GPU.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un modelo TTS.

## Casos de uso

- Atención al cliente automatizada en alemán: el modelo puede generar respuestas habladas con tono empático o neutral según el contexto de la conversación, ejecutándose en CPU en servidores sin GPU.
- Sistemas de megafonía y anuncios dinámicos: generación de avisos en tiempo real con emociones ajustables (por ejemplo, `excited` para promociones o `neutral` para información institucional) gracias a la inferencia a 13,9× tiempo real.
- Audiolibros y narración expresiva: las 73 voces permiten asignar voces distintas a personajes y modular la emoción por pasaje con `emotion_scale`.
- Asistentes de voz embebidos en dispositivos de borde: el peso de 24,9 MB en fp16 y la ejecución en CPU lo hacen viable en Raspberry Pi o dispositivos IoT con presupuesto de memoria reducido.
- Accesibilidad y lectores de pantalla: síntesis de texto a voz en alemán con matices emocionales para interfaces de accesibilidad en aplicaciones de escritorio o móviles.
- Generación de contenido para vídeo y pódcast: producción de locuciones en alemán con control de emoción sin depender de servicios en la nube, útil para creadores que necesitan privacidad o coste cero por inferencia.
- Prototipado de interfaces conversacionales: integración en pipelines de CI/CD o pruebas automatizadas de sistemas de voz donde se requiere generar audio de prueba rápidamente en CPU.

## Benchmarks y rendimiento

Resultados de la suite de evaluación alemana de 48 frases hold-out con Whisper `large-v3-turbo`:

| Modelo | Params | Tamano | Avg UTMOS ↑ | Avg WER ↓ | Tech WER ↓ | Avg Spk Sim ↑ | F0 Range (st) ↑ | Low `metal` ↓ | 1-Thread CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kartoffel-TinyVoca-v0.1 | 6,80M | 26,0 MB | 4,197 | 6,00% | 9,29% | 0,7432 | 11,59 | 2,56 | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 6,80M | 26,0 MB | 4,207 | 5,50% | 8,20% | 0,7569 | 12,39 | 1,95 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,80M | 26,0 MB | 4,403 | 5,75% | 8,20% | 0,7536 | 12,58 | 2,44 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 (Teacher) | 31,52M | 60,2 MB | 4,369 | 6,25% | 9,29% | 0,7480 | 14,32 | 1,70 | 10,6× RT |
| Kartoffel-TinyVoca-v0.5 (1-Step) | 12,96M | 24,7 MB | 4,388 | 6,00% | 8,74% | 0,7474 | 13,32 | 2,60 | 12,8× RT |
| Kartoffel-TinyVoca-v0.6 (8 Emotions) | 13,06M | 24,9 MB | 4,394 | 5,25% | 8,74% | 0,7486 | 13,11 | 1,83 | 13,9× RT |

La versión v0.6 obtiene el mejor WER medio (5,25%) de la serie y mantiene un UTMOS de 4,394, con una tasa de artefactos metálicos (`low metal`) de 1,83, la segunda mejor tras el modelo teacher v0.4.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo ocupa 24,9 MB en fp16.
- GPU recomendadas: no son necesarias; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con al menos 1 GB de VRAM es sobrada.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso iGPU) y en dispositivos de borde.
- Opciones de despliegue: PyTorch nativo (clase `KartoffelTinyVocaV6`), exportación ONNX para entornos sin PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 13,9× tiempo real en un único hilo de CPU, según la model card.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS en la información disponible. La model card únicamente compara versiones de la propia familia Kartoffel-TinyVoca (v0.1 a v0.6). No se dispone de datos de alternativas como XTTS, Piper o Coqui TTS en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta alemán; no se ha entrenado ni evaluado en otros idiomas.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución al autor.
- Al ser un modelo TTS de 13 M de parámetros, la calidad puede degradarse en frases muy largas o con puntuación compleja; no se especifica la longitud máxima de entrada.
- Riesgo de artefactos metálicos o inestabilidad en emociones extremas con `emotion_scale` cercano a 1,5.
- No se han publicado evaluaciones de sesgo demográfico ni de robustez frente a texto adversario.
- El modelo no realiza comprensión semántica del texto; errores de pronunciación en extranjerismos o nombres propios son posibles.
- La model card indica que fue entrenado de forma autónoma por Gemini Neon; no se detallan los datos exactos de replay de estudio más allá de las 880 horas mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.6
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Dataset de entrenamiento: `laion/tts-realspeech-sft-en-de` (emolia)
