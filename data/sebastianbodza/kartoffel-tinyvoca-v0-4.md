# SebastianBodza/Kartoffel-TinyVoca-v0.4

## Resumen

Kartoffel-TinyVoca-v0.4 es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por Sebastian Bodza, diseñado para funcionar en CPU sin necesidad de GPU. Con 13.055.394 parámetros y un tamaño de repositorio de 0,2 GB, el modelo se integra en la familia Kartoffel-TinyVoca, que incluye variantes como Small, Nano y Piko, todas compartiendo un frontend de pronunciación en alemán.

El modelo emplea una arquitectura basada en Conformer con MeanFlow y AdaLN, orientada a TTS expresivo con condicionamiento emocional. Su relevancia radica en combinar un tamaño reducido (13,06 M de parámetros) con capacidades de síntesis expresiva y una velocidad estimada de 13,9 veces tiempo real en un solo hilo de CPU, lo que lo hace adecuado para despliegues con recursos limitados.

La versión v0.4 aparece como una de las runs históricas de la familia; la información disponible corresponde principalmente a la model card de la release v0.6 (Small), por lo que los datos de emociones y rendimiento específicos de v0.4 deben interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer con MeanFlow y AdaLN (text-to-speech) |
| Parámetros totales | 13.055.394 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (según model card de la familia); ONNX; no disponible detalle adicional para v0.4 |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch, ONNX, safetensors |

## Arquitectura y entrenamiento

Kartoffel-TinyVoca-v0.4 sigue la arquitectura de la familia TinyVoca: un modelo de síntesis de voz basado en Conformer con MeanFlow (generación en un paso) y AdaLN (Adaptive Layer Normalization) para el condicionamiento de estilo y emoción. La model card de la familia (v0.6) describe deltas aditivos AdaLN-Zero estrictamente desacoplados, entrenados con la formulación `style(sp, emo, α) = style_mlp(voices(sp)) + α · (emotion_mlp(emo) − emotion_mlp(neutral))`, lo que permite escalado continuo de intensidad emocional (`emotion_scale`).

En cuanto a los datos de entrenamiento, la model card de la familia cita 3.002 clips reales expresivos en alemán de `laion/tts-realspeech-sft-en-de` (emolia) más 880 horas de replay de estudio, con alineación en dos pasadas. No se dispone de información específica sobre el conjunto de entrenamiento exacto de la versión v0.4 ni sobre si se aplicaron técnicas de RLHF o DPO; no disponible.

## Capacidades

- Generación de voz en alemán a partir de texto.
- Síntesis expresiva con condicionamiento emocional: la familia v0.6 soporta 8 emociones controlables (`neutral`, `happy`, `excited`, `sad`, `angry`, `fearful`, `surprised`, `disgusted`) y escalado continuo de intensidad (`emotion_scale`). No se confirma qué subconjunto de emociones soporta exactamente v0.4.
- Selección de voz: la familia comparte 73 voces de estudio con nombres comunes entre variantes.
- Ejecución en CPU sin GPU, con rendimiento estimado de 13,9× tiempo real en un hilo de CPU (dato de v0.6; el de v0.4 no se detalla).
- Exportación a ONNX además de PyTorch.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada; no disponibles.

## Casos de uso

- Narración de contenidos en alemán en dispositivos sin GPU: el modelo puede generar audio en tiempo real o superior a tiempo real en un solo hilo de CPU, adecuado para lectores de noticias, podcasts automatizados o audiolibros.
- Asistentes de voz embebidos: al ocupar un espacio mínimo (repositorio de 0,2 GB) y funcionar en CPU, puede integrarse en aplicaciones de escritorio, sistemas IoT o dispositivos de bajo consumo.
- Accesibilidad: generación de respuestas habladas para personas con discapacidad visual en interfaces en alemán, sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: permite iterar rápidamente en el desarrollo de UX de voz con salida local y sin costes de API.
- Generación de avisos y alertas dinámicas: síntesis de mensajes cortos con control de estilo y emoción para sistemas de megafonía, domótica o notificaciones industriales.
- Investigación en TTS expresivo: al ser un modelo pequeño con arquitectura documentada (Conformer + MeanFlow + AdaLN) y licencia CC-BY-4.0, sirve como base para experimentos académicos de condicionamiento emocional y destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de Kartoffel-TinyVoca-v0.4 en la información disponible. La model card de la familia (v0.6) incluye una comparativa de versiones sobre un conjunto de 48 frases en alemán con Whisper `large-v3-turbo`, pero no desglosa v0.4 en esa tabla:

| Modelo | Params | Tamaño | Avg UTMOS ↑ | Avg WER ↓ | Tech WER ↓ | Avg Spk Sim ↑ | F0 Range (st) ↑ | Low `metal` ↓ | CPU 1 hilo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Kartoffel-TinyVoca-v0.1 | 6,80M | 26,0 MB | 4,197 | 6,00% | 9,29% | 0,7432 | 11,59 | 2,56 | 15,7× RT |
| Kartoffel-TinyVoca-v0.2 | 6,80M | 26,0 MB | 4,207 | 5,50% | 8,20% | 0,7569 | 12,39 | 1,95 | 15,7× RT |
| Kartoffel-TinyVoca-v0.3 | 6,80M | 26,0 MB | 4,403 | 5,75% | 8,20% | 0,7536 | 12,58 | 2,44 | 15,7× RT |
| Kartoffel-TinyVoca-v0.4 (Teacher) | 31,52M | 60,2 MB | 4,369 | 6,25% | 9,29% | 0,7480 | 14,32 | 1,70 | 10,6× RT |
| Kartoffel-TinyVoca-v0.5 | 12,96M | 24,7 MB | 4,388 | 6,00% | 8,74% | 0,7474 | 13,32 | 2,60 | 12,8× RT |
| Kartoffel-TinyVoca-v0.6 | 13,06M | 24,9 MB | 4,394 | 5,25% | 8,74% | 0,7486 | 13,11 | 1,83 | 13,9× RT |

Advertencia: la fila etiquetada como v0.4 de 31,52M y 60,2 MB no coincide con los metadatos del Hub para SebastianBodza/Kartoffel-TinyVoca-v0.4 (13.055.394 parámetros y 0,2 GB de repo), por lo que no debe asumirse que corresponda a este checkpoint.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU. El tamaño de pesos citado para la familia Small es de 24,9 MB en fp16 (v0.6); el repositorio de v0.4 ocupa 0,2 GB.
- GPU recomendadas: no son necesarias; no se indican GPU concretas.
- Cabe en GPU de consumo: sí, con holgura, aunque el diseño apunta a CPU.
- Opciones de despliegue: PyTorch, ONNX; la familia se demuestra en un Hugging Face Space. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son herramientas orientadas a TTS.
- Latencia y throughput: 13,9× tiempo real en un solo hilo de CPU según la model card de v0.6; para v0.4 no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Emociones | Velocidad CPU (1 hilo) | Licencia | Estado |
|---|---:|---:|---:|---|---|
| Kartoffel-TinyVoca-v0.4 (este) | 13,06M | no disponible para esta versión | no disponible | CC-BY-4.0 | Repo del Hub |
| Kartoffel-TinyVoca-v0.6 (Small) | 13,06M | 8 + escala continua | 13,9× RT | CC-BY-4.0 | Nueva versión de la familia |
| Kartoffel-TinyVoca-Nano v0.3.4 | 6,95M | 4 | ~14× RT | CC-BY-4.0 | Variante media |
| Kartoffel-TinyVoca-Piko v0.1 | 1,92M | 4 | ~26× RT | CC-BY-4.0 | Variante mínima |

Otros modelos TTS comparables de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta alemán (`de`); no se garantiza calidad en otros idiomas.
- Riesgo de alucinación o artefactos de pronunciación inherente a los sistemas TTS; la familia reporta un indicador `low_metal` de 1,83 en v0.6, pero no hay datos para v0.4.
- La documentación corresponde principalmente a v0.6; las capacidades emocionales y métricas de v0.4 no están confirmadas y podrían diferir.
- La licencia CC-BY-4.0 requiere atribución al autor en usos derivados.
- La etiqueta `emotion_scale` y el conjunto de 8 emociones no están garantizados en esta versión concreta.
- No se mencionan sesgos demográficos o lingüísticos específicos; no disponible.
- La tabla comparativa de la model card etiqueta una fila como v0.4 con 31,52M parámetros, contradiciendo los metadatos del Hub; verificar antes de usar esos números en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4
- Space de demostración de la familia: https://huggingface.co/spaces/SebastianBodza/Kartoffel-TinyVoca
- Variante Nano: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Variante Piko: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko
- Variante Small (v0.6): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Dataset citado: `laion/tts-realspeech-sft-en-de` (emolia)
