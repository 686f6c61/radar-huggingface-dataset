# vincentlalo/amadeus-kurisu-sbv2

## Resumen

amadeus-kurisu-sbv2 es un modelo de síntesis de voz (text-to-speech) en japonés, desarrollado por el usuario vincentlalo, que constituye un fine-tuning de Style-Bert-VITS2 (variante JP-Extra) sobre el modelo base litagin/Style-Bert-VITS2-2.0-base-JP-Extra. Reproduce la voz del personaje Makise Kurisu (de la franquicia Steins;Gate) e incorpora cinco estilos emocionales supervisados: Neutral, Gentle, Flustered, Agitated y Playful.

El problema que resuelve es la síntesis de voz expresiva y controlable en japonés para un personaje concreto, con vectores de estilo que permiten modular la entonación y la emoción en inferencia. Su relevancia actual reside en que el checkpoint se ha entrenado con un pipeline reproducible (navi-voice) y se acompaña de una evaluación de cinco ejes con métricas objetivas (CER, similitud de hablante ReDimNet, UTMOSv2, RTF), lo que permite evaluar su calidad antes de integrarlo.

La arquitectura es Style-Bert-VITS2 con extensión JP-Extra; el repositorio ocupa 0,3 GB e incluye pesos en safetensors, configuración y vectores de estilo. Se entrenó con 1.657 enunciados (7.583,72 segundos, 44,1 kHz mono) durante 20 épocas y 8.340 pasos en una NVIDIA Tesla T4. Su licencia es solo para uso no comercial y de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Style-Bert-VITS2 (JP-Extra) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors en precisión estándar) |
| Idiomas soportados | japonés (ja) |
| Licencia | non-commercial-research-only (uso no comercial y de investigación) |
| Formato de pesos | safetensors (kurisu_e20_s8340.safetensors), además de config.json y style_vectors.npy |

## Arquitectura y entrenamiento

El modelo emplea Style-Bert-VITS2, un sistema TTS de tipo VITS con condicionamiento de estilo BERT, en su variante JP-Extra. Los pesos corresponden al checkpoint kurisu_e20_s8340.safetensors, resultado de 20 épocas y 8.340 pasos de entrenamiento con batch_size=4 sobre una GPU Kaggle NVIDIA Tesla T4. El dataset utilizado es el conjunto kurisu en nivel GOLD, compuesto por 1.657 enunciados que suman 7.583,72 segundos (126,4 minutos) a 44,1 kHz en mono, preprocesado con segmentador por energía, ajuste por cruce por cero, fundido coseno alzado y normalización de pico.

La innovación principal es el condicionamiento multiestilo mediante cinco vectores almacenados en style_vectors.npy con forma (5, 256): Neutral (id 0), Gentle (id 1), Flustered (id 2), Agitated (id 3) y Playful (id 4). Salvo Neutral, que corresponde al vector medio global de entrenamiento, los demás vectores son centroides recortados de conjuntos de datos etiquetados por emoción (Gentle/Affectionate, Defensive/Flustered, High-Emotion/Agitated y Playful/Teasing) obtenidos con embeddings acústicos de pyannote/wespeaker-voxceleb-resnet34-LM. El modelo soporta un parámetro style_weight para escalar la intensidad del estilo. Para la tokenización y las características de texto en japonés se utiliza el modelo de ku-nlp/deberta-v2-large-japanese-char-wwm, según el código de uso de la model card.

## Capacidades

- Síntesis de voz en japonés con 5 estilos emocionales: Neutral, Gentle, Flustered, Agitated y Playful.
- Control de intensidad emocional mediante el parámetro style_weight (recomendado 1.0 para Neutral y 2.0-2.5 para el resto de estilos).
- Generación de audio mono a 44,1 kHz.
- Inferencia con Style-Bert-VITS2 mediante la clase TTSModel en GPU CUDA o CPU.
- No dispone de soporte documentado para tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo thinking.
- Multilingüe: no; únicamente japonés.

## Casos de uso

- Prototipado de doblaje de personajes en proyectos no comerciales: el modelo permite generar diálogos con cinco estilos emocionales diferenciados, lo que facilita probar variaciones de interpretación sin grabar a un actor de voz.
- Investigación en síntesis de voz expresiva: los vectores de estilo y las métricas publicadas (CER, similitud de hablante, UTMOSv2) permiten evaluar técnicas de control emocional y comparar configuraciones de style_weight.
- Asistentes conversacionales experimentales en japonés con personalidad de personaje: la combinación de estilos permite adaptar el tono de respuesta (Gentle para soporte, Playful para conversación casual) en entornos de laboratorio.
- Desarrollo de videojuegos o novelas visuales modestas y sin ánimo de lucro: la API TTSModel permite integrar síntesis en tiempo de ejecución o pregenerar líneas de diálogo con consistencia de personaje.
- Evaluación de pipelines de TTS: el checkpoint sirve como referencia reproducible para comparar el pipeline navi-voice frente a otros métodos de fine-tuning, gracias a los resultados documentados de CER y RTF.
- Educación y demostraciones sobre entrenamiento de modelos de voz: el repositorio incluye configuración, vectores de estilo y muestras de audio, lo que lo convierte en un material didáctico completo para ilustrar el flujo de fine-tuning de Style-Bert-VITS2.

## Benchmarks y rendimiento

Evaluación de 5 ejes sobre 140 prompts (100 propios y 40 reservados) ejecutada en una RTX 4060:

| Candidato | CER lectura (Whisper) | CER lectura (Reazon-k2) | Fallos >50% | SIM ReDimNet | Margen de hablante | UTMOSv2 | Δ UTMOSv2 | ABX PQ | F0 DTW r | Clip % | RTF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Grabaciones originales (40) | 0,00 % | 8,83 % | 0,00 % | 0,785 | +0,280 | 2,586 | ref | 7,84 | 1,000 | 0,0 % | — |
| e20_neutral (length=1.0) | 3,04 % | 4,37 % | 0,71 % | 0,714 | +0,139 | 2,645 | +0,616 | 7,67 | 0,721 | 0,0 % | 0,037 |
| e20_length_0.9 | 3,12 % | 4,47 % | 0,00 % | 0,721 | +0,145 | 2,573 | +0,544 | 7,62 | 0,742 | 0,0 % | 0,041 |

Verificación de prosodia y calidad multiestilo (10 prompts compartidos):

| Estilo @ style_weight | F0 mediana (Hz) | F0 IQR (st) | RMS (dB) | Duración (s) | Clip % | CER lectura | SIM ReDimNet | UTMOSv2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Neutral@1.0 | 298,1 | 6,70 | -15,10 | 3,87 | 0,0 % | 2,68 % | 0,715 | 2,509 |
| Gentle@2.5 | 299,5 | 5,89 | -15,52 | 4,13 | 0,0 % | 3,26 % | 0,715 | 2,536 |
| Flustered@2.5 | 340,2 | 5,99 | -14,88 | 3,94 | 0,0 % | 3,59 % | 0,708 | 2,613 |
| Agitated@2.5 | 286,7 | 6,22 | -14,37 | 3,84 | 0,0 % | 1,85 % | 0,705 | 2,525 |
| Playful@2.5 | 268,8 | 5,25 | -13,79 | 3,80 | 0,0 % | 1,85 % | 0,700 | 2,685 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB y el entrenamiento se realizó con batch_size=4 en una Tesla T4 (16 GB), lo que sugiere requisitos de memoria moderados.
- GPU recomendadas: NVIDIA Tesla T4 o superior para entrenamiento; para inferencia se documenta su uso en una RTX 4060 (RTF 0,037-0,041) y también en CPU.
- Cabe en GPU de consumo: sí, se ha evaluado en una RTX 4060.
- Opciones de despliegue: biblioteca Style-Bert-VITS2 (clase TTSModel), con el modelo auxiliar ku-nlp/deberta-v2-large-japanese-char-wwm para el procesamiento de texto japonés. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 0,037 con length=1.0 y 0,041 con length=0.9 medidos en RTX 4060, lo que implica una generación más rápida que el tiempo real.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni de otros checkpoints de Style-Bert-VITS2 con sus métricas ni de alternativas de TTS japonés con cifras verificables). El propio modelo base litagin/Style-Bert-VITS2-2.0-base-JP-Extra puede tomarse como referencia estructural, pero no se han facilitado sus parámetros, contexto ni resultados para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amadeus-kurisu-sbv2 | no disponible | no disponible | CER 3,04 % (Whisper), SIM 0,714, UTMOSv2 2,645 en e20_neutral | non-commercial-research-only | Hugging Face |
| litagin/Style-Bert-VITS2-2.0-base-JP-Extra | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo japonés: los préstamos del inglés o los prompts con cambio de idioma pueden degradar la precisión de la pronunciación.
- Los vectores de estilo se derivan de embeddings acústicos de wespeaker, no de un clasificador emocional dedicado; un style_weight superior a 3,0 puede aumentar los artefactos o el CER.
- Licencia non-commercial-research-only: prohibido el uso comercial, la monetización y la redistribución comercial.
- Naturaleza no oficial: es un checkpoint hecho por un fan; el autor no posee derechos sobre el personaje, la obra original ni la voz de la actriz de doblaje, que pertenecen a sus respectivos titulares y agencias.
- Riesgo de alucinación no aplicable (modelo TTS); el riesgo relevante es la degradación de la pronunciación y los artefactos acústicos.
- Los datos de evaluación son limitados: 140 prompts en la evaluación de 5 ejes y 10 prompts en la verificación multiestilo, lo que reduce la generalización estadística de los resultados.
- No se documentan parámetros totales ni requisitos exactos de VRAM pico, por lo que el dimensionamiento debe validarse en el entorno de destino.

## Enlaces

- Hugging Face: https://huggingface.co/vincentlalo/amadeus-kurisu-sbv2
- Modelo base: https://huggingface.co/litagin/Style-Bert-VITS2-2.0-base-JP-Extra
- Repositorio Style-Bert-VITS2: https://github.com/litagin02/Style-Bert-VITS2
- Pipeline de entrenamiento navi-voice: https://github.com/vincentlalo-long/navi-voice
- Licencia y aviso del autor: https://huggingface.co/vincentlalo/makise-kurisu-sbv2#license-credits--disclaimer
- Modelo de texto auxiliar: https://huggingface.co/ku-nlp/deberta-v2-large-japanese-char-wwm
