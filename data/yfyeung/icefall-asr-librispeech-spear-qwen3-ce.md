# yfyeung/icefall-asr-librispeech-spear-qwen3-ce

## Resumen

SPEAR-Qwen3 CE es una familia de modelos de reconocimiento automático del habla (ASR) que combina el codificador de audio SPEAR (marcoyang/spear-xlarge-speech-audio-v2) con decodificadores de lenguaje de la familia Qwen3 (desde 0.6B hasta 32B parámetros). El modelo aquí publicado, yfyeung/icefall-asr-librispeech-spear-qwen3-ce, es la variante con decodificador Qwen3-0.6B, entrenada y publicada por el usuario yfyeung mediante la librería icefall (el framework de entrenamiento de k2-fsa). El sufijo "CE" indica que el ajuste se realiza con entropía cruzada (cross-entropy), es decir, un entrenamiento supervisado token a token sobre transcripciones, sin etapas de RL.

El problema que resuelve es el reconocimiento de voz en inglés sobre el corpus LibriSpeech, empleando un esquema del tipo "speech-to-LLM": un encoder de audio que produce representaciones acústicas y un LLM que las consume como si fueran tokens de texto para generar la transcripción. La relevancia actual reside en que demuestra que modelos de lenguaje pequeños (0.6B) pueden alcanzar un WER de ~2% en test-clean de LibriSpeech cuando se acoplan a un encoder de audio de calidad, lo que abarata el despliegue de ASR de altas prestaciones.

La ficha se centra en la variante de 0.6B, que es la que corresponde al repositorio, aunque la model card publica resultados para toda la escala (0.6B, 1.7B, 4B, 8B, 14B y 32B). El repositorio ocupa 8.9 GB y contiene pesos en formato safetensors con adaptadores LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de audio SPEAR (xlarge) + decodificador LLM Qwen3, ajuste con LoRA |
| Parámetros totales | no disponible (el decodificador base es Qwen3-0.6B; el encoder SPEAR xlarge añade parámetros no especificados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con adaptadores LoRA) |
| Librería | icefall |
| Tarea (pipeline) | automatic-speech-recognition |
| Dataset de entrenamiento/evaluación | openslr/librispeech_asr |
| Modelo base (encoder) | marcoyang/spear-xlarge-speech-audio-v2 |
| Modelo base (decodificador) | Qwen/Qwen3-0.6B (y escalas 1.7B, 4B, 8B, 14B, 32B) |
| Tamaño del repositorio | 8.9 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón de acoplamiento encoder-decodificador: un encoder de audio SPEAR de tamaño xlarge (modelo multimodal speech-audio de marcoyang) extrae representaciones de la señal acústica, y un LLM Qwen3 las consume como secuencia de entrada para generar la transcripción token a token. El ajuste se realiza con LoRA sobre el decodificador, lo que permite entrenar la conexión audio-texto sin reentrenar el LLM completo. El sufijo "CE" indica entrenamiento con pérdida de entropía cruzada sobre transcripciones de LibriSpeech.

Los datos de entrenamiento corresponden al corpus openslr/librispeech_asr (960 horas de audio en inglés con transcripciones). No se documenta en la información disponible el número exacto de tokens de audio vistos, la composición detallada del dataset más allá de LibriSpeech, ni si hubo etapas de RLHF o DPO; por el sufijo CE se deduce que el ajuste es puramente supervisado. Tampoco se detalla en la model card la innovación de decodificación más allá de comparar búsqueda voraz (greedy) y búsqueda por haces (beam search con tamaño 4).

## Capacidades

- Reconocimiento automático del habla en inglés: transcribe audio a texto sobre el dominio de LibriSpeech.
- Decodificación configurable: soporta búsqueda voraz y búsqueda por haces (beam size 4), con mejoras de WER en la segunda.
- Escalabilidad del decodificador: la misma receta se aplica a Qwen3 de 0.6B, 1.7B, 4B, 8B, 14B y 32B, permitiendo elegir el equilibrio precisión/coste.
- Ajuste eficiente: uso de LoRA sobre el LLM, lo que reduce el coste de entrenamiento frente al ajuste completo.
- Integración con icefall: pipeline de entrenamiento e inferencia del ecosistema k2-fsa.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada múltiple ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo convierte audio mono-hablante en texto con un WER cercano al 2% en condiciones limpias, adecuado para actas automáticas y resúmenes posteriores.
- Subtitulado automático de vídeo y pódcast: con un WER de ~3,2-3,6% en test-other (audio más difícil), es viable para generar subtítulos en inglés que luego se revisan o se traducen.
- Investigación en ASR speech-to-LLM: sirve como línea base reproducible en icefall para estudiar el acoplamiento encoder SPEAR + LLM Qwen3 y comparar escalas de decodificador.
- Evaluación comparativa de decodificadores: al existir variantes de 0.6B a 32B, permite medir la ganancia de WER por parámetro y justificar el coste de despliegue.
- Preprocesado de corpus de audio para entrenamiento de otros modelos: transcripción masiva de audio inglés para generar pares audio-texto.
- Prototipado de asistentes de voz en inglés: la variante de 0.6B es la más ligera de la familia y puede servir para validar pipelines de voz a texto antes de escalar a modelos mayores.
- Fine-tuning posterior sobre dominios específicos: al estar ajustado con LoRA y liberado en Apache 2.0, puede reajustarse sobre jerga técnica o acentos concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (WER, menor es mejor; no verificados de forma independiente):

| Modelo | Decodificación | test-clean | test-other |
|---|---|---|---|
| SPEAR-Qwen3-0.6B CE | greedy | 2.037 | 3.848 |
| SPEAR-Qwen3-0.6B CE | beam (size 4) | 2.005 | 3.651 |
| SPEAR-Qwen3-1.7B CE | greedy | 1.965 | 3.731 |
| SPEAR-Qwen3-1.7B CE | beam (size 4) | 1.860 | 3.605 |
| SPEAR-Qwen3-4B CE | greedy | 1.853 | 3.403 |
| SPEAR-Qwen3-4B CE | beam (size 4) | 1.820 | 3.271 |
| SPEAR-Qwen3-8B CE | greedy | 1.746 | 3.278 |
| SPEAR-Qwen3-8B CE | beam (size 4) | 1.723 | 3.175 |
| SPEAR-Qwen3-14B CE | greedy | 1.560 | 3.076 |
| SPEAR-Qwen3-14B CE | beam (size 4) | no disponible en la información proporcionada | no disponible en la información proporcionada |
| SPEAR-Qwen3-32B CE | no disponible en la información proporcionada | no disponible | no disponible |

La tendencia es clara: el WER mejora de forma monótona al aumentar el decodificador, y beam search con tamaño 4 reduce el WER entre 0,03 y 0,13 puntos absolutos frente a greedy en las escalas documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repositorio completo ocupa 8,9 GB en safetensors, por lo que la variante de 0.6B con encoder xlarge requiere al menos una GPU con 12-16 GB de VRAM en precisión nativa; con cuantización INT8/FP8 podría reducirse, pero el autor no publica cuantizaciones.
- GPU recomendadas: para la variante 0.6B, una RTX 4090 (24 GB) o A100/H100 para lotes mayores; las variantes 14B y 32B requieren A100 80 GB o H100 en precisión nativa.
- Cabe en GPU de consumo: sí para la variante 0.6B en GPUs de 16-24 GB; las variantes 8B en adelante requieren GPUs profesionales o cuantización.
- Opciones de despliegue: el modelo está empaquetado para icefall (k2-fsa); no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros decodificador | Contexto | WER test-clean | WER test-other | Licencia |
|---|---|---|---|---|---|
| SPEAR-Qwen3-0.6B CE (este) | 0.6B | no disponible | 2.005 (beam) | 3.651 (beam) | Apache 2.0 |
| SPEAR-Qwen3-8B CE | 8B | no disponible | 1.723 (beam) | 3.175 (beam) | Apache 2.0 |
| Whisper large-v3 | ~1.55B | 30 s de audio | no disponible en esta ficha | no disponible en esta ficha | MIT |
| Parámetros de otros sistemas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Whisper large-v3 u otros sistemas ASR no puede completarse con datos verificados en la información proporcionada; se indica "no disponible" en las celdas correspondientes para no inventar cifras.

## Limitaciones y advertencias

- Idioma: solo inglés; no se documenta soporte multilingüe.
- Dominio: entrenado y evaluado sobre LibriSpeech (audio de lectura en inglés); el rendimiento en conversación espontánea, acentos no vistos o ruido de fondo puede degradarse.
- Benchmarks no verificados: los WER de la model card están marcados como no verificados de forma independiente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (SPEAR y Qwen3) por si imponen condiciones adicionales.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones INT8/INT4, lo que limita el despliegue en hardware modesto.
- Dependencia de icefall: el pipeline de inferencia requiere el ecosistema k2-fsa, menos extendido que otros frameworks ASR.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto no presente en el audio, especialmente en segmentos ruidosos o silencios.
- Sesgos: no se documentan análisis de sesgo por acento, género o edad; el corpus LibriSpeech está sesgado hacia lectores con acento estadounidense.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yfyeung/icefall-asr-librispeech-spear-qwen3-ce
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Encoder base SPEAR: https://huggingface.co/marcoyang/spear-xlarge-speech-audio-v2
- Decodificador base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Librería icefall: https://github.com/k2-fsa/icefall
- Repositorio k2-fsa: https://github.com/k2-fsa
