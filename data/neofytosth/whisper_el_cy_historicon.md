# NeofytosTh/whisper_el_cy_historicon

## Resumen

`whisper_el_cy_historicon` es un ajuste fino de `openai/whisper-large-v3-turbo` orientado al reconocimiento automático del habla (ASR) en griego tal y como se habla en Chipre, combinando dialecto chipriota con griego estándar. Lo publica el usuario NeofytosTh en Hugging Face bajo licencia MIT, con pesos en formato Transformers (safetensors) en la raíz del repositorio y una copia en formato MLX bajo el directorio `mlx/` para Apple Silicon.

El modelo se entrenó sobre el pódcast greco-chipriota *Historicon* (unas 190 episodios, aproximadamente 120 horas de audio troceadas en clips de hasta 28 segundos), mediante LoRA de rango 32 fusionado en el modelo base y promediando tres ejecuciones hermanas. Su relevancia radica en que Whisper large-v3-turbo tiene un rendimiento limitado en variantes dialectales del griego: este ajuste reduce la tasa de error de palabras (WER) de 0,449 a 0,273 en datos del mismo pódcast y de 0,479 a 0,417 en clips humanos de Common Voice el-CY, y conserva alrededor del 60 % de las formas dialectales frente al 25 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptadores LoRA fusionados sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; tamano del repo: 3,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 28 s por clip en entrenamiento; Whisper procesa ventanas de 30 s |
| Tipos de cuantizacion | No disponible (pesos Transformers en safetensors y formato MLX) |
| Idiomas soportados | Griego (`el`), con enfasis en griego chipriota |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers) y MLX en `mlx/` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de ASR, y aplica LoRA de rango 32 y alpha 64 sobre la atención del encoder y del decoder, con tasa de aprendizaje 1e-5 en varias fases de entrenamiento. Los adaptadores se fusionan en el modelo base y los pesos publicados son el promedio de tres ajustes hermanos. El entrenamiento se realizó con MLX en un portátil y no se utilizaron tokens de timestamp.

Los datos proceden de unos 190 episodios del pódcast *Historicon* (aproximadamente 120 horas de voz, cortadas en clips de hasta 28 segundos, más turnos y episodios recuperados en las últimas fases). Un punto crítico es que las transcripciones de referencia son generadas por máquina mediante un servicio comercial de speech-to-text, sin verificación humana, por lo que el modelo puede aprender errores de esas referencias. El audio y las transcripciones de entrenamiento no se han publicado.

## Capacidades

- Reconocimiento automático del habla en griego con cobertura del dialecto chipriota (formas como `τζαι` o `εν`).
- Transcripción de audio conversacional y narrado, con clips de hasta 28 segundos en el flujo recomendado.
- Transcripción de grabaciones largas mediante el script `transcribe_long.py`, que segmenta con Silero VAD por pausas y empaqueta piezas de hasta 28 s.
- Inferencia en Apple Silicon mediante `mlx-whisper`.
- Integración con el pipeline `automatic-speech-recognition` de Transformers.
- No identifica hablantes y no fue entrenado para emitir timestamps.
- No dispone de tool calling, modo razonamiento ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de pódcasts y entrevistas en griego chipriota: el modelo está ajustado exactamente a este dominio, por lo que reduce el WER frente al base en audio conversacional del mismo tipo.
- Archivado de contenido audiovisual chipriota: con `transcribe_long.py` y segmentación por VAD se pueden transcribir episodios completos evitando cortes de palabras en los bordes de ventana.
- Subtitulado y accesibilidad para medios locales: transcripción de audio en griego de Chipre para generar subtítulos que después se revisan manualmente.
- Investigación lingüística sobre el dialecto chipriota: el modelo conserva alrededor del 60 % de las formas dialectales presentes en las referencias, lo que permite estudiar variación dialectal a partir de transcripciones (con cautela por la normalización ortográfica no estandarizada).
- Transcripción en dispositivos Apple Silicon: la copia en formato MLX permite ejecutar la inferencia localmente con `mlx-whisper` sin GPU dedicada.
- Procesamiento de audio de Common Voice el-CY y corpus similares: el modelo mejora el WER de 0,479 a 0,417 en clips humanos de hablantes no vistos, útil para etiquetado asistido de corpus.

## Benchmarks y rendimiento

WER con decodificación greedy; las variantes ortográficas correctas no se cuentan como errores.

| Test | `whisper-large-v3-turbo` | Este modelo |
|---|---|---|
| 400 fragmentos de 4 episodios reservados (mismo pódcast) | 0,449 | 0,273 |
| 250 clips de Common Voice Spontaneous Speech el-CY (3 hablantes, test) | 0,479 | 0,417 |

Advertencias del autor: el primer test usa el mismo pódcast y los mismos presentadores que el entrenamiento, con texto de referencia generado por máquina, y diferencias menores de 0,004 son ruido. El segundo test es el representativo para hablantes no vistos, con una mejora menor (0,06 frente a 0,18). En *Historicon* el modelo conserva aproximadamente el 60 % de las formas dialectales de las referencias frente al 25 % del base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,2 GB y el modelo base es `whisper-large-v3-turbo`, por lo que la inferencia en fp16 requiere aproximadamente 3-4 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: el autor indica entrenamiento con MLX en un portátil y ofrece formato MLX para Apple Silicon; no se especifican modelos de GPU concretos.
- Despliegue: Transformers (`pipeline("automatic-speech-recognition")`), `mlx-whisper` en Apple Silicon y script `transcribe_long.py` para audio largo con Silero VAD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER el-CY (Common Voice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NeofytosTh/whisper_el_cy_historicon` | No disponible (base large-v3-turbo) | Clips de hasta 28 s (script VAD para audio largo) | 0,417 | MIT | Hugging Face (Transformers y MLX) |
| `openai/whisper-large-v3-turbo` | No disponible en la informacion | Ventanas de 30 s | 0,479 | MIT | Hugging Face |
| Otros ajustes de Whisper para griego chipriota | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ajustado a un único pódcast con pocos hablantes recurrentes y vocabulario de historia y cultura popular; la mejora esperada en otras voces, ruido y temáticas es menor.
- Las transcripciones de referencia de entrenamiento son generadas por máquina y no verificadas por humanos, por lo que el modelo puede heredar sus errores.
- La ortografía del dialecto no está estandarizada; el modelo escribe formas dialectales en una de varias grafías válidas.
- Como otros modelos Whisper, puede alucinar texto sobre música o silencio y repetirse en entradas muy largas; se recomienda usar el script basado en pausas y revisar la salida.
- Nombres y términos en alfabeto latino se escriben de forma inconsistente en griego o latín; los números pueden aparecer como dígitos o palabras.
- No identifica hablantes y no fue entrenado para emitir timestamps.
- El flujo largo nativo de Whisper (ventanas de 30 s con búsqueda por timestamps) corta palabras en los bordes; el enfoque por pausas fue aproximadamente 0,016 WER mejor en episodios completos.
- Licencia MIT, igual que Whisper; hereda los sesgos de Whisper y del pódcast de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/NeofytosTh/whisper_el_cy_historicon
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Common Voice Spontaneous Speech el-CY: https://commonvoice.mozilla.org/
