# strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K

## Resumen

SenseVoiceSmall-audio.cpp-GGUF-Q4_K es una cuantización en formato GGUF del modelo de reconocimiento automático del habla SenseVoiceSmall, desarrollado originalmente por FunAudioLLM (equipo vinculado a FunASR y ModelScope) y empaquetado por el usuario strangelab para su uso con el motor audio.cpp. El modelo resuelve transcripción de voz offline en cinco idiomas (mandarín, cantonés, inglés, japonés y coreano) con detección automática de idioma, y está diseñado para ejecutarse íntegramente en CPU sin necesidad de GPU.

Con 233.999.728 parámetros en pesos completos y un archivo cuantizado Q4_K de 138,09 MB, el modelo reduce el peso del Q8_0 oficial (254,21 MB) en 116 MB manteniendo una tasa de error media del 10,28% en FLEURS, frente al 9,70% del Q8_0 y el 11,14% del Q4_0 alternativo de AIRsLight. Es relevante porque permite transcripción multilingüe de bajo coste en dispositivos con recursos limitados, como portátiles Apple Silicon o servidores sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo base SenseVoiceSmall, familia sense_asr) |
| Parámetros totales | 233.999.728 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K (este repositorio); el autor compara además con Q4_0, Q5_0 y Q8_0 de otros repositorios |
| Idiomas soportados | zh (mandarín), yue (cantonés), en, ja, ko |
| Licencia | funasr-model-license-v1.1 (etiquetada como "other") |
| Formato de pesos | GGUF (archivo `sensevoice-small-q4_k-audiocpp-v1.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base SenseVoiceSmall (tipo de encoder, mecanismo de atención, etc.). Se sabe que pertenece a la familia sense_asr del proyecto FunASR y que el pipeline es `automatic-speech-recognition`. El modelo soporta detección automática de idioma y emite etiquetas especiales en la salida, como se observa en el ejemplo de la model card: `<|zh|><|NEUTRAL|><|Speech|><|withitn|>`, es decir, idioma, emoción, tipo de evento acústico y modo de puntuación, además de marcas de tiempo.

El proceso de cuantización a Q4_K se realizó para audio.cpp 0.9.8, con evaluación en CPU sobre la build de macOS Apple Silicon. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en mandarín, cantonés, inglés, japonés y coreano.
- Detección automática de idioma sin configuración previa.
- Emisión de etiquetas de metadatos: idioma, emoción (por ejemplo, NEUTRAL), tipo de evento acústico (por ejemplo, Speech) y modo de puntuación (withitn).
- Generación de marcas de tiempo por segmento (el ejemplo de la model card devuelve 13 entradas de timestamp para un clip en mandarín).
- Salida de texto plano y de palabras con marcas temporales (`--words-out` y `--text-out` en audio.cpp).
- Ejecución en CPU con backend `cpu` y control de hilos (`--threads`).
- No se mencionan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción offline en portátiles Apple Silicon: el archivo de 138 MB se ejecuta con audio.cpp en CPU, lo que permite transcribir reuniones o notas de voz sin conexión y sin GPU.
- Subtitulado de vídeo multilingüe: las marcas de tiempo por segmento y la detección automática de idioma facilitan generar subtítulos en mandarín, cantonés, inglés, japonés o coreano en un solo paso.
- Procesamiento por lotes en servidores sin GPU: al pesar 138 MB y ejecutarse en CPU, se pueden desplegar varias instancias en paralelo en máquinas modestas para transcribir archivos de audio de forma masiva.
- Integración en aplicaciones de escritorio: el formato GGUF y el binario `audiocpp_cli` permiten incrustar transcripción en herramientas locales de toma de notas o dictado.
- Análisis de llamadas o grabaciones de atención al cliente: la emisión de etiquetas de emoción y tipo de evento acústico permite clasificar segmentos de audio además de transcribirlos.
- Pipelines de datos para investigación en ASR: el modelo sirve para preetiquetar corpus de audio en los cinco idiomas soportados antes de un etiquetado humano, reduciendo coste frente a modelos Q8_0 más pesados.
- Transcripción de contenido audiovisual en cantonés y mandarín: el modelo cubre específicamente estas dos variantes, poco habituales en modelos ASR genéricos, con tasas de error del 13,0% y 9,32% respectivamente en Q4_K.

## Benchmarks y rendimiento

Datos declarados por el autor sobre FLEURS test (40 clips por idioma, cinco idiomas, 200 clips en total), ejecutados en audio.cpp 0.9.8 en CPU con detección automática de idioma. Se cuenta edición de palabras en inglés y edición de caracteres en los otros cuatro idiomas.

| Modelo / cuantización | Tamaño | Error medio 5 idiomas | Mandarín CER | Cantonés CER | Inglés WER | Japonés CER | Coreano CER |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este Q4_K | 138,09 MB | 10,28% | 9,32% | 13,00% | 11,15% | 8,06% | 9,85% |
| AIRsLight Q4_0 | 138,09 MB | 11,14% | 9,45% | 13,60% | 12,79% | 8,94% | 10,94% |
| AIRsLight Q5_0 | 167,12 MB | 9,81% | 8,88% | 13,08% | 10,60% | 7,36% | 9,12% |
| Q8_0 oficial | 254,21 MB | 9,70% | 8,88% | 13,15% | 10,38% | 7,27% | 8,81% |

Unidades de referencia: 1577 caracteres en mandarín, 1346 en cantonés, 915 palabras en inglés, 2160 caracteres en japonés y 1929 en coreano. Frente al Q4_0, este Q4_K mejoró 68 clips y empeoró 33. El autor indica que la prueba mide habla leída y no hace afirmaciones sobre velocidad, llamadas telefónicas ni grabaciones largas.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo Q4_K ocupa 138,09 MB en disco y se ejecuta en CPU.
- GPU recomendadas: no aplica para el flujo probado; el autor solo reporta pruebas en CPU sobre macOS Apple Silicon.
- Cabe en cualquier equipo con al menos ~150 MB de RAM libre para los pesos, más el consumo del runtime de audio.cpp.
- Opciones de despliegue: audio.cpp (versión 0.9.8, release `v0.9.8-mr3-acemusic`), con el binario `audiocpp_cli` y los parámetros `--task asr --family sense_asr --backend cpu --threads N`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error medio FLEURS (5 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseVoiceSmall Q4_K (este) | 233.999.728 | no disponible | 10,28% | funasr-model-license-v1.1 | GGUF para audio.cpp |
| SenseVoiceSmall Q4_0 (AIRsLight) | 233.999.728 | no disponible | 11,14% | funasr-model-license-v1.1 | GGUF para audio.cpp |
| SenseVoiceSmall Q5_0 (AIRsLight) | 233.999.728 | no disponible | 9,81% | funasr-model-license-v1.1 | GGUF para audio.cpp |
| SenseVoiceSmall Q8_0 (oficial) | 233.999.728 | no disponible | 9,70% | funasr-model-license-v1.1 | GGUF para audio.cpp |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base, por lo que la comparación relevante es de tamaño frente a precisión. No se dispone de datos de modelos de otra familia en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se limita a habla leída en FLEURS; el autor advierte explícitamente de que no hay afirmaciones sobre velocidad, llamadas telefónicas ni grabaciones largas.
- El error medio sube 0,58 puntos porcentuales respecto al Q8_0 oficial; en cantonés el Q4_K (13,00%) es ligeramente mejor que el Q8_0 (13,15%), pero en el resto de idiomas queda por detrás.
- La licencia funasr-model-license-v1.1 es distinta de las licencias permisivas habituales; conviene revisar sus términos antes de uso comercial.
- Solo cubre cinco idiomas (zh, yue, en, ja, ko); no hay soporte declarado para castellano ni otras lenguas.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción ni comportamiento con audio ruidoso o de baja calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción.
- La model card indica que el gestor de modelos integrado de audio.cpp sigue ofreciendo el Q8_0 oficial, por lo que este Q4_K debe descargarse y pasarse manualmente con `--model`.
- No se han publicado datos sobre longitud máxima de audio procesable ni sobre el consumo de memoria en grabaciones largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/SenseVoiceSmall-audio.cpp-GGUF-Q4_K
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Cuantización Q4_0 y Q5_0 de AIRsLight: https://huggingface.co/AIRsLight/SenseVoiceSmall-GGUF/tree/d6bfce12fb0369874d357e9ebeed012e6349fd25
- Q8_0 oficial para audio.cpp: https://huggingface.co/FunAudioLLM/SenseVoiceSmall-GGUF-audiocpp/tree/5c3fcfe748a8714216bc135476d5863084fddb72
- Release de audio.cpp 0.9.8: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Licencia funasr-model-license-v1.1: https://raw.githubusercontent.com/modelscope/FunASR/58830eca4012644aac0c3218c3ccc7d98f003fda/MODEL_LICENSE
- Clip de ejemplo en mandarín: https://huggingface.co/FunAudioLLM/SenseVoiceSmall/resolve/4fc3c8672be577c524b60dc91b119a70f164ded1/example/zh.mp3
