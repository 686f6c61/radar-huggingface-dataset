# vincentlalo/amadeus-kurisu-sbv2

## Resumen

amadeus-kurisu-sbv2 es un checkpoint de síntesis de voz (text-to-speech) de la familia Style-Bert-VITS2 en su variante JP-Extra, afinado por el usuario vincentlalo para reproducir la voz del personaje Makise Kurisu. El modelo parte del checkpoint base litagin/Style-Bert-VITS2-2.0-base-JP-Extra y ha sido entrenado con el pipeline de datos amadeus/voice a partir de un conjunto de 1.657 enunciados (126,4 minutos de audio a 44,1 kHz en mono).

No es un modelo de lenguaje general: es un modelo acústico que convierte texto japonés en audio, condicionado por un vector de estilo y por un codificador de texto BERT japonés (ku-nlp/deberta-v2-large-japanese-char-wwm). Su relevancia es acotada: se trata de un checkpoint de fans, con 53 descargas y 1 me gusta, publicado en diciembre de 2026, pensado para experimentación personal y educativa en investigación sobre TTS.

La licencia restringe el uso a fines no comerciales y de investigación, e incluye una advertencia explícita sobre derechos de propiedad intelectual del personaje y de la actriz de doblaje original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Style-Bert-VITS2 (variante JP-Extra) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | non-commercial-research-only (licencia "other") |
| Formato de pesos | safetensors (kurisu_e20_s8340.safetensors) más config.json y style_vectors.npy |
| Checkpoint | kurisu_e20_s8340.safetensors (20 épocas, 8.340 pasos) |
| Frecuencia de audio del dataset | 44,1 kHz mono |
| Tamano del repositorio | 0,3 GB |
| Estilos | 1 (Neutral) |
| Hardware de entrenamiento | Kaggle NVIDIA Tesla T4, batch_size=4 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Style-Bert-VITS2, un sistema de TTS basado en VITS2 con condicionamiento de estilo y representaciones de texto extraídas de un codificador BERT. La variante JP-Extra emplea el modelo ku-nlp/deberta-v2-large-japanese-char-wwm como codificador de texto para japonés a nivel de carácter, lo que permite manejar la escritura japonesa sin depender de un analizador morfológico externo. No hay datos públicos sobre el número de parámetros del checkpoint en la información disponible.

El ajuste fino se realizó sobre el checkpoint base litagin/Style-Bert-VITS2-2.0-base-JP-Extra con el conjunto de datos "kurisu" de nivel GOLD: 1.657 enunciados que suman 7.583,72 segundos (126,4 minutos) en mono a 44,1 kHz. El preprocesado incluyó segmentación por energía, ajuste a cruces por cero, fundido de coseno alzado y normalización de pico. El entrenamiento se llevó a cabo en una Tesla T4 de Kaggle con batch_size=4 durante 20 épocas y 8.340 pasos. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa. El resultado es un único vector de estilo extraído (Neutral).

## Capacidades

- Síntesis de voz en japonés a partir de texto (pipeline text-to-speech).
- Condicionamiento por estilo mediante vector de estilo, aunque el checkpoint solo incluye el estilo por defecto Neutral.
- Prosodia y entonación controladas implícitamente por el codificador BERT de caracteres japonés.
- Generación de audio en formato de onda a 44,1 kHz mediante la librería Style-Bert-VITS2.
- Carga mediante la clase TTSModel de Style-Bert-VITS2 con device="cuda".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: no es un modelo de lenguaje.
- No soporta visión, audio de entrada ni idiomas distintos del japonés.

## Casos de uso

- Doblaje de fans y proyectos personales sin ánimo de lucro: el modelo permite generar líneas de voz del personaje para vídeos o visual novels amateur, siempre que se respete la restricción de uso no comercial.
- Investigación en TTS: sirve como caso de estudio de ajuste fino de Style-Bert-VITS2 sobre un dataset pequeño (126,4 minutos) y de la influencia de la segmentación por energía en la calidad del habla.
- Evaluación de pipelines de datos de voz: el repositorio documenta el pipeline amadeus/voice y el preprocesado aplicado, útil para comparar métodos de segmentación y normalización.
- Pruebas de integración con la librería Style-Bert-VITS2: permite verificar la carga de checkpoints safetensors con config.json y style_vectors.npy en entornos CUDA.
- Generación de voces para prototipos educativos de japonés: frases cortas en japonés para materiales de aprendizaje, con la advertencia de que la calidad puede degradarse con préstamos ingleses.
- Benchmark de referencia para comparar checkpoints JP-Extra: al ser un checkpoint pequeño y con metadata detallada (épocas, pasos, dataset), facilita comparaciones reproducibles entre ajustes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,3 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo, aunque el codificador BERT japonés (deberta-v2-large) añade memoria adicional.
- GPU recomendadas: el autor entrenó en una NVIDIA Tesla T4 con batch_size=4; para inferencia se indica device="cuda" en el ejemplo de uso.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con varios GB de VRAM (el tamaño del repo es de 0,3 GB), aunque no se documentan requisitos mínimos exactos.
- Opciones de despliegue: librería Style-Bert-VITS2 (Python) mediante TTSModel; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Estilos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amadeus-kurisu-sbv2 | Style-Bert-VITS2 (JP-Extra) | ja | 1 (Neutral) | non-commercial-research-only | Hugging Face, 53 descargas |
| litagin/Style-Bert-VITS2-2.0-base-JP-Extra | Style-Bert-VITS2 (JP-Extra) | ja | no disponible | AGPL-3.0 | Hugging Face (modelo base) |
| Style-Bert-VITS2 (librería, litagin02) | Style-Bert-VITS2 | ja y otros según checkpoint | variable | AGPL-3.0 | GitHub |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros checkpoints afinados, por lo que la comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- Idioma único: solo japonés; los préstamos ingleses o el cambio de idioma en una misma frase pueden degradar la pronunciación.
- Estilo único: el checkpoint solo incluye el estilo Neutral; no hay control multi-emoción.
- Licencia restrictiva: uso no comercial y de investigación únicamente; prohibida cualquier monetización o redistribución comercial.
- Propiedad intelectual: el autor no posee derechos sobre el personaje, la obra original ni la voz de la actriz de doblaje; todos los derechos pertenecen a sus titulares.
- Usos prohibidos: no se permite suplantar a personas reales o actrices de doblaje, ni generar contenido engañoso, fraudulento, difamatorio, de odio, político, NSFW o ilegal.
- Sin garantías: el modelo se proporciona "tal cual"; el usuario asume toda la responsabilidad sobre las salidas generadas.
- Riesgo de alucinación acústica: al ser un modelo generativo de audio, puede producir artefactos o prosodia incorrecta en textos fuera de dominio; no se documentan métricas de calidad objetivas.
- Política de retirada: los titulares de derechos pueden solicitar la eliminación del repositorio mediante la pestaña Community.
- Dependencias: requiere la librería Style-Bert-VITS2 y el codificador ku-nlp/deberta-v2-large-japanese-char-wwm, con la licencia AGPL-3.0 del modelo base, lo que puede condicionar su integración en productos.

## Enlaces

- Hugging Face: https://huggingface.co/vincentlalo/amadeus-kurisu-sbv2
- Modelo base: https://huggingface.co/litagin/Style-Bert-VITS2-2.0-base-JP-Extra
- Librería Style-Bert-VITS2: https://github.com/litagin02/Style-Bert-VITS2
- Bert-VITS2 (Fish Audio): https://github.com/fishaudio/Bert-VITS2
- Codificador de texto: https://huggingface.co/ku-nlp/deberta-v2-large-japanese-char-wwm
- Licencia y créditos (referencia del README): https://huggingface.co/vincentlalo/makise-kurisu-sbv2#license-credits--disclaimer
