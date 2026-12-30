# ShUnYA200/ShunyaSTT-v1

## Resumen
ShunyaSTT v1 es un sistema de reconocimiento automático del habla (ASR) entrenado desde cero por ShUnYA200 (Shunya Studio) para inglés, hindi y marati. Su propuesta diferencial es ser un pipeline completo y muy compacto: un modelo de voz a texto, un detector de idioma, un modelo de lenguaje de bigramas y un restaurador de puntuación y mayúsculas que, en conjunto, ocupan 24,1 MB en formato ONNX INT8.

El componente principal es un Conformer tipo U-Net de 14,1 M de parámetros con CTC auto-condicionado y pesos atados (weight-tied Self-Conditioned CTC), acompañado de un transformer de 2,7 M para puntuación y un detector de idioma de 567 K parámetros. Todo el sistema está pensado para ejecutarse offline en la CPU de un portátil, con velocidades declaradas de entre 67 y 167 veces tiempo real.

Es relevante ahora porque demuestra que es posible construir un ASR multilingüe funcional para lenguas índicas con recursos limitados usando únicamente datasets abiertos y GPUs gratuitas de Kaggle, sin pesos preentrenados ni destilación desde modelos docentes. Sus métricas son todavía modestas frente a Whisper, pero su huella de memoria y su coste de inferencia lo sitúan en una categoría propia para despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer tipo U-Net (4× → 8× → 4×) con Self-Conditioned CTC de pesos atados; pipeline adicional con transformer de 4 capas, detector de idioma Conv1d + attentive pooling y LM de bigramas |
| Parametros totales | 14,1 M en ShunyaSTT; 2,7 M en ShunyaPunct; 567 K en ShunyaLID; pipeline completo en 24,1 MB (INT8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (modelos ONNX exportados en INT8); no se detallan otras variantes |
| Idiomas soportados | Inglés (en), hindi (hi), marati (mr) |
| Licencia | Apache 2.0 (código y pesos) |
| Formato de pesos | ONNX (INT8), LM de bigramas en JSON comprimido con gzip, tokenizador SentencePiece BPE (`tokenizer.model`) |
| Tamano del repositorio | 0,0 GB según la ficha de Hugging Face; pesos en ejecución ~24 MB |
| Tokenizador | 2.048 tokens, BPE conjunto latino + devanagari |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento
El módulo ASR es un Conformer en configuración de U-Net con factores de reducción 4× → 8× → 4×, entrenado con Self-Conditioned CTC, una variante de CTC en la que la salida previa condiciona la predicción actual y que permite atar pesos entre capas de codificación y decodificación. El modelo se entrenó completamente desde cero, sin inicialización desde pesos preentrenados y sin modelo docente. Junto al ASR conviven tres módulos auxiliares: ShunyaPunct (transformer de 4 capas, 2,7 M de parámetros) que restaura los signos `. , ? ! ।` y las mayúsculas; ShunyaLID (Conv1d con pooling atencional, 567 K) para detección de idioma entre en/hi/mr; y un LM de bigramas de 2,0 MB que se usa en beam search sobre palabras y bigramas.

El entrenamiento se basó en datasets abiertos: LibriSpeech (`train-clean-100` + `train-clean-360`, CC BY 4.0) para inglés, y AI4Bharat IndicVoices, Rasa y Kathbath (CC BY 4.0 / CC0) para hindi y marati, con textos de puntuación procedentes de la Wikipedia de Wikimedia en los tres idiomas. El autor indica que el modelo solo vio aproximadamente 250 horas de audio (de ellas unas 120 horas de inglés), sin augmentación de ruido no verbal. No se documenta el uso de RLHF ni de DPO, ni se describen detalles de la composición exacta de los batches, el optimizador o el número de pasos.

## Capacidades
- Reconocimiento automático del habla multilingüe para inglés, hindi y marati, con detección automática de idioma (precisión reportada de 97,97 % en validación).
- Transcripción de ficheros de audio en línea de comandos (`python3 shunya_stt.py your_audio.wav`) y desde Python mediante la clase `ShunyaSTT` (`transcribe_file`).
- Restauración de puntuación y mayúsculas mediante ShunyaPunct (precisión de tokens reportada: 97,97 %), con opción `--no-punct` para desactivarla.
- Búsqueda en haz con LM de bigramas para mejora de WER, y modo rápido `--fast` con decodificación óptima voraz (greedy).
- Selección manual de idioma (`--lang en|hi|mr`) o automática (`--lang auto`).
- Inferencia offline en CPU con ONNX Runtime, sin dependencia de GPU.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo a nivel de palabra, tool calling ni razonamiento multi-paso.

## Casos de uso
- Transcripción offline en portátiles sin GPU: el pipeline completo de 24 MB corre a 67,6× tiempo real en MacBook Air, por lo que una entrevista de 10 minutos se transcribe en menos de 10 segundos.
- Procesamiento de voz para aplicaciones de campo en India rural o zonas sin conectividad: al ejecutarse localmente en CPU y con licencia Apache 2.0, es viable en dispositivos con recursos muy limitados donde no se puede usar Whisper-large.
- Subtitulado ligero de audio en hindi y marati: la detección automática de idioma permite usar un único binario para contenido mixto indio-inglés, útil en canales de vídeo con hablantes que alternan idiomas.
- Notas de reuniones y dictado corto en inglés: con 15,71 % de WER en LibriSpeech dev-clean y 86–167× tiempo real, es adecuado para transcripciones aspiracionales revisadas por un humano en lugar de sistemas de producción sin supervisión.
- Integración como componente ASR embebido en asistentes de voz offline: combinado con ShunyaVoice (TTS del mismo autor) o con reglas ligeras, sirve como entrada de voz en un asistente local sin red.
- Prototipado e investigación en ASR para lenguas índicas: el código de entrenamiento y el pipeline completo son reproducibles en GPUs gratuitas, por lo que es un punto de partida útil para experimentar con Self-Conditioned CTC y arquitecturas Conformer U-Net.
- Pipelines de evaluación interna de ASR: al ser ligero, se puede ejecutar en bucle sobre datasets de validación en CPUs modestas sin competir por GPUs.

## Benchmarks y rendimiento
Medidas en 600 clips de validación retenidos (200 por idioma) con el modelo ONNX INT8 sobre la CPU de un MacBook Air:

| Idioma | Conjunto de validación | CTC greedy | Con LM de bigramas |
|---|---|---|---|
| Inglés | LibriSpeech `dev-clean` | 19,00 % WER · 8,17 % CER | 15,71 % WER · 6,99 % CER |
| Hindi | AI4Bharat `Rasa` | 24,40 % WER · 8,47 % CER | 19,51 % WER · 7,12 % CER |
| Marati | AI4Bharat `IndicVoices` (espontáneo) | 44,25 % WER · 19,48 % CER | 40,10 % WER · 18,25 % CER |

Otras métricas reportadas por el autor:
- Velocidad: 67,6× tiempo real con el pipeline completo de cuatro modelos en CPU de MacBook Air; 86–167× tiempo real en modo `--fast` (greedy).
- Detección de idioma (ShunyaLID): 97,97 % de precisión en validación en-hemr.
- Puntuación (ShunyaPunct): 97,97 % de precisión por token.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de razonamiento (no son aplicables a un modelo ASR).

## Requisitos de hardware
- VRAM estimada: no aplica en modo CPU; el pipeline INT8 completo ocupa 24,1 MB en disco y una fracción similar en memoria. En GPU el consumo sería mínimo, aunque el autor no lo documenta.
- GPU recomendadas: ninguna obligatoria. Cualquier GPU con ONNX Runtime soporta el modelo, pero el foco de diseño es CPU (medido en un MacBook Air).
- Cabe en cualquier GPU de consumo y también en CPUs de portátil y dispositivos embebidos con 32 MB libres.
- Opciones de despliegue: ONNX Runtime (escritorio/servidor y web vía `onnxruntime-web`, este último en roadmap); el repositorio de GitHub proporciona un script CLI (`shunya_stt.py`) y una clase Python `ShunyaSTT`.
- Latencia y throughput: 67,6× tiempo real en pipeline completo (beam search) en CPU de MacBook Air; 86–167× tiempo real en modo `--fast` voraz.
- Demo: notebook de Google Colab disponible en el repositorio del autor.

## Comparativa con modelos similares

| Modelo | Parámetros (ASR) | Idiomas | WER inglés (referencia) | Licencia | Despliegue |
|---|---|---|---|---|---|
| ShunyaSTT v1 | 14,1 M (ASR) + 3,3 M auxiliares | en, hi, mr | 15,71 % (LibriSpeech dev-clean, con LM) | Apache 2.0 | CPU, ONNX |
| Whisper-tiny | ~39 M | 99 idiomas | ~7,5 % (según el autor) | MIT | CPU y GPU |
| Whisper-small | ~244 M | 99 idiomas | No disponible en la información | MIT | CPU y GPU |
| Distil-Whisper (variantes) | No disponible | Mayoritariamente inglés | No disponible | MIT / no disponible | GPU principalmente |

El autor reconoce explícitamente que no busca competir con Whisper-large y que, en inglés, Whisper-tiny tiene mejor precisión (~7,5 % WER frente a 15,71 %). La ventaja de ShunyaSTT v1 está en el tamaño (24 MB totales frente a decenas de MB o cientos), en el soporte nativo de hindi y marati con detección de idioma y puntuación incluidas en el mismo paquete, y en la velocidad en CPU.

## Limitaciones y advertencias
- Ortografía en inglés en palabras poco frecuentes: solo se entrenó con 120 horas de LibriSpeech, por lo que comete errores de deletreo más allá de lo aceptable para producción sin revisión humana.
- Marati espontáneo y ruidoso: el WER reportado es del 40,10 % en IndicVoices espontáneo, lo que lo hace inadecuado para audio de calle o conversaciones con ruido de fondo.
- Ruido de fondo: el autor confirma que no se aplicó augmentación con ruido no verbal; la degradación en entornos reales no está medida en la ficha.
- Alucinación: no aplica en el sentido de textos generados, pero sí el riesgo de transcripciones incorrectas por CTC, especialmente con audio fuera de dominio.
- Cobertura de idiomas limitada a tres; no hay soporte para otras lenguas índicas ni romances.
- El idioma se predice entre esos tres; audio en otro idioma se forzará a uno de ellos sin advertir.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no hay garantía de precisión en uso comercial sin validación propia.
- Modelo recién publicado (0 descargas, 0 likes en el momento de la consulta) y sin versión estable fuera de v1; el autor anuncia cambios en v2.
- No se documentan marcas de tiempo a nivel de palabra, diarización, segmentación por hablante ni API de servidor HTTP, por lo que hay que construir esa capa si se necesita.
- La latencia y el WER están medidos en un MacBook Air específico; el rendimiento en otras CPUs puede variar.

## Enlaces
- Hugging Face: https://huggingface.co/ShUnYA200/ShunyaSTT-v1
- Repositorio de código: https://github.com/Shunya2003/Shunya-STT
- Colab de demostración: https://colab.research.google.com/github/Shunya2003/Shunya-STT/blob/main/demo_colab.ipynb
- Proyecto TTS relacionado: https://github.com/Shunya2003/Shunya-audio
- Dataset LibriSpeech: https://www.openslr.org/12/
- Dataset AI4Bharat IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset AI4Bharat Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
- Dataset Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
