# NeoNekooo/fairy-gpt-sovits

## Resumen

FAIRY GPT-SoVITS v2 es un modelo de clonación de voz y síntesis de habla (text-to-speech) afinado por el usuario NeoNekooo sobre la arquitectura GPT-SoVITS v2. Se trata de un ajuste fino de un personaje concreto, denominado Fairy, entrenado exclusivamente con 1133 clips de audio en inglés (95,71 minutos, 1,60 horas) extraídos de un videojuego y publicados en el dataset `NeoNekooo/fairy-zzz-en-speech`. No es un modelo de lenguaje general, sino un par de pesos acústicos y semánticos para el pipeline GPT-SoVITS.

El modelo combina dos componentes: un módulo SoVITS (`s2_train`, acústico tipo VITS) y un módulo GPT Text2Semantic (`s1_train`) que convierte texto en tokens semánticos antes de la síntesis. El entrenamiento se realizó en Google Colab sobre una GPU Tesla T4 con `batch_size=4`, y la inferencia recomendada es en FP32 (`is_half = False`). El repositorio ocupa 0,5 GB e incluye los pesos `.ckpt` y `.pth`, audio de referencia (`ref.wav`), su transcripción (`ref.txt`), metadatos de entrenamiento y 32 clips de muestra.

Su relevancia es acotada: sirve como ejemplo práctico de ajuste fino de GPT-SoVITS para una voz de personaje y como material de investigación sobre clonación de voz con pocos datos. La licencia es "other" y el autor restringe explícitamente el uso a fines personales, educativos y de investigación no comercial, dado que el audio proviene de un videojuego con derechos de autor de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2 (SoVITS acústico tipo VITS + GPT Text2Semantic) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible; inferencia recomendada en FP32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (uso personal, educativo y de investigación no comercial) |
| Formato de pesos | `.ckpt` (GPT Text2Semantic) y `.pth` (SoVITS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-SoVITS v2, que encadena un módulo GPT Text2Semantic (pesos `zzz_fairy_en-e8.ckpt`) y un módulo acústico SoVITS tipo VITS (pesos `zzz_fairy_en_e8_s2288.pth`). El primero transforma el texto de entrada en tokens semánticos y el segundo sintetiza la forma de onda condicionada por un audio de referencia y su transcripción. El ajuste se realizó con `s2_train` para SoVITS y `s1_train` para el GPT, con `batch_size=4` sobre una Tesla T4 de Google Colab.

El conjunto de entrenamiento consta de 1133 clips limpios que suman 95,71 minutos (1,60 horas) de audio en inglés procedente de un videojuego. El autor indica que los pesos liberados corresponden a los mejores checkpoints guardados (hasta época 8 en SoVITS y 12 en GPT), seleccionados automáticamente según la claridad con la que un modelo Whisper transcribía un conjunto de frases de prueba. Esa métrica mide inteligibilidad, no similitud de voz. No se documentan detalles sobre el volumen total de tokens, la composición exacta del dataset ni el uso de RLHF o DPO, que en un modelo TTS no aplican del mismo modo.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Clonación de voz de un único personaje (Fairy) condicionada por un audio de referencia (`ref.wav`) y su transcripción (`ref.txt`).
- Control de velocidad mediante `speed_factor` y segmentación de texto con `text_split_method` (recomendado `cut5`).
- Ajuste de muestreo para controlar variabilidad y repetición (`top_k`, `top_p`, `temperature`, `repetition_penalty`).
- Generación de locuciones cortas, medias y largas (las muestras publicadas incluyen desde palabras sueltas hasta frases largas).
- No soporta tool calling, function calling, agentes, razonamiento multi-turno ni capacidades multimodales de visión o audio de entrada más allá del audio de referencia.

## Casos de uso

- Doblaje y localización de contenido de fans: el modelo permite generar líneas en inglés con la voz del personaje a partir de guiones de texto, usando `ref.wav` como referencia de timbre y `ref.txt` como transcripción.
- Prototipado de voces para videojuegos independientes: sirve para generar bocetos de diálogo antes de contratar actores de voz, con la salvedad de que la licencia impide uso comercial.
- Investigación en clonación de voz con pocos datos: el repositorio documenta el pipeline completo (dataset, hiperparámetros, checkpoints y muestras) y permite reproducir el ajuste fino en una T4.
- Generación de audiolibros o narraciones no comerciales: con `text_split_method = "cut5"` y `speed_factor = 1.0` puede sintetizar párrafos largos divididos en segmentos.
- Accesibilidad y lectura en voz alta: integrable en scripts Python mediante `GPT_SoVITS.TTS_infer_pack.TTS` para leer texto en inglés con una voz concreta.
- Evaluación comparativa de arquitecturas TTS: al ser un ajuste fino de GPT-SoVITS v2, sirve como caso de estudio para medir inteligibilidad (validación con Whisper) frente a similitud de voz.
- Creación de mods y contenido derivado no comercial: útil para sustituir o ampliar líneas de voz de un personaje en proyectos de la comunidad, respetando la restricción de no monetizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una validación cualitativa: las muestras se conservaron si superaban una coincidencia de transcripción Whisper mayor o igual a 0,92, y los checkpoints se eligieron por claridad de lectura automática, no por similitud de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB y la inferencia en FP32 es ligera, por lo que cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: Tesla T4 de Google Colab, con `batch_size=4`.
- GPU recomendadas para inferencia: cualquier GPU NVIDIA con CUDA; una RTX 3060 o superior es suficiente para FP32 según el tamaño del modelo.
- Cabe en GPU de consumo: sí, el entrenamiento se realizó en una T4 y la inferencia en FP32 no requiere hardware de gama alta.
- Opciones de despliegue: el pipeline oficial de GPT-SoVITS en Python (`GPT_SoVITS.TTS_infer_pack.TTS`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAIRY GPT-SoVITS v2 | TTS / clonación de voz (GPT-SoVITS v2) | en | 1133 clips, 95,71 min | other (no comercial) | Hugging Face |
| GPT-SoVITS v2 base | TTS / clonación de voz | multiidioma (según versión base) | no disponible en esta ficha | según repositorio original | no disponible en esta ficha |
| Alternativas TTS de código abierto (p. ej. XTTS, Bark) | TTS / clonación de voz | multiidioma | no disponible en esta ficha | según cada proyecto | no disponible en esta ficha |

No se dispone de datos de benchmarks ni de parámetros comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia "other" con restricción explícita a uso personal, educativo y de investigación no comercial; prohibido vender, redistribuir comercialmente o monetizar las salidas.
- El audio de entrenamiento proviene de un videojuego y los personajes, voces, guiones y marcas pertenecen a sus titulares; riesgo legal en cualquier uso más allá del personal.
- Modelo de un solo personaje y un solo idioma (inglés); no generaliza a otras voces ni a otros idiomas.
- Entrenado con solo 1,60 horas de audio, lo que limita la cobertura fonética y la robustez ante texto fuera de dominio.
- La selección de checkpoints se basó en inteligibilidad medida con Whisper, no en similitud de voz; la calidad del timbre debe evaluarse a oído.
- Riesgo de artefactos, pronunciación incorrecta y variabilidad en frases largas; se recomienda segmentar con `cut5` y `speed_factor = 1.0`.
- Inferencia recomendada en FP32 (`is_half = False`); el uso en FP16 puede degradar la calidad según el autor.
- No apto para producción comercial ni para suplantación de identidad; requiere consentimiento y cumplimiento normativo en cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoNekooo/fairy-gpt-sovits
- Dataset de entrenamiento: https://huggingface.co/datasets/NeoNekooo/fairy-zzz-en-speech
- Muestras de audio: https://huggingface.co/NeoNekooo/fairy-gpt-sovits/resolve/main/gpt-sovits/fairy/samples/01_en_long.wav (y resto de archivos en `gpt-sovits/fairy/samples/`)
- Pesos GPT Text2Semantic: `gpt-sovits/fairy/zzz_fairy_en-e8.ckpt`
- Pesos SoVITS: `gpt-sovits/fairy/zzz_fairy_en_e8_s2288.pth`
- Audio y transcripción de referencia: `gpt-sovits/fairy/ref.wav` y `gpt-sovits/fairy/ref.txt`
- Metadatos de entrenamiento: `gpt-sovits/fairy/training_meta.json`
