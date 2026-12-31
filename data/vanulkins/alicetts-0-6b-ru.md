# vanulkins/AliceTTS-0.6B-RU

## Resumen

AliceTTS-0.6B-RU es un modelo de síntesis de voz (text-to-speech) en ruso, desarrollado por Ivan (vanulkins) como un ajuste fino independiente de Qwen3-TTS-12Hz-0.6B-Base. Convierte texto en ruso en audio mono a 24 kHz utilizando una única voz integrada denominada `alice` (ID 3000), sin necesidad de grabaciones de referencia. El modelo emplea la arquitectura Qwen3-TTS con un talker en BF16 y un tokenizador de voz en FP32, con aproximadamente 905,8 millones de parámetros en pesos completos.

Su relevancia radica en ser un ejemplo de ajuste fino especializado y ligero para un idioma concreto, entrenado con hardware de consumo (una única RTX 4090 de 24 GB) y datos sintéticos capturados de un dispositivo Yandex Station Midi. Está pensado para experimentación, narración y pruebas de pronunciación en ruso, y se distribuye bajo licencia CC-BY-4.0 con un tamaño de repositorio de 2,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS 12Hz, variante 0.6B (talker BF16 + speech tokenizer FP32) |
| Parametros totales | 905.788.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, BF16 talker y FP32 speech tokenizer) |
| Idiomas soportados | ruso (ru) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AliceTTS se basa en la familia Qwen3-TTS en su variante de 12 Hz y 0.6B, un modelo de text-to-speech que separa el componente de generación (talker, en BF16) del decodificador de audio (speech tokenizer, en FP32). El ajuste fino corresponde al checkpoint Round8, en la modalidad single-speaker CustomVoice, y produce audio mono a 24.000 Hz. La inferencia se realiza mediante la interfaz `generate_custom_voice` del runtime Qwen3-TTS, con la clave de hablante en minúsculas `alice` (ID 3000).

El entrenamiento se llevó a cabo con 17 h 01 min 39 s de audio distribuidos en 15.199 enunciados únicos, procedentes de voz sintética capturada de un Yandex Station Midi. Los textos provienen de frases de Russian Common Voice y de prompts personalizados, y las grabaciones se convirtieron de 48 kHz mono a 24 kHz. La rama seleccionada parte de la época dos de una ejecución de 14.504 enunciados; el checkpoint 2+ añadió 435 enunciados y ocho actualizaciones posteriores sumaron 260 enunciados únicos (117 de ellos de al menos diez segundos), con repetición de ejemplos cortos junto a clips largos. Todo el entrenamiento se realizó en una única NVIDIA RTX 4090 de 24 GB.

## Capacidades

- Síntesis de voz en ruso a partir de texto plano, con salida mono a 24 kHz.
- Voz única integrada (`alice`, ID 3000) sin necesidad de audio de referencia.
- Interfaz CustomVoice de Qwen3-TTS con modo no streaming (`non_streaming_mode=True`) y control de `max_new_tokens`.
- Manejo de fechas y horas cuando se escriben explícitamente en ruso (por ejemplo, "17 октября 2028 года в 11:45"); el autor advierte que las cadenas sin procesar pueden producir fechas incorrectas y cortes prematuros.
- Helper opcional de normalización en ruso (`normalize_ru.py`) para patrones comunes de fechas, horas y números, con dependencia `num2words==0.5.14`.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Narración de contenidos en ruso: el modelo genera voz consistente para audiolibros, artículos o vídeos, con ejemplos publicados de hasta 34,64 s de duración y control del ritmo entre frases.
- Pruebas de pronunciación: útil para evaluar cómo se articulan nombres propios, palabras ambiguas y homógrafos (el ejemplo "castle" del autor muestra dos significados de la misma grafía).
- Experimentación en TTS: base ligera para investigadores que quieran estudiar ajustes finos de Qwen3-TTS en un idioma concreto con hardware de consumo.
- Generación de avisos y locuciones cortas: clips de pocos segundos para sistemas de megafonía, interfaces o prototipos, dado el bajo coste de inferencia de un modelo de 0.6B.
- Preparación de datos sintéticos: el modelo puede generar audio etiquetado para aumentar datasets de voz en ruso, siempre que se identifique claramente como sintético.
- Integración en pipelines de normalización lingüística: combinado con `normalize_ru.py`, permite convertir fechas, horas y números a texto hablado antes de la síntesis, aunque el autor recomienda revisar casos gramaticales, decimales, identificadores y abreviaturas.

## Benchmarks y rendimiento

El autor publica una evaluación interna con pérdida objetiva (entropía cruzada del primer codebook más 0,3 veces la de los codebooks restantes; menor es mejor):

| Conjunto de validación interno | Clips | 2+ | Round8 |
|---|---:|---:|---:|
| Discurso largo | 16 | 3.580 | 2.623 |
| Clips cortos originales | 200 | 1.800 | 1.805 |
| Clips cortos adicionales | 32 | 1.797 | 1.809 |

La pérdida bajó en el conjunto largo y subió ligeramente en ambos conjuntos cortos. Los conjuntos se usaron durante el desarrollo y el conjunto largo es pequeño. No hay estudio formal de escucha ni puntuación de similitud de hablante. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,5 GB en safetensors (talker BF16 y tokenizador FP32), por lo que la inferencia en BF16 debería caber holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrenó en una NVIDIA RTX 4090 de 24 GB; para inferencia se indica una GPU CUDA con soporte BF16.
- Compatibilidad con GPU de consumo: sí, previsiblemente en RTX 4090 y tarjetas similares con BF16; no se detallan requisitos mínimos.
- Opciones de despliegue: runtime Qwen3-TTS (`qwen-tts` desde el repositorio GitHub de QwenLM, commit `022e286b98fbec7e1e916cb940cdf532cd9f488e`), `huggingface_hub>=0.34,<1`, `soundfile` y PyTorch/torchaudio; se recomienda descargar el repositorio completo porque incluye el directorio `speech_tokenizer/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliceTTS-0.6B-RU | 905.788.672 | no disponible | Evaluación interna de pérdida; sin benchmarks estándar | cc-by-4.0 | Hugging Face (vanulkins/AliceTTS-0.6B-RU) |
| Qwen3-TTS-12Hz-0.6B-Base | 0.6B (variante base) | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face (Qwen/Qwen3-TTS-12Hz-0.6B-Base) |
| Otros modelos TTS en ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es el modelo base Qwen3-TTS-12Hz-0.6B-Base, del que AliceTTS es un ajuste fino; no se dispone de datos de rendimiento del base en la información proporcionada.

## Limitaciones y advertencias

- El estrés, los nombres propios, las palabras ambiguas y la puntuación pueden ser inconsistentes; se recomienda revisar el audio antes de publicarlo.
- Las fechas y horas sin normalizar pueden generar errores y cortes prematuros de la narración; el helper `normalize_ru.py` es opcional y debe revisarse antes de ejecutarlo.
- En pasajes largos conviene dividir por frases y comprobar las últimas palabras de cada clip.
- No existe estudio formal de escucha ni métrica de similitud de hablante; la evaluación se basa en pérdida objetiva sobre conjuntos usados durante el desarrollo.
- El modelo está entrenado con voz sintética de un Yandex Station Midi y no contiene pesos de Yandex ni otorga derechos sobre marcas, identidades o voces de terceros.
- El proyecto es independiente de Yandex y del equipo Qwen; contiene pesos ajustados de Qwen.
- La licencia CC-BY-4.0 exige atribución, enlace a la fuente y a la licencia, e indicación de cambios; deben consultarse `LICENSE` y `NOTICE.md` para el alcance y los términos upstream.
- Se debe etiquetar claramente el audio sintético y evitar engañar a los oyentes sobre su origen.
- El conjunto de entrenamiento no se incluye en el repositorio.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de las inconsistencias de pronunciación señaladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanulkins/AliceTTS-0.6B-RU
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Perfil del autor: https://huggingface.co/vanulkins
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Paper referenciado en los tags (arxiv:2601.15621): https://arxiv.org/abs/2601.15621
