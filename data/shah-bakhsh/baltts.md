# shah-bakhsh/BalTTS

## Resumen

BalTTS es un adaptador LoRA de síntesis de voz (text-to-speech) para balochi escrito en alfabeto árabe, construido sobre el modelo base `microsoft/speecht5_tts`. Lo desarrolla el usuario de Hugging Face shah-bakhsh y se publica como una vista previa de investigación (v0.1.1) bajo licencia MIT. El objetivo es adaptar un modelo TTS multilingüe ya existente a una lengua de bajos recursos como el balochi, preservando los espacios entre palabras y aprendiendo embeddings de caracteres específicos para el alfabeto árabe-balochi.

El modelo no es un TTS listo para producción: el propio autor advierte que las pruebas de inteligibilidad del habla generada fallaron. La adaptación incluye embeddings de caracteres balochi, LoRA de atención de rango 16, el postnet acústico y vectores de grupo de voz, entrenados sobre 5.121 pares de audio-texto (5,57 horas medidas) con un único hablante pseudónimo (`voice_01`). El checkpoint seleccionado corresponde al paso 641 de una única época.

Su relevancia es doble: por un lado, documenta con rigor un caso de adaptación fallida o incompleta en una lengua de bajos recursos, lo que resulta útil para investigación reproducible; por otro, ofrece un paquete de artefactos verificables (hash, configuraciones congeladas, evaluación original) que permite inspeccionar el proceso completo de adaptación sobre SpeechT5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con postnet acústico) + adaptador LoRA de atención (rango 16) |
| Parametros totales | no disponible (adaptador LoRA sobre SpeechT5 base; el repo reporta 0.0 GB de tamaño) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; límite de entrada de 300 caracteres normalizados de texto |
| Tipos de cuantizacion | no disponible (pesos safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | bal (balochi en alfabeto árabe); latín no validado |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `speaker_vectors.safetensors`); base SpeechT5 en tensores Torch con loader restringido weights-only |
| Modelo base | microsoft/speecht5_tts (relación: adapter) |
| Librería | PEFT |
| Vocoder | HiFi-GAN (revisiones fijadas en `release.json`) |
| Duración máxima de salida | aproximadamente 15 segundos |

## Arquitectura y entrenamiento

BalTTS parte de `microsoft/speecht5_tts`, un modelo encoder-decoder basado en transformer que combina un encoder de texto y un decoder acústico con postnet, seguido de un vocoder HiFi-GAN para generar la forma de onda. Sobre esta base se aplica un adaptador PEFT con LoRA de rango 16 en las capas de atención, además de módulos de texto y acústicos entrenados específicamente: embeddings de caracteres balochi con preservación explícita de los espacios entre palabras, el postnet acústico y vectores de grupo de voz. Se trata de una continuación de un modelo padre multihablante ya validado, restringida a una única voz (`voice_01`).

El entrenamiento usó 5.121 pares de audio-texto (5,5684 horas medidas), con 655 pares de validación y 693 de test. Se completó una única época con 641 actualizaciones del optimizador y se seleccionó el checkpoint `step_0000641`. La fuente de datos es el archivo de voz Balochi Academy NLP / Thaheer Production, cuyos metadatos declaran CC BY 4.0. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; el perfil de texto es balochi en alfabeto árabe y el habla en alfabeto latino queda sin validar.

## Capacidades

- Generación de voz (text-to-speech) a partir de texto balochi en alfabeto árabe, con salida de audio acotada a unos 15 segundos.
- Carga de un único hablante pseudónimo (`voice_01`) mediante vectores de voz incluidos en `speaker_vectors.safetensors`.
- Procesamiento de texto normalizado con límite de 300 caracteres y rechazo explícito de tokens desconocidos.
- Inferencia reproducible sobre CPU mediante el script `inference.py` incluido y dependencias fijadas en `requirements.txt`.
- No incluye tool calling, function calling, razonamiento multi-paso, agentes, visión, audio de entrada ni traducción de voz.
- No es un asistente conversacional ni un modelo de pronunciación; el autor lo describe explícitamente como adaptación experimental de investigación.

## Casos de uso

- Investigación sobre adaptación de TTS a lenguas de bajos recursos: el paquete permite reproducir el entrenamiento y la evaluación de un adaptador LoRA sobre SpeechT5 para balochi, comparando el checkpoint entrenado con el inicializador multihablante.
- Estudio de casos de fallo en síntesis de voz: los resultados de CER/WER con Whisper-small como proxy permiten analizar por qué una mejora en mel loss (0,730989 frente a 0,739672) no se traduce en inteligibilidad.
- Auditoría de artefactos y reproducibilidad: `release.json`, `training.json`, `evaluation.json` y `verification.json` permiten verificar hashes, revisiones exactas del modelo base y del vocoder, y el estado de publicación.
- Docencia y formación en evaluación de TTS: el modelo sirve como ejemplo de evaluación con métricas objetivas (mel loss, CER, WER) y de las limitaciones de usar ASR como proxy cuando no hay revisión nativa.
- Desarrollo de pipelines de adaptación PEFT: el código de carga y el adaptador sirven como plantilla para experimentar con LoRA en modelos de voz sobre entornos aislados con PEFT y Transformers.
- Pruebas de integración de infraestructura de inferencia: permite validar carga de adaptadores safetensors, gestión de revisiones fijadas y ejecución en CPU con hilos limitados antes de escalar a otros modelos.

## Benchmarks y rendimiento

| Evaluación (test retenido completo) | Mel loss (menor es mejor) |
|---|---:|
| Checkpoint entrenado (`step_0000641`) | 0,730989 |
| Inicializador: padre multihablante seleccionado | 0,739672 |

| Entrada al proxy ASR (Whisper-small sin adaptar) | Ratio CER | Ratio WER |
|---|---:|---:|
| Habla generada | 5,094737 | 1,000000 |
| Habla natural de referencia | 0,336842 | 0,828125 |

Los ratios son recuentos de errores divididos por recuentos de referencia y pueden superar 1 por inserciones. El proxy no es una puntuación de escucha nativa y también falla con algunas grabaciones naturales. De 8 formas de onda generadas, 8 pasaron el filtro de finitud y longitud y 0 alcanzaron el límite de generación. No hay MOS nativo disponible ni verificación de consistencia del hablante. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; SpeechT5 base más vocoder HiFi-GAN es un modelo pequeño que cabe holgadamente en GPUs de consumo, pero el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles en la información proporcionada; la inferencia se probó en CPU Linux con cuatro hilos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base SpeechT5 y el adaptador LoRA, aunque no se documenta una medición concreta.
- Opciones de despliegue: script `inference.py` incluido con PEFT y Transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (y ninguno de ellos es aplicable directamente a SpeechT5).
- Latencia y throughput: no disponibles; el autor advierte que la inferencia en CPU puede ser lenta y que la latencia y la memoria dependen de la máquina.
- Entorno probado: Torch 2.14.1+cu126, Transformers 5.20.2, PEFT 0.21.2, cuatro hilos de CPU, FFmpeg para decodificación de audio ASR.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto / entrada | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| BalTTS (shah-bakhsh) | SpeechT5 + LoRA r16 | no disponible | 300 caracteres, salida ~15 s | bal | MIT | Vista previa experimental; inteligibilidad no validada |
| microsoft/speecht5_tts | SpeechT5 | no disponible | texto a audio | multilingüe (inglés principalmente) | MIT | Modelo base estable |
| Adaptadores TTS comunitarios sobre SpeechT5 | SpeechT5 + LoRA | variable | variable | lenguas de bajos recursos | variable | Calidad variable; muchos sin evaluación publicada |

No se dispone en la información proporcionada de comparaciones directas con otros TTS específicos para balochi ni con métricas de MOS que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Las pruebas de inteligibilidad del habla generada fallaron según el propio autor; el checkpoint no establece todavía una voz balochi utilizable.
- La mejora en mel loss no implica inteligibilidad: el CER de habla generada (5,094737) es muy superior al de referencia natural (0,336842).
- No hay MOS nativo ni verificación de consistencia del hablante; la evaluación con Whisper-small es un proxy limitado que también falla con habla natural.
- Evaluación con hablantes conocidos, no con hablantes no vistos; no hubo revisión de escucha nativa.
- El texto en alfabeto latino no está validado; el loader rechaza tokens desconocidos y limita la entrada a 300 caracteres.
- Un prompt retenido contiene un carácter desconocido, lo que puede afectar a la reproducibilidad de esa muestra.
- No incluye traducción de voz, asistente conversacional ni modelo de pronunciación.
- Uso comercial permitido por licencia MIT, pero el estado experimental y la falta de validación desaconsejan cualquier despliegue en producción o uso asistencial.
- Los datos de origen declaran CC BY 4.0; conviene revisar la atribución en `SOURCE_CREDITS.md` antes de redistribuir.
- El paquete depende de revisiones fijadas del modelo base y del vocoder; cambiar de revisión puede romper la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shah-bakhsh/BalTTS
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
- Fuente de datos declarada: Balochi Academy NLP / Thaheer Production (metadatos CC BY 4.0; sin URL directa en la información disponible)
- Paper de SpeechT5: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible
- Blog del autor: no disponible
