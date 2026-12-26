# rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en

## Resumen
Qwen3-TTS-12Hz-0.6B-Base-female-en es un fine-tune de un solo hablante en inglés del modelo base de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base de Qwen. Lo publica el usuario de Hugging Face rohitdiwane con licencia Apache 2.0 y pipeline `text-to-speech`. Su objetivo es acotar la voz del modelo base a una única voz femenina en inglés entrenada sobre el corpus público LJSpeech 1.1 (hablante Linda Johnson, lectura de no ficción de LibriVox), resampleado de 22,05 kHz a 24 kHz.

Los pesos ocupan 905.788.672 parámetros y el repositorio pesa 2,5 GB en formato safetensors. El ajuste se hizo con 570 recortes de entrenamiento y 30 de validación (unos 60 minutos de audio de los 13.100 clips originales), batch 4, acumulación de gradiente 4, learning rate 1e-5 y 5 épocas; el checkpoint publicado corresponde a la época 4, con pérdida de entrenamiento de 1,346 y pérdida de validación de 2,375.

Es relevante como ejemplo práctico de clonación de timbre mediante fine-tuning ligero (LORA-free, ajuste completo no confirmado en la documentación) sobre un TTS multimodal de 0,6B con procesamiento en tramas de 12 Hz. La ficha está dirigida a desarrolladores que quieran evaluar si una voz sintética concreta y un checkpoint pequeño bastan para prototipos de locución en inglés.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para text-to-speech (Qwen3-TTS), tokenización de audio a 12 Hz; detalles internos no disponibles |
| Parametros totales | 905.788.672 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; usar bfloat16 segun el ejemplo de uso |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 2,5 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3-TTS, un sistema de síntesis de voz neuronal que opera sobre representaciones de audio discretas a 12 Hz (de ahí el sufijo 12Hz en el nombre del modelo base). La model card no detalla el número de capas, la dimensión de atención ni el vocoder; solo indica que la inferencia se realiza con la librería `qwen_tts` mediante `Qwen3TTSModel.from_pretrained` en `bfloat16` sobre `cuda:0`, y que la generación recibe texto, un identificador de hablante (`speaker="my_speaker"`) y el idioma (`language="english"`).

El entrenamiento es un fine-tuning supervisado sobre LJSpeech 1.1 (dominio público): 600 clips aleatorios de 13.100 (aproximadamente una hora), divididos en 570 de entrenamiento y 30 de validación, resampleados de 22,05 kHz a 24 kHz. Se usó batch 4, acumulación de gradiente 4, learning rate 1e-5 y 5 épocas. El checkpoint publicado es el de la época 4 (contando desde 0), con pérdida de entrenamiento de 1,346 y de validación de 2,375. El autor indica que lo seleccionó escuchando muestras, no mediante una métrica objetiva, y reconoce que la pérdida de validación aumentó durante el entrenamiento, lo que apunta a sobreajuste.

## Capacidades
- Síntesis de voz (text-to-speech) en inglés para un único hablante femenino.
- Generación de audio con control de hablante mediante el argumento `speaker` y de idioma mediante `language` de la API `Qwen3TTSModel`.
- Reproducción de frases cortas y medias con nombres propios, cifras y fechas (las muestras incluyen "The meeting starts at nine thirty on Thursday...").
- Salida de audio en 24 kHz (según el resampleo documentado del dataset).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada (ASR) ni multilingüismo más allá del inglés.
- No se documenta un "thinking mode" ni etiquetas think en la model card.

## Casos de uso
- Locución para prototipos y demos: generar avisos y mensajes cortos en inglés con una voz consistente para pruebas de interfaz, dado que el ciudadano del modelo pesa 2,5 GB y ejecuta en una sola GPU.
- Pruebas de accesibilidad (lectura de pantalla): convertir frases de interfaz y notificaciones en voz y validar el flujo antes de contratar un TTS comercial.
- Generación de contenido de audio educativo: narrar fragmentos de no ficción en inglés (el training data proviene de lectura de LibriVox), que es el dominio donde el ajuste tiene más datos.
- Pipelines de datos sintéticos para ASR: producir muestras de voz etiquetadas con un timbre fijo para auditar o aumentar datasets de reconocimiento de voz.
- Evaluación comparativa de voces TTS: servir como baseline de la voz femenina concreta frente a la voz original del Qwen3-TTS-12Hz-0.6B-Base.
- Integración en asistentes de voz de un solo turno: respuestas cortas con frases predecibles, dado que no se ha validado la longitud máxima de generación ni la estabilidad en textos largos.
- Generación de mensajes de atención telefónica en inglés: mensajes de bienvenida y disculpa que no requieren cambio de hablante, aprovechando el coste bajo de un modelo de 0,6B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La modelo card únicamente reporta pérdidas de entrenamiento (1,346) y validación (2,375) de la época 4, y tres muestras de audio cualitativas. No hay MOS, WER ni comparativas numéricas con otros TTS.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,8-2,5 GB en `bfloat16` para los 905 millones de parámetros; con cuantización de 8 bits bajaría a aproximadamente 1 GB, aunque el autor no documenta cuantizaciones disponibles.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; RTX 4090, A100 o H100 son sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 y similares; el autor usa `device_map="cuda:0"` con `bfloat16`.
- Opciones de despliegue: la documentación solo muestra la librería `qwen_tts` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; no hay mediciones de tiempo real (RTF) en la model card.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-female-en (este) | 905,8 M | no disponible | solo pérdidas de entrenamiento (train 1,346 / val 2,375) | Apache-2.0 | Hugging Face, 49 descargas, 1 like |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible | no disponible | no disponible | Apache-2.0 (según el modelo base) | Hugging Face |
| Otros fine-tunes de Qwen3-TTS | no disponible | no disponible | no disponible | variable | Hugging Face |

La model card no proporciona comparativas con VALL-E, XTTS, Bark, Piper u otros TTS. La única referencia objetiva es su modelo base, del que no se muestran cifras en la documentación disponible.

## Limitaciones y advertencias
- Un solo hablante y dataset de entrenamiento pequeño (600 clips, ~1 hora): la voz no generaliza a otros timbres ni a acentos distintos del de Linda Johnson.
- Sobreajuste probable: la pérdida de validación subió durante el entrenamiento (2,375 en la época 4) y el checkpoint se eligió escuchando, no por una métrica.
- Sin evaluación formal de escucha (MOS, preferencia) ni pruebas de inteligibilidad (WER), por lo que la calidad subjetiva no está cuantificada.
- Riesgo de artefactos y alucinación sonora en textos fuera del dominio de lectura de no ficción (por ejemplo, siglas, números complejos o nombres extranjeros).
- Solo inglés; el argumento `language` de la API del modelo base sugiere soporte de otros idiomas en el base, pero este fine-tune no lo ha entrenado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y el dataset LJSpeech 1.1 (dominio público).
- La voz se deriva de una grabadora real (Linda Johnson): antes de uso comercial o público podría ser necesario revisar derechos de imagen/voz y las condiciones de LibriVox.
- No hay documentación sobre longitud máxima de texto, cuantizaciones ni compatibilidad con runtimes fuera de `qwen_tts`; el uso en producción requeriría prueba propia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Muestras de audio: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en/tree/main/samples
- Dataset LJSpeech 1.1: https://keithito.com/LJ-Speech-Dataset/
