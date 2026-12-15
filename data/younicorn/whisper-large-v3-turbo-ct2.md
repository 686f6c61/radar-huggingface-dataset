# Younicorn/whisper-large-v3-turbo-CT2

## Resumen

`whisper-large-v3-turbo-CT2` es una conversión a CTranslate2 del modelo de reconocimiento automático de voz `openai/whisper-large-v3-turbo`, publicada por el usuario Younicorn. Se trata de un modelo de transcripción de audio a texto derivado de la familia Whisper de OpenAI, convertido al formato optimizado de CTranslate2 para reducir el consumo de memoria y acelerar la inferencia tanto en GPU como en CPU.

El repositorio incluye dos carpetas con precisiones distintas (`float16/` e `int8_float16/`) que se pueden cargar con diferentes tipos de cómputo en el momento de la inferencia. El autor reporta mediciones sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con tasas de velocidad de entre 44 y 47 veces el tiempo real en GPU.

Es relevante para desarrolladores que necesiten desplegar transcripción de voz de alta calidad en entornos con recursos limitados, ya que la versión `int8_float16` ocupa la mitad del espacio en disco (820 MB frente a 1.624 MB) con un impacto mínimo en la tasa de error de palabras (WER). El modelo se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (carpeta `float16/`); tipos int8 (carpeta `int8_float16/`) |
| Idiomas soportados | no disponibles (la model card incluye metricas para ingles y frances) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `openai/whisper-large-v3-turbo` de OpenAI a CTranslate2, una librería de inferencia optimizada para modelos transformer. La arquitectura subyacente es la de Whisper, un transformer encoder-decoder diseñado para reconocimiento automático de voz y traducción de voz. El autor no documenta detalles adicionales sobre el entrenamiento original ni sobre el proceso de conversión más allá de la disponibilidad de dos carpetas con precisiones distintas.

La innovación principal de esta publicación es la doble conversión: el repositorio almacena dos modelos (`float16/` e `int8_float16/`) y permite elegir el tipo de cómputo en el momento de la carga. La carpeta `float16/` admite los tipos `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` e `int16` (este último para CPUs Intel); la carpeta `int8_float16/` ocupa la mitad del espacio de descarga y se carga con los tipos int8.

## Capacidades

- Transcripción de audio a texto (speech-to-text) en varios idiomas.
- Medición de calidad reportada por el autor en inglés y francés (tareas `fleurs-en`, `fleurs-fr` y `long-fr`).
- Ejecución en GPU (CUDA) y en CPU.
- Selección flexible del tipo de cómputo en el momento de la carga (float16, bfloat16, int8, float32, int16, etc.).
- No se documentan capacidades de traducción de voz, detección de idioma, marcas de tiempo ni otras funciones de Whisper en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio de reuniones en texto con una velocidad de 44-47 veces el tiempo real en GPU, lo que permite procesar grabaciones largas en minutos.
- Subtitulado automático de vídeo: la conversión a CTranslate2 reduce el uso de memoria (1.405 MB en int8_float16), facilitando el despliegue en servidores modestos para generar subtítulos.
- Atención al cliente con análisis de llamadas: la versión `int8_float16` (820 MB) permite transcribir grabaciones de llamadas en entornos con recursos limitados, con un WER reportado de 7,24 % en inglés y 4,83 % en francés.
- Procesamiento por lotes en CPU: la carpeta `float16/` admite el tipo `int16` para CPUs Intel, lo que permite transcribir audio sin GPU en servidores de bajo coste.
- Integración en pipelines de transcripción en tiempo real: la velocidad de 46,9 veces el tiempo real en GPU con `float16` permite transcripción casi instantánea de audio en streaming.
- Despliegue en dispositivos de borde: el tamaño reducido de la versión cuantizada (820 MB) facilita la ejecución en equipos con GPU de gama media como la RTX 4070 Ti (12 GB) utilizada en las mediciones del autor.

## Benchmarks y rendimiento

El autor reporta métricas de calidad (WER) y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | WER fleurs-en | WER fleurs-fr | WER long-fr | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|---|
| `float16/` | 1.624 MB | 6,89 % | 4,95 % | 9,78 % | 46,9 x tiempo real | 2.397 MB |
| `int8_float16/` | 820 MB | 7,24 % | 4,83 % | 9,98 % | 44,4 x tiempo real | 1.405 MB |

No se han publicado resultados de benchmarks adicionales (como comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2.397 MB en `float16/` y 1.405 MB en `int8_float16/` según las mediciones del autor en carga ligera (lotes más grandes consumen más memoria).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la GPU utilizada en las mediciones; no se documentan otras GPU recomendadas.
- Compatibilidad con GPU de consumo: sí, cabe en una RTX 4070 Ti (12 GB) con amplio margen; no se documentan mediciones en GPU de menor VRAM.
- Opciones de despliegue: CTranslate2 con CUDA o CPU; el tipo `int16` está destinado a CPUs Intel.
- Latencia y throughput: 46,9 veces el tiempo real en GPU con `float16/` y 44,4 veces con `int8_float16/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-CT2 | no disponible | no disponible | WER 6,89 % (en), 4,95 % (fr) | MIT | Hugging Face (CTranslate2) |
| openai/whisper-large-v3-turbo | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros modelos Whisper convertidos a CTranslate2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la conversión.
- Riesgo de alucinación: no se documenta; en modelos Whisper es un riesgo conocido en segmentos de audio con ruido o silencio, pero el autor no lo menciona.
- Limitaciones de idioma: la model card solo reporta métricas para inglés y francés; no se especifica la lista completa de idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; el modelo base es de OpenAI y su licencia original no se detalla en la información disponible.
- Caveats para producción: el repositorio tiene 24 descargas y 0 likes, lo que sugiere un uso muy limitado y poca validación comunitaria. Las mediciones de memoria corresponden a carga ligera; lotes más grandes consumen más memoria. No se documentan pruebas en otros idiomas ni en condiciones de audio adversas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-CT2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
