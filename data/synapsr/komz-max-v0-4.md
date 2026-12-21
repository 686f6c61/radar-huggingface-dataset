# Synapsr/komz-max-v0.4

## Resumen

Komz Max v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`), desarrollado por Synapsr dentro de la familia de modelos Komz. Se construye como un ajuste fino del checkpoint `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton`, que a su vez deriva de Whisper Large-v3-Turbo de OpenAI (809 millones de parámetros, encoder de 128 mel y decoder de 4 capas). El modelo se distribuye ya convertido a CTranslate2 para su uso directo con `faster-whisper`, lo que permite una inferencia muy rápida en GPU.

El problema que resuelve es la transcripción de audio en bretón, un idioma de bajos recursos para el que los modelos ASR genéricos tienen un rendimiento pobre. Komz Max v0.4 se entrenó sobre 301,9 horas de audio en bretón de alta precisión (76,2 h de oro humano más 220 h de radio en bretón de seis emisoras y 6 h en francés), e incluye dos variantes listas para usar: FP16 (1.622,9 MB) e `int8_float16` (819,1 MB) en la subcarpeta `int8/`. La licencia es MIT, lo que facilita su integración en productos comerciales.

Es relevante ahora porque demuestra que es posible obtener WER de un solo dígito en bretón con un modelo de 809M parámetros y velocidad de 66,2× tiempo real en una RTX 5080. No obstante, el propio autor marca esta versión como archivada y recomienda migrar a `Synapsr/komz-max-v1.1` o `v0.5`, que reportan mejoras sustanciales en todos los benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3-Turbo (encoder de 128 mel + decoder de 4 capas) |
| Parámetros totales | 809 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | FP16 (raíz) e `int8_float16` (subcarpeta `int8/`) |
| Idiomas soportados | bretón (`br`), francés (`fr`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con `faster-whisper`) |
| Modelo base | `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton` |
| Tamaño del repositorio | 2,4 GB |
| Librería | `faster-whisper` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper Large-v3-Turbo: un encoder convolucional que procesa espectrogramas de 128 bandas mel y un decoder transformer de 4 capas (frente a las 32 capas del decoder de Whisper Large-v3 completo), lo que reduce el coste computacional manteniendo la calidad de transcripción. El checkpoint se distribuye en formato CTranslate2, lo que elimina la necesidad de conversión previa y permite cargarlo directamente con `WhisperModel("Synapsr/komz-max-v0.4")`.

El entrenamiento se realizó sobre 301,9 horas de audio en bretón: 76,2 horas de "oro humano" de alta precisión procedentes de corpus multi-hablante y de estudio, 220 horas de radio en bretón de seis emisoras (categoría "Tier-1 Platinum") y 6 horas en francés. Los pesos maestros se mantuvieron en FP32 con precisión mixta BF16 (AMP). El autor declara verificación de cero fugas entre entrenamiento y test: `0/410` segmentos de Selaou, `0/1000` de Public Gold y `0/2865` de solapamiento con Common Voice 22. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en bretón con alta precisión (WER de 4,91 % en Common Voice 22 Breton Test en INT8).
- Transcripción bilingüe bretón-francés, con 6 horas de audio en francés incluidas en el entrenamiento.
- Reconocimiento de audio de radio multi-hablante y de estudio (corpus Selaou y radio bretona).
- Inferencia acelerada mediante CTranslate2 y `faster-whisper`, con 66,2× tiempo real en RTX 5080 en FP16.
- Dos variantes de precisión intercambiables sin cambios de código: FP16 (1.622,9 MB) e INT8 (819,1 MB), con precisión prácticamente idéntica.
- Sin bucles de repetición en Common Voice 22 según el autor.
- No soporta tool calling, agentes, visión ni otras modalidades: es un modelo exclusivamente ASR.

## Casos de uso

- **Subtitulado de contenido audiovisual en bretón**: el modelo transcribe audio de programas, documentales o vídeos en bretón con WER de 14,46 % en radio (Selaou Gold) y 5,11 % en voz limpia (Common Voice 22), lo que permite generar subtítulos automáticos con revisión humana ligera.
- **Archivo y digitalización de radio bretona**: con 220 horas de radio de seis emisoras en el entrenamiento, el modelo está específicamente adaptado a locución radiofónica multi-hablante, adecuado para indexar y buscar en archivos históricos de emisoras en bretón.
- **Transcripción de entrevistas y corpus lingüísticos**: para investigadores que documentan el bretón, el modelo ofrece CER de 7,69 % en radio y 1,12 % en voz limpia, suficiente para generar transcripciones utilizables en estudios sociolingüísticos.
- **Asistentes de voz para hablantes de bretón**: integrado vía `faster-whisper` en un pipeline de voz a texto, permite construir interfaces conversacionales en bretón con latencia baja (66,2× RT en RTX 5080) y despliegue en GPU de consumo.
- **Transcripción en tiempo real en emisiones bilingües bretón-francés**: el modelo cubre ambos idiomas, por lo que puede emplearse en programas de radio o televisión que alternan bretón y francés sin cambiar de modelo.
- **Procesamiento por lotes en servidores modestos**: la variante INT8 (819,1 MB) reduce a la mitad el uso de memoria y mantiene o mejora el WER (4,91 % frente a 5,11 % en Common Voice 22), lo que permite desplegar en GPUs de gama media o incluso CPU con CTranslate2.
- **Evaluación comparativa de ASR para lenguas minoritarias**: como referencia reproducible (repositorio archivado con pesos intactos), sirve de línea base para comparar futuros modelos ASR en bretón.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Dataset | WER FP16 | CER FP16 | WER INT8 | CER INT8 |
|---|---:|---:|---:|---:|
| Selaou Gold Breton Radio Test (410 segs) | 14,46 % | 7,69 % | 14,48 % | 7,65 % |
| Public Gold Breton Dev (600 segs) | 46,03 % | 24,14 % | 45,53 % | 24,08 % |
| Mozilla Common Voice 22.0 Breton Test (1.000 segs) | 5,11 % | 1,12 % | 4,91 % | 1,10 % |

El autor compara además con el modelo base `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton` (convertido como `Synapsr/bretagne-whisper-ct2`): en Selaou Gold Radio, Komz Max v0.4 obtiene 14,46 % / 7,69 % frente a 15,10 % / 8,51 % del base; en Public Gold Dev, 45,53 % / 24,08 % en INT8 frente a 52,21 % / 29,79 % del base (mejora de 6,68 puntos de WER).

## Requisitos de hardware

- **VRAM estimada**: aproximadamente 1,7 GB en FP16 y unos 0,9 GB en INT8, según los tamaños de los pesos (1.622,9 MB y 819,1 MB) más el overhead de runtime de CTranslate2.
- **GPU recomendadas**: RTX 5080 (donde el autor mide 66,2× tiempo real en FP16); cualquier GPU NVIDIA con al menos 2 GB de VRAM libre puede ejecutar la variante INT8.
- **GPU de consumo**: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida, aunque con menor throughput.
- **Opciones de despliegue**: `faster-whisper` (librería nativa del modelo), CTranslate2 directamente, y servidores compatibles con `faster-whisper` como WhisperX o contenedores propios. No se distribuye en GGUF ni en formato para `llama.cpp` u Ollama, al no ser un modelo de lenguaje.
- **Latencia y throughput**: 66,2× tiempo real en RTX 5080 en FP16 según el autor; la variante INT8 reduce el tamaño a la mitad con precisión equivalente, aunque no se publica su throughput específico.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER Selaou Gold | WER Public Gold | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Komz Max v0.4 (este) | 809M | br, fr | 14,46 % (FP16) | 45,53 % (INT8) | MIT | Hugging Face, CTranslate2 |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | 809M | br | 15,10 % | 52,21 % | no disponible | Hugging Face |
| Synapsr/komz-max-v0.5 | 809M | br, fr | 14,09 % (Selaou-Expert-Clean, −3,13 pts) | 39,15 % / 37,40 % (full) | MIT | Hugging Face |
| Synapsr/komz-max-v1.1 | no disponible | br, fr | 12,55 % | 33,29 % | MIT | Hugging Face |

La comparativa se limita a la propia familia Komz y al modelo base, ya que no se dispone de datos de otros modelos ASR en bretón en la información proporcionada.

## Limitaciones y advertencias

- **Versión archivada**: el autor marca explícitamente v0.4 como superseded por `Synapsr/komz-max-v0.5` y recomienda `Synapsr/komz-max-v1.1` para proyectos nuevos; el repositorio se mantiene solo por reproducibilidad.
- **WER elevado en Public Gold Dev**: 45,53 % en INT8 y 46,03 % en FP16 sobre 600 segmentos, lo que indica que el rendimiento en audio menos controlado dista mucho del de Common Voice 22 (4,91 %).
- **Cobertura lingüística limitada**: solo bretón y francés; no debe esperarse buen rendimiento en otras lenguas.
- **Riesgo de alucinación en ASR**: como todo modelo Whisper, puede generar texto inventado en segmentos con silencio, ruido o música, aunque el autor declara ausencia de bucles de repetición en Common Voice 22.
- **Sesgo de dominio**: el entrenamiento se concentra en radio bretona y corpus de estudio, por lo que el rendimiento en acentos, dialectos (por ejemplo, Gwenedeg/Vannetais) o audio de baja calidad puede degradarse; el propio autor reporta mejoras de hasta 20,27 puntos de WER en Vannetais en versiones posteriores, lo que sugiere un punto débil en v0.4.
- **Licencia MIT**: sin restricciones para uso comercial, pero el usuario debe cumplir las condiciones de atribución.
- **Dependencia de `faster-whisper`/CTranslate2**: no se ofrecen pesos en safetensors ni GGUF, lo que limita su uso fuera del ecosistema CTranslate2.
- **Datos de benchmarks no verificados**: todos los resultados del `model-index` figuran con `verified: false`, por lo que conviene reproducirlos antes de tomar decisiones de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v0.4
- Versión recomendada v1.1: https://huggingface.co/Synapsr/komz-max-v1.1
- Versión v0.5: https://huggingface.co/Synapsr/komz-max-v0.5
- Colección Komz — Breton Speech-to-Text: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Modelo base: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Conversión del base a CTranslate2: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio `faster-whisper`: https://github.com/SYSTRAN/faster-whisper
