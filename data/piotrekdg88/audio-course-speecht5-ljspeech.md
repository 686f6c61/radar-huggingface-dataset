# Piotrekdg88/audio-course-speecht5-ljspeech

## Resumen

`Piotrekdg88/audio-course-speecht5-ljspeech` es un checkpoint experimental de síntesis de voz (text-to-speech) derivado de `microsoft/speecht5_tts`, publicado por el usuario Piotrekdg88 como entrega práctica de la Unidad 6 del curso de audio de Hugging Face. No es un modelo nuevo: es un ajuste fino parcial del checkpoint original de SpeechT5 en el que solo se ha adaptado la proyección de salida de espectrograma mel, manteniendo congeladas el resto de capas y utilizando un embedding de hablante nulo de 512 dimensiones para definir un modo de voz única.

El ajuste se realizó sobre 48 grabaciones del dataset LJ Speech (transcripciones normalizadas y audio de la copia Parquet de `bookbot/ljspeech_phonemes`), con 8 grabaciones de validación procedentes de otro capítulo del curso. La pérdida media de validación pasó de 0,62538 a 0,57469 tras dos pasadas sobre los datos de entrenamiento, una mejora muy marginal. El modelo está pensado como ejercicio didáctico reproducible, no como un TTS listo para producción.

Su relevancia es limitada pero concreta: sirve como ejemplo mínimo y verificable de cómo adaptar un modelo preentrenado de SpeechT5 con muy pocos datos y de cómo evaluar el resultado con métricas objetivas (pérdida de validación y recuento de ediciones de palabras mediante Whisper Tiny), además de ilustrar el flujo de inferencia completo emparejándolo con el vocoder SpeechT5 HiFi-GAN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con proyección de salida a espectrograma mel) |
| Parametros totales | 144.433.890 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/speecht5_tts`, un sistema text-to-speech basado en la arquitectura SpeechT5, que combina un encoder de texto y un decoder autorregresivo que produce espectrogramas mel. En este checkpoint solo se ha adaptado la proyección de salida del espectrograma mel; el resto de capas permanece congelada respecto al checkpoint original de Microsoft. El condicionamiento de hablante se fija con un embedding de 512 dimensiones con todos sus valores a cero, lo que define un escenario experimental de voz única.

El entrenamiento consistió en dos pasadas sobre 48 grabaciones de LJ Speech con transcripciones normalizadas, usando 8 grabaciones de validación de otro capítulo del curso, sin solapamiento de identificadores ni de transcripciones normalizadas con las de entrenamiento. La pérdida media de validación bajó de 0,62538 a 0,57469. Como comprobación cualitativa, se sintetizaron dos frases no vistas con el modelo base y con el candidato, y se transcribieron con Whisper Tiny: ambos modelos produjeron 4 ediciones de palabra sobre 29 palabras de referencia, por lo que la mejora en inteligibilidad no queda demostrada. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Generación de espectrogramas mel que deben convertirse a audio con un vocoder externo (SpeechT5 HiFi-GAN).
- Modo de voz única mediante embedding de hablante nulo de 512 dimensiones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No incluye modo de razonamiento, visión ni audio de entrada.
- No se documenta clonación de voz ni control de prosodia más allá del condicionamiento por embedding de hablante.

## Casos de uso

- Ejercicio didáctico de fine-tuning: reproducir el flujo de adaptación de un TTS preentrenado con pocos datos, útil para aprender a congelar capas y evaluar con pérdida de validación.
- Prototipado de pipelines TTS en inglés: integrar el checkpoint con SpeechT5 HiFi-GAN para generar audio de voz única en demos locales y comparar su salida con el modelo base.
- Evaluación de métricas de inteligibilidad: usar el recuento de ediciones de palabra con Whisper Tiny como método rápido para comparar checkpoints antes de invertir en evaluaciones más costosas.
- Generación de audio para pruebas de interfaz: producir clips de voz en inglés para maquetas de aplicaciones o tests de integración de pipelines de audio.
- Investigación sobre condicionamiento de hablante: estudiar el efecto de embeddings nulos frente a embeddings reales en la calidad de la síntesis.
- Base para experimentos de adaptación con más datos: partir de este checkpoint como punto de inicio para ajustes posteriores con un corpus mayor de LJ Speech.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la información disponible. Los únicos datos objetivos reportados por el autor son:

| Metrica | Modelo base | Checkpoint adaptado |
|---|---|---|
| Pérdida media de validación | 0,62538 | 0,57469 |
| Ediciones de palabra (Whisper Tiny, 29 palabras de referencia) | 4 | 4 |

El propio autor advierte que esta comprobación es pequeña y no establece mejoras de inteligibilidad ni cobertura para otros hablantes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precisión completa (144 millones de parámetros, repo de 0,6 GB), más el vocoder HiFi-GAN.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (librería indicada en el Hub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piotrekdg88/audio-course-speecht5-ljspeech | 144,4 M | No disponible | Pérdida val. 0,57469; 4 ediciones/29 palabras | MIT | Hugging Face |
| microsoft/speecht5_tts | 144,4 M (aprox.) | No disponible | Pérdida val. 0,62538 en la misma prueba | MIT | Hugging Face |
| Otros TTS en inglés (p. ej. VITS, Tacotron2) | No disponible | No disponible | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks de alternativas en la información disponible.

## Limitaciones y advertencias

- Mejora marginal: la reducción de pérdida de validación (0,62538 a 0,57469) es pequeña y no se traduce en mejoras medibles de inteligibilidad en la prueba con Whisper Tiny.
- Entrenamiento con muy pocos datos: solo 48 grabaciones de entrenamiento y 8 de validación, lo que limita la generalización.
- Voz única: el embedding de hablante nulo restringe la salida a un único timbre experimental; no hay clonación ni control de hablante.
- Solo inglés: no soporta otros idiomas.
- Requiere vocoder externo: el checkpoint no genera audio por sí solo; hay que emparejarlo con SpeechT5 HiFi-GAN.
- No apto para producción: es una entrega de curso sin evaluación exhaustiva de calidad, sesgos ni robustez.
- Sesgos: no se documentan análisis de sesgos; al derivar de LJ Speech, hereda las características del corpus (voz femenina, inglés estadounidense).
- Riesgo de alucinación en texto: no aplica directamente, pero la síntesis puede producir artefactos o pronunciaciones incorrectas en texto fuera de dominio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías de calidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Piotrekdg88/audio-course-speecht5-ljspeech
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Curso de audio de Hugging Face (Unidad 6): https://huggingface.co/learn/audio-course/chapter6/hands_on
- Dataset LJ Speech: https://keithito.com/LJ-Speech-Dataset/
- Dataset Parquet: https://huggingface.co/datasets/bookbot/ljspeech_phonemes
- Dataset original en el Hub: https://huggingface.co/datasets/keithito/lj_speech
