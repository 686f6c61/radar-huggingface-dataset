# rishikksh20/olmicro-audio-tts

## Resumen

OLMicro Audio TTS es un modelo de síntesis de voz en inglés desarrollado por el usuario de Hugging Face rishikksh20, que adapta el modelo de lenguaje Ai2 OLMicro 450M a la generación de habla. El proyecto se presenta como una prueba de concepto de investigación entrenada con un presupuesto de cómputo muy reducido: una única GPU RTX 4060 de 8 GB de VRAM. El checkpoint publicado (`tts_adapt`, paso 78.918) tiene 477.129.408 parámetros y genera audio mono a 24 kHz.

El modelo combina tres componentes: el backbone de habla OLMicro 450M (que mezcla Gated DeltaNet de atención lineal con atención completa), el códec de audio Kyutai Mimi (8 codebooks a 12,5 frames por segundo) para codificar y decodificar la señal de voz, y un encoder de hablante SpeechBrain ECAPA-TDNN que extrae embeddings de 192 dimensiones para el condicionamiento por voz. La licencia es Apache 2.0 y el entrenamiento sigue en curso, por lo que la calidad de primera pasada es variable.

Su relevancia radica en demostrar que es posible adaptar un modelo de lenguaje de ~450M a TTS con recursos de consumo, lo que lo convierte en una referencia útil para investigacion de bajo presupuesto y para experimentos reproducibles mediante revisiones fijadas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone OLMicro 450M (Gated DeltaNet de atención lineal + atención completa) con códec Mimi y encoder ECAPA-TDNN |
| Parametros totales | 477.129.408 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB), código custom de Transformers |
| Frecuencia de salida | 24 kHz mono |
| Representación de audio | Mimi, 8 codebooks, 12,5 frames/s |
| Checkpoint | `tts_adapt`, paso 78.918 |

## Arquitectura y entrenamiento

El modelo parte de `allenai/olmicro-450m-base` y lo adapta a síntesis de voz mediante fine-tuning. El backbone combina Gated DeltaNet (atención lineal) con capas de atención completa, lo que permite manejar secuencias de audio codificadas en frames de Mimi. La voz se representa como ocho índices de codebook por frame a 12,5 frames por segundo, y el códec Mimi se encarga de reconstruir la forma de onda. El condicionamiento de hablante se obtiene con ECAPA-TDNN de SpeechBrain, que produce un embedding normalizado de 192 dimensiones.

El entrenamiento se realizó sobre los datasets `mythicinfinity/libritts_r` y `humanify/HiFiTTS-2-1k-hour` (el autor menciona 343.740 filas de entrenamiento de HiFiTTS-2 verificadas). Se entrenó en una RTX 4060 de 8 GB, lo que sitúa el proyecto en el terreno de la investigación con presupuesto mínimo. El modelo soporta cuatro modos de voz (incluido `U` para generación solo desde texto y `F` como condicionamiento completo por defecto) y ofrece decodificación especulativa y muestreo con conciencia de repetición (`ras`). El autor advierte que el entrenamiento continúa y recomienda fijar una revisión del Hub para reproducir experimentos.

## Capacidades

- Síntesis de voz en inglés a 24 kHz mono.
- Condicionamiento por voz mediante embedding de hablante (modos S y F) y generación solo desde texto (modo U).
- Decodificación especulativa y muestreo con conciencia de repetición para mitigar bucles.
- Inferencia en CPU con PyTorch y torchaudio, además de GPU.
- Integración con la librería Transformers mediante código custom (`trust_remote_code`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Investigación en TTS de bajo presupuesto: sirve como base reproducible para estudiar adaptación de modelos de lenguaje a voz con una sola GPU de consumo, fijando revisiones del Hub para comparar experimentos.
- Generación de voz con clonación ligera: los modos S y F permiten condicionar la voz con un WAV de referencia y su transcripción, útil para prototipos de locución personalizada.
- Audiolibros y narración de pruebas: con contexto de 2.048 posiciones y salida a 24 kHz, puede generar frases y párrafos cortos para validar pipelines de narración antes de escalar a modelos mayores.
- Evaluación de decodificación especulativa: el modelo expone variantes normal, especulativa y `ras`, lo que permite medir latencia y calidad en entornos de investigación.
- Integración en prototipos con Transformers: al cargarse con `AutoModel` y `AutoTokenizer`, se puede insertar en demos de Gradio o notebooks (el autor publica un Colab) para pruebas de concepto.
- Generación de datasets sintéticos de voz: útil para aumentar corpus de entrenamiento en inglés con voces controladas, siempre que se revise la calidad de cada muestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo incluye ejemplos de escucha comparando decodificación normal, especulativa y con conciencia de repetición, sin métricas objetivas (MOS, WER ni latencias medidas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,9 GB en safetensors, por lo que en fp32 rondaría los 2 GB de pesos más overhead del códec Mimi y del encoder ECAPA-TDNN.
- GPU recomendadas: el entrenamiento se hizo en una RTX 4060 de 8 GB; para inferencia cabe en GPUs de consumo con 8 GB o más.
- Cabe en GPU de consumo: sí, según el propio autor (RTX 4060 de 8 GB para entrenamiento).
- Opciones de despliegue: Transformers con código custom (`trust_remote_code=True`), PyTorch + torchaudio en CPU o GPU, SpeechBrain para el encoder de hablante, soundfile/scipy para escritura de audio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OLMicro Audio TTS (este) | 477 M | 2.048 posiciones | Apache 2.0 | Hugging Face, código custom |
| Ai2 OLMicro 450M base | ~450 M | No disponible | No disponible en la información | Hugging Face |
| Kyutai Mimi (códec) | No disponible | No disponible | No disponible en la información | Hugging Face (`kyutai/mimi`) |
| SpeechBrain ECAPA-TDNN | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas de calidad con otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de investigación en curso: la calidad de primera pasada varía y el autor recomienda fijar revisiones del Hub para reproducir resultados.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de repeticiones y errores de tokenización: el autor menciona que en una prueba se deletreó "one hundred" y se dividieron palabras en unidades del tokenizador.
- El prompt WAV es una reconstrucción de Mimi; recodificarlo puede producir códigos distintos y afectar la consistencia.
- Requiere `trust_remote_code=True` con código custom de Transformers; el autor aconseja revisar la implementación antes de habilitarlo.
- El etiquetado de hablante proviene del ID de grabación y no permite establecer identidad entre corpus distintos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación sin benchmarks publicados, no hay garantías de calidad en producción.
- No se documentan cuantizaciones ni soporte para motores de inferencia optimizados (vLLM, llama.cpp), lo que limita el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishikksh20/olmicro-audio-tts
- Modelo base: https://huggingface.co/allenai/olmicro-450m-base
- Códec Mimi: https://huggingface.co/kyutai/mimi
- Encoder de hablante: https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
- Notebook de inferencia en Colab: https://colab.research.google.com/drive/17nctP8o7bSyDLEtoljKJ93ysVmbMxWGx?usp=sharing
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset HiFiTTS-2: https://huggingface.co/datasets/humanify/HiFiTTS-2-1k-hour
- Guía de fine-tuning (TRAINING.md en el repo): https://huggingface.co/rishikksh20/olmicro-audio-tts/blob/main/TRAINING.md
- Implementación custom (modeling_olmicro_audio.py): https://huggingface.co/rishikksh20/olmicro-audio-tts/blob/main/modeling_olmicro_audio.py
