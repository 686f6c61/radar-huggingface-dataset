# SebastianBodza/Kartoffel-TinyVoca-v0.4

## Resumen

Kartoffel-TinyVoca-v0.4 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, presentado como la versión "Mega-Drillinge" dentro de la familia Kartoffel-TinyVoca. Con 13.055.394 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 0,2 GB, el modelo está orientado a la generación de habla expresiva en alemán con una huella de recursos muy reducida, lo que permite inferencia incluso en CPU.

La model card del repositorio describe la línea v0.4 como un teacher Conformer-RoPE de 31,52M parámetros con flow de 2 pasos, aunque los metadatos del Hub para este repositorio concreto indican 13.055.394 parámetros; esta discrepancia debe tenerse en cuenta al evaluar el modelo. La versión posterior v0.6 (documentada en la misma model card) añade control de emociones con 8 categorías y escalado continuo de intensidad, sobre 73 voces en alemán.

El modelo resulta relevante porque demuestra que es posible obtener TTS expresivo en alemán con modelos de apenas decenas de megabytes, ejecutables en tiempo real en un solo hilo de CPU, lo que lo hace atractivo para despliegues en dispositivos con recursos limitados, aplicaciones embebidas y prototipado rápido sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-RoPE con flow matching (MeanFlow en versiones posteriores); la model card describe v0.4 como Conformer-RoPE + flow de 2 pasos |
| Parametros totales | 13.055.394 (metadatos del Hub); la model card indica 31,52M para la version v0.4 "Mega-Drillinge" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (24,9 MB en v0.6); ONNX disponible como tag; no se detallan otras cuantizaciones |
| Idiomas soportados | aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

La arquitectura se basa en un backbone Conformer con codificación posicional rotatoria (RoPE) combinado con un modelo de flow matching para la generación de audio. En la versión v0.4 documentada en la model card se describe como un teacher de 31,52M parámetros con flow de 2 pasos, que sirvió de base para destilar las versiones posteriores de 1 paso (MeanFlow). La familia emplea AdaLN-Zero para la condicionamiento de estilo, con deltas aditivos desacoplados que separan la identidad del hablante (voice embedding) de la emoción.

Según la model card, el entrenamiento de las versiones con emociones (v0.6) utilizó 3.002 clips expresivos reales en alemán alineados en 2 pasadas, procedentes de `laion/tts-realspeech-sft-en-de` (subconjunto `emolia`), más 880 horas de replay de estudio. El condicionamiento de emoción se formula como `style(sp, emo, α) = style_mlp(voices(sp)) + α · (emotion_mlp(emo) − emotion_mlp(neutral))`, lo que permite transferir modulación emocional de tono y ritmo independiente del hablante sobre las 73 voces de estudio. No se detallan en la información disponible el número total de tokens de audio ni si se empleó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en alemán con voces de estudio (73 voces en la versión v0.6).
- Generación de habla expresiva con control de emociones en v0.6: neutral, happy, excited, sad, angry, fearful, surprised y disgusted.
- Escalado continuo de intensidad emocional mediante el parámetro `emotion_scale` (0,0 = neutral estricto, 1,5 = hiperexpresivo) en v0.6.
- Inferencia en un solo paso (1-step MeanFlow) en las versiones v0.5 y v0.6, con 13,9× tiempo real en un hilo de CPU.
- Ejecución en CPU sin GPU, con tamaño de modelo de ~25 MB en fp16.
- Exportación a ONNX además de PyTorch/safetensors.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz embebidos en dispositivos con recursos limitados: el modelo cabe en ~25 MB en fp16 y corre a 13,9× tiempo real en un hilo de CPU, lo que permite integrarlo en Raspberry Pi, routers o dispositivos IoT sin GPU para leer respuestas en alemán.
- Audiolibros y narración automatizada: con 73 voces de estudio y control de emociones (en v0.6) se pueden generar narraciones en alemán con distintas voces y matices expresivos sin infraestructura de GPU.
- Sistemas de atención al cliente telefónica en alemán: la baja latencia en CPU y el tamaño reducido permiten desplegar TTS en servidores modestos o en el borde para respuestas habladas en tiempo real.
- Generación de avisos y anuncios dinámicos: para anuncios de transporte, megafonía o notificaciones personalizadas donde se necesita sintetizar texto variable en alemán con rapidez y sin coste de GPU.
- Prototipado de interfaces conversacionales: investigadores y desarrolladores pueden iterar en local con un modelo de 0,2 GB de repositorio, sin depender de APIs externas ni GPUs.
- Accesibilidad y lectura de contenido: conversión de texto a voz para personas con discapacidad visual o para leer artículos y noticias en alemán, con la opción de modular la emoción según el contexto.
- Evaluación y benchmarking de TTS en alemán: el modelo sirve como referencia ligera para comparar calidad (UTMOS, WER) frente a modelos más grandes en pipelines de investigación.

## Benchmarks y rendimiento

La model card proporciona una tabla de benchmark de 6 ejes sobre un conjunto hold-out de 48 frases en alemán, evaluado con Whisper `large-v3-turbo`. Los datos corresponden a la familia Kartoffel-TinyVoca; la fila de v0.4 es la del teacher:

| Modelo | Parametros | Tamano | Avg UTMOS ↑ | Avg WER ↓ | Tech WER ↓ | Avg Spk Sim ↑ | F0 Range (st) ↑ | Low `metal` ↓ | 1-Thread CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kartoffel-TinyVoca-v0.1 | 6,80M | 26,0 MB | 4,197 | 6,00% | 9,29% | 0,7432 | 11,59 | 2,56 | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 6,80M | 26,0 MB | 4,207 | 5,50% | 8,20% | 0,7569 | 12,39 | 1,95 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,80M | 26,0 MB | 4,403 | 5,75% | 8,20% | 0,7536 | 12,58 | 2,44 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 (Teacher) | 31,52M | 60,2 MB | 4,369 | 6,25% | 9,29% | 0,7480 | 14,32 | 1,70 | 10,6× RT |
| Kartoffel-TinyVoca-v0.5 (1-Step) | 12,96M | 24,7 MB | 4,388 | 6,00% | 8,74% | 0,7474 | 13,32 | 2,60 | 12,8× RT |
| Kartoffel-TinyVoca-v0.6 (8 Emotions) | 13,06M | 24,9 MB | 4,394 | 5,25% | 8,74% | 0,7486 | 13,11 | 1,83 | 13,9× RT |

Según estos datos, v0.4 obtiene el mayor rango de F0 (14,32 semitonos) y el menor valor de artefacto `metal` (1,70) de la familia, a costa de un WER algo superior (6,25%) y menor velocidad (10,6× RT). No se han publicado resultados de benchmarks frente a modelos externos a la familia Kartoffel-TinyVoca en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para ejecutarse en CPU. En fp16 ocupa ~25-60 MB de pesos según la versión (v0.4 teacher: 60,2 MB; v0.6: 24,9 MB), por lo que la VRAM necesaria en GPU sería mínima (inferior a 1 GB).
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y no requiere GPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sería sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU sin GPU.
- Opciones de despliegue: PyTorch (librería principal), ONNX (tag disponible), safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son motores de LLM, no aplicables a TTS).
- Latencia y throughput estimados: 10,6× tiempo real en un hilo de CPU para v0.4 (teacher); 13,9× tiempo real en un hilo de CPU para v0.6; 12,8× para v0.5.

## Comparativa con modelos similares

No se dispone de comparativas con modelos TTS externos en la información proporcionada. La única comparativa disponible es interna a la familia Kartoffel-TinyVoca (ver tabla de benchmarks). Como referencia de la misma categoría (TTS ligero en alemán), no se han encontrado datos de parámetros, contexto, rendimiento ni licencia de alternativas en la información disponible.

| Modelo | Parametros | Tamano | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Kartoffel-TinyVoca-v0.4 | 13,06M (Hub) / 31,52M (model card) | 60,2 MB (teacher) | CC-BY-4.0 | Hugging Face |
| Kartoffel-TinyVoca-v0.6 | 13,06M | 24,9 MB | CC-BY-4.0 | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta alemán (`de`); no hay capacidades multilingües documentadas.
- La discrepancia entre los parámetros del Hub (13.055.394) y los de la model card para v0.4 (31,52M) debe verificarse antes de usar el modelo en producción; podría deberse a que el repositorio contiene varias versiones en ramas.
- La model card describe principalmente la versión v0.6; la información específica de v0.4 es parcial (se menciona como teacher en la tabla de versiones).
- Riesgo de alucinación y artefactos de audio: el benchmark reporta valores de `low metal` de 1,70-2,60, lo que indica presencia de artefactos metálicos en mayor o menor medida; conviene evaluar la calidad subjetiva en el caso de uso concreto.
- El WER de 6,25% en v0.4 implica que una parte de las síntesis puede no ser inteligible perfectamente; para aplicaciones críticas se recomienda validación adicional.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario cumplir con los términos de atribución y no se permite añadir restricciones adicionales.
- El modelo está entrenado con datos de `laion/tts-realspeech-sft-en-de` y 880 h de estudio; no se detallan sesgos de hablante, acento o género más allá de las 73 voces de estudio.
- No se documentan mecanismos de seguridad, filtrado de contenido ni limitaciones de longitud de texto de entrada.
- No hay información sobre latencia en GPU ni sobre despliegue en servidores de producción a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4
- Repositorio de la familia Small (v0.6, v0.5, v0.4): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Repositorio de la línea Nano (v0.1-v0.3): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Rama v0.5: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small/tree/v0.5
- Rama v0.4: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small/tree/v0.4
- Dataset de entrenamiento: https://huggingface.co/datasets/laion/tts-realspeech-sft-en-de
