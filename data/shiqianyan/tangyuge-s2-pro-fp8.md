# shiqianyan/TangYuGe-S2-Pro-FP8

## Resumen

TangYuGe-S2-Pro-FP8 es la versión cuantizada en FP8 del modelo de síntesis de voz TangYuGe-S2-Pro, un ajuste fino del sistema FishAudio S2 Pro especializado en clonación de voz few-shot para chino mandarín. Lo desarrolla el usuario shiqianyan y está orientado a la generación de voces de personaje con estética de anime y galgame, tomando como referencia la voz del personaje Tang Yuge. El modelo resuelve el problema de producir habla en chino con un timbre concreto y consistente a partir de una muestra de referencia corta, sin necesidad de reentrenamiento.

La relevancia de este repositorio concreto es la eficiencia: los pesos se almacenan de forma nativa en FP8 (torchao Float8, formato e4m3) en un `model.pth` de unos 5,1 GB, aproximadamente el 30 % del modelo en precisión completa, mientras que el codec DAC se mantiene en precisión completa con unos 1,9 GB. Según la model card, la similitud de altavoz se mantiene en el 100,2 % respecto a la versión completa (0,7945 frente a 0,7932), lo que lo convierte en la versión recomendada para uso diario.

La arquitectura subyacente es la de Fish Speech S2 Pro, un sistema de TTS con LLM autorregresivo y codec de audio neuronal (DAC) a 44,1 kHz. El modelo solo soporta chino y se distribuye bajo la Fish Audio Research License, restringida a investigación y uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fish Speech S2 Pro: LLM autorregresivo (dual_ar) con codec de audio DAC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio recomendada de 10 a 30 segundos) |
| Tipos de cuantizacion | FP8 nativo (e4m3, torchao `Float8WeightOnlyConfig`, escala por tensor); codec en precision completa |
| Idiomas soportados | chino (mandarin) |
| Licencia | Fish Audio Research License (investigacion y uso no comercial) |
| Formato de pesos | `model.pth` (FP8 empaquetado, ~5,1 GB) y `codec.pth` (precisión completa, ~1,9 GB) |
| Frecuencia de salida | 44,1 kHz mono, WAV |
| Tamano del repo | 7,0 GB |
| Libreria | fish-speech |

## Arquitectura y entrenamiento

El modelo parte de FishAudio S2 Pro, un sistema de síntesis de voz que combina un modelo de lenguaje autorregresivo con un codec de audio neuronal de tipo DAC. El LLM genera tokens de audio condicionados por el texto de entrada y por una referencia de voz, y el codec los decodifica a una señal WAV de 44,1 kHz. La variante de este repositorio aplica cuantización de pesos en FP8 con torchao, de modo que las matrices se almacenan en e4m3 y se desquantizan a bf16 antes de la multiplicación matricial en tiempo de inferencia.

El ajuste fino se realizó sobre el modelo base TangYuGe-S2-Pro (versión fusionada con escala 0.8 de LoRA), que a su vez deriva de S2 Pro. La model card menciona un conjunto de 87 audios de risa validados automáticamente y un protocolo de evaluación de 19 frases fijas por 2 semillas aleatorias (38 clips). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset. La cuantización no requiere reentrenamiento: los pesos FP8 se obtienen a partir de los pesos bf16 del modelo ajustado.

## Capacidades

- Síntesis de voz en chino mandarín a partir de texto, con salida WAV mono a 44,1 kHz.
- Clonación de voz few-shot: el timbre se controla mediante un audio de referencia de 10 a 30 segundos junto con su transcripción exacta.
- Etiqueta de expresión `[laughing]` para generar risa suspirada o ligera; sin la etiqueta, las onomatopeyas se leen literalmente.
- Control de pausas: el script de inferencia recorta por defecto los silencios internos de más de 0,8 segundos a 0,3 segundos, con opción `--no-trim` para desactivarlo.
- Parámetros de muestreo recomendados: `top_p=0.8`, `top_k=5`, `temperature=0.7`, `max_new_tokens=1200`.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente texto a voz.

## Casos de uso

- Doblaje de personajes para proyectos de anime o galgame: el modelo reproduce un timbre de personaje concreto a partir de la referencia de 25 segundos incluida, adecuado para generar líneas de diálogo de forma iterativa.
- Prototipado de voces en videojuegos narrativos: permite generar cientos de líneas de un personaje sin grabar a un actor, manteniendo la coherencia tímbrica entre clips.
- Audiolibros y narración en chino: con la referencia de 25 segundos (que combina diálogo natural, enunciado neutro y narración) se obtiene una voz estable para pasajes largos, troceando el texto en fragmentos.
- Pruebas de concepto de asistentes conversacionales en chino: integrable en un pipeline de TTS para validar la experiencia de voz antes de contratar una voz comercial.
- Investigación en clonación de voz: la versión FP8 permite experimentar con menos VRAM (unos 11,4 GB) que la versión completa (unos 15,4 GB), útil en entornos académicos con GPUs de gama media-alta.
- Generación de contenido para redes en chino: locuciones cortas con risas marcadas mediante `[laughing]` para vídeos de entretenimiento, siempre dentro del uso no comercial que exige la licencia.

## Benchmarks y rendimiento

La model card reporta una evaluación propia sobre 38 clips (19 frases por 2 semillas). La similitud de altavoz se mide con SpeechBrain ECAPA-TDNN (coseno con la media de las voces de entrenamiento), la precisión de pronunciación con el CER de Paraformer-large-zh, la calidad con pDNSMOS overall y la pérdida de control como cola silenciosa de más de 3 segundos.

| Version | Similitud de voz | Retencion | Calidad (pDNSMOS) | CER | Perdida de control | Silencios >=1 s |
|---|---|---|---|---|---|---|
| FP8 nativo (este repo) | 0,7945 | 100,2 % | 3,6938 | 0,0500 | 0/38 | 3 |
| Precision completa | 0,7932 | — | 3,7190 | 0,0403 | 0/38 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de TTS.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 11,4 GB en total (5,1 GB de pesos del modelo, 1,9 GB del codec y caché de activaciones), medido en una RTX PRO 6000 Blackwell de 96 GB (Colab G4) con generación de una sola frase.
- La versión completa requiere unos 15,4 GB en el mismo entorno.
- Cabe en GPUs de consumo con 12 GB o más de VRAM, como la RTX 3060 de 12 GB, la RTX 4070 Ti o la RTX 4090; con 8 GB no es viable.
- Entorno validado: Python 3.12, PyTorch 2.8.0 con CUDA 12.8, torchao 0.17.0 y Transformers 4.57.3. torchao es obligatorio para cargar los pesos FP8.
- Despliegue mediante el repositorio oficial de Fish Speech y el script `scripts/inference.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Velocidad: unos 8,3 tokens por segundo en la versión FP8 frente a unos 26 tokens por segundo en precisión completa, porque los pesos se desquantizan antes de cada multiplicación matricial.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TangYuGe-S2-Pro-FP8 | TTS + clonación few-shot | chino | 10-30 s de audio | Fish Audio Research License (no comercial) | Hugging Face, 71 descargas |
| TangYuGe-S2-Pro | TTS + clonación few-shot | chino | 10-30 s de audio | Fish Audio Research License | Hugging Face (modelo base) |
| FishAudio S2 Pro | TTS + clonación few-shot | multilingüe (según versión oficial) | 10-30 s de audio | licencia propia de Fish Audio | Hugging Face / fish.audio |

La comparación con otros sistemas de TTS de la misma categoría (XTTS, CosyVoice, F5-TTS) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo admite chino; el texto mixto chino-inglés no está validado.
- Persisten pausas internas: 3 de los 38 clips evaluados presentan silencios de 1 segundo o más, con un máximo de 1,24 segundos.
- La calidad de la risa generada con `[laughing]` está pendiente de mejora; los 87 audios de entrenamiento de risa se validaron automáticamente, sin escucha manual.
- La inferencia es unas tres veces más lenta que en precisión completa (8,3 frente a 26 tokens por segundo).
- El ajuste fino sesga la clonación hacia el timbre de Tang Yuge; para clonar otras voces hay que usar el modelo base S2 Pro o reducir la escala LoRA a aproximadamente 0,5.
- Las frases muy cortas pueden truncarse y leer solo la primera mitad, un problema común de la generación autorregresiva.
- Riesgo de alucinación acústica y de pronunciación incorrecta en textos con caracteres poco frecuentes; el CER medido es del 5 %.
- La licencia Fish Audio Research License limita el uso a investigación y fines no comerciales; cualquier uso comercial requiere permiso escrito de Fish Audio (business@fish.audio).
- Es necesario instalar torchao y añadir `Float8Tensor` a la lista segura de carga de PyTorch; sin ello la carga falla con `WeightsUnpickler error`.
- No se debe usar precisión fp32 con los pesos FP8: la multiplicación matricial falla por incompatibilidad de tipos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro-FP8
- Modelo base (ajuste fino en precisión completa): https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Repositorio oficial de Fish Speech: https://github.com/fishaudio/fish-speech
- Sitio de FishAudio: https://fish.audio/
- Licencia Fish Audio Research License: incluida en el repositorio como `LICENSE.md`
