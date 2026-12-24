# projectlosangeles/pianoear

## Resumen

PianoEAR es un sintetizador neuronal de piano que convierte ficheros MIDI en audio estereo de alta fidelidad (WAV), tanto crudo como masterizado. Lo desarrolla Project Los Angeles (Aleksandr Sigalov) y se publica en Hugging Face bajo licencia Apache 2.0. El modelo se construye sobre el vocoder musical epsar VAE2 del EAR Lab, empleado aquí como decodificador neuronal del audio, y se afina para el dominio concreto de la síntesis expresiva de piano a partir de secuencias MIDI.

La propuesta técnica consiste en renderizar interpretaciones de piano, incluyendo matices como dinámica, articulación y pedal, sin depender de una biblioteca de muestras ni de un soundfont tradicional. Está orientado a pipelines de generación musical, investigación en síntesis neuronal y demostraciones interactivas mediante una Space de Hugging Face.

El repositorio ocupa aproximadamente 1,1 GB, la model card no aporta conteo de parámetros ni longitud de contexto, y el modelo se distribuye como checkpoints PyTorch propios del paquete `pianoear` (ficheros `.pt`), no como safetensors o GGUF. Es relevante por ser una alternativa neuronal directa a los sintetizadores basados en muestras para renderizado de MIDI de piano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (vocoder neuronal VAE a partir de EAR VAE2, más un modelo neural de renderizado MIDI) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.pt`), cargados mediante `pianoear` |

## Arquitectura y entrenamiento

La arquitectura completa no está documentada en la model card. Lo que sí se indica es que PianoEAR se construye como un modelo derivado (fine-tune) de `earlab/EAR_VAE2`, descrito por el autor como un vocoder musical VAE de última generación, y que el sistema se carga con dos checkpoints explícitos (`checkpoint` y `weights`) en la API: un checkpoint propio del renderizador y los pesos `ear_vae2.pt` del decodificador. El repositorio incluye un notebook de entrenamiento y otro de inferencia, además de un encoder basado en `z-transformers`.

Los datasets de entrenamiento citados son MAESTRO v3.0.0 (versión publicada por el propio autor en Hugging Face), PianoVAM v1 y SMD (Zenodo, registro 24585449). La model card no detalla número de tokens, composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor señala que el proyecto se desarrolló con asistencia del modelo OpenAI Astra 6.3, un dato que conviene tener presente al evaluar reproducibilidad.

## Capacidades

- Renderizado de MIDI a audio de piano estereo en alta fidelidad (WAV).
- Generación de salida cruda y salida masterizada mediante la función `master_audio`.
- Síntesis expresiva: títulos de la card como "expressive piano" y "piano performance"; la API trabaja con puntuaciones MIDI con notas, tiempos e intensidades (por ejemplo `["note", 0, 480, 0, 60, 92]`).
- Control de pedal: el paquete incluye variantes de configuración como `enhanced_no_pedals`.
- Renderizado de interpretaciones largas y por lotes, con opciones de `return_audio=False` y `disk=True` para evitar cargar las formas de onda en memoria.
- Renderizado determinista por semilla (`seed=42` en `render_score`).
- Retroalimentación de latentes en la inferencia (`return_latents=True`).
- Acceso a representación latente de audio, útil para experimentos posteriores.
- Ejecución en CPU y en GPU (`device="auto"`, `device="cpu"`), con modo de compilación configurable (`compile_mode="eager"`).
- Capacidades lingüísticas natas: no aplica; no es un modelo de lenguaje, aunque los textos y etiquetas del repositorio están en inglés.

## Casos de uso

- Renderizado de interpretaciones de piano para producción musical: el modelo convierte ficheros MIDI en audio estereo masterizado, lo que permite a un compositor obtener una maqueta de calidad sin cargar bibliotecas de muestras de varios gigabytes.
- Generación automática de música a partir de un modelo de lenguaje o de un pipeline de composición: un sistema que produzca MIDI puede encadenar directamente PianoEAR como etapa final de audio, con la ventaja de disponer de API de Python sencilla (`synthesize()` en una línea).
- Investigación en síntesis neuronal de audio: el acceso a latentes (`return_latents=True`) permite analizar representaciones intermedias, comparar timbres y entrenar modelos derivados.
- Demostraciones interactivas y espacios de Hugging Face: la existencia de una Space oficial y de una API ligera facilita publicar ejemplos reproducibles de interpretaciones sintéticas.
- Evaluación de datasets MIDI o cuerpos de partituras: dada la capacidad de renderizar interpretaciones largas con `disk=True` y de reutilizar el renderizador, el modelo sirve para auditar conjuntos de datos tocando las piezas y detectando problemas de codificación.
- Educación musical y análisis: generar versiones sonoras de partituras simbólicas permite escuchar, revisar y comparar interpretaciones sin necesidad de un instrumento físico ni de hardware de samples.
- Prototipado en CI o pruebas automatizadas de audio: la dependencia es instalable con pip y admite CPU, por lo que puede integrarse en pruebas que verifiquen que una cadena de composición produce audio válido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye la métrica declarada `accuracy` en los metadatos, sin cifras. Tampoco hay comparativas numéricas con otros sintetizadores neuronales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 1,1 GB, por lo que el espacio de pesos es moderado y cabe con holgura en tarjetas de consumo actuales.
- GPU recomendadas: no disponibles. La API soporta `device="auto"` y `device="cpu"`, aunque la card no enumera modelos concretos.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño de los checkpoints, aunque no se especifica un límite mínimo de VRAM.
- Opciones de despliegue: paquete `pianoear` en Python (con instalación desde PyPI o desde la fuente GitHub) y notebooks de Hugging Face. No se describen despliegues con `llama.cpp`, vLLM ni TGI, que no son aplicables a un vocoder de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PianoEAR | Sintetizador neuronal de piano MIDI a audio | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face y GitHub |
| epsar VAE2 (`earlab/EAR_VAE2`) | Vocoder musical VAE (base de PianoEAR) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face y GitHub |
| Sintetizadores basados en soundfont o muestras | Basados en samples | no aplica | no aplica | no aplica | Variable | Amplio |
| Otros sintetizadores neuronales de piano | Neuronal | no disponible en la información | no disponible | no disponible en la información | Variable | Variable |

Los datos para comparar con otras alternativas neuronales concretas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y orientado al dominio del piano; no se describe soporte para otros instrumentos.
- La información sobre arquitectura, parámetros, contexto y cuantizaciones no está publicada, lo que dificulta la evaluación independiente y la comparación.
- No existen benchmarks publicados; la calidad del resultado debe evaluarse escuchando las muestras del autor en SoundCloud.
- Riesgo de artefactos o alucinaciones acústicas propio de los vocoders neuronales, sin cuantificación disponible.
- La card menciona soporte lingüístico solo para inglés, aunque la aplicación es audio y no texto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los datos de entrenamiento (MAESTRO, PianoVAM y SMD) y del modelo base EAR VAE2, cuya licencia no está detallada en esta información.
- La generación del código se describe como "vibe-coded" con asistencia de un modelo de lenguaje; conviene auditar el código antes de llevarlo a producción.
- No hay documentación sobre cuantizaciones ni sobre despliegue en entornos de alta concurrencia o latencia estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectlosangeles/pianoear
- Repositorio GitHub del proyecto: https://github.com/asigalov61/pianoear
- Space de demostración: https://huggingface.co/spaces/projectlosangeles/PianoEAR
- Modelo base epsar VAE2 en Hugging Face: https://huggingface.co/earlab/EAR_VAE2
- Repositorio GitHub de epsar VAE2: https://github.com/Eps-Acoustic-Revolution-Lab/EAR_VAE2
- Organización EAR Lab en GitHub: https://github.com/Eps-Acoustic-Revolution-Lab
- Encoder `z-transformers`: https://github.com/asigalov61/z-transformers
- Dataset MAESTRO v3.0.0: https://huggingface.co/datasets/projectlosangeles/maestro-v3.0.0
- Dataset PianoVAM: https://huggingface.co/datasets/PianoVAM/PianoVAM_v1
- Dataset SMD: https://zenodo.org/records/24585449
- Muestras de audio masterizadas: https://soundcloud.com/aleksandr-sigalov-61/sets/pianoear
- Muestras de audio crudas: https://soundcloud.com/aleksandr-sigalov-61/sets/pianoear-enhanced
- Biblioteca MIDI.py: https://peterbillam.gitlab.io/miditools/free/MIDI.py
- Notebook de entrenamiento: https://huggingface.co/projectlosangeles/pianoear/blob/main/notebooks/PianoEAR_Training_Notebook.ipynb
- Notebook de inferencia: https://huggingface.co/projectlosangeles/pianoear/blob/main/notebooks/PianoEAR_Inference_Notebook.ipynb
