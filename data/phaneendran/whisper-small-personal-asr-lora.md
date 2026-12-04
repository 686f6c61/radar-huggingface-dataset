# PhaneendraN/whisper-small-personal-asr-lora

## Resumen

Whisper-small personal-voice decoder LoRA es un adaptador PEFT (LoRA) entrenado sobre el decodificador de openai/whisper-small para reconocimiento automático de voz (ASR) de un único hablante. Lo desarrolla Venkat Phaneendra Nittala (usuario PhaneendraN en Hugging Face) como parte de Muse, un proyecto personal de IA offline, y está pensado para transcribir la voz del propio autor: inglés con acento de Mumbai y alternancia de código con hindi.

El modelo no es un ASR de propósito general, sino un ajuste fino de un solo hablante sobre whisper-small (arquitectura transformer encoder-decoder de OpenAI, 244 millones de parámetros en el modelo base). El encoder se congela y solo se adapta el decodificador mediante LoRA con rango 16 y alpha 32, lo que reduce drásticamente el coste de entrenamiento: 35,6 minutos de audio propio (571 clips) y 2 épocas.

Su relevancia es acotada pero ilustrativa: demuestra que un adaptador LoRA pequeño sobre un modelo base congelado puede mejorar el WER de un hablante concreto (de 4,49 % a 3,15 % en un conjunto de prueba de 45 clips) y documenta un hallazgo práctico relevante, que la identificación de idioma de whisper-small clasifica erróneamente inglés con acento indio como hindi, por lo que conviene forzar `language="en"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con adaptador LoRA en el decodificador |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16; el modelo base whisper-small tiene 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), con alternancia de código hindi en el hablante de entrenamiento |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/whisper-small, un transformer encoder-decoder con atención estándar y ventana de audio de 30 segundos. El encoder permanece congelado y sus salidas se cachean durante el entrenamiento; los módulos LoRA (r=16, alpha=32, dropout=0,05) se insertan en la autoatención, la atención cruzada y las capas feed-forward del decodificador.

El entrenamiento usó 35,6 minutos de voz del propio autor (571 clips) con AdamW, learning rate 1e-3, batch de 4, schedule coseno y 2 épocas. No se menciona RLHF ni DPO. Los datos de audio no se publican. La innovación principal es de bajo coste: adaptar solo el decodificador con LoRA permite personalizar un ASR con recursos mínimos y sin tocar los pesos del modelo base.

## Capacidades

- Transcripción de voz a texto en inglés para un único hablante (el autor), con acento de Mumbai y alternancia de código hindi.
- Reconocimiento automático de voz (pipeline `automatic-speech-recognition`) sobre audio de hasta 30 segundos por segmento.
- Mejora del WER y CER respecto al modelo base en el hablante de entrenamiento cuando se fuerza `language="en"`.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: solo inglés; el modelo base sí es multilingüe, pero el adaptador está ajustado a un hablante angloparlante.
- No incluye visión ni audio generativo; es exclusivamente ASR.

## Casos de uso

- Transcripción personal offline: integrar el adaptador en el proyecto Muse para dictar notas de voz propias sin conexión, aprovechando que el modelo base cabe en hardware modesto y el adaptador es minúsculo.
- Asistentes de voz personales: usar el modelo como capa de ASR en un asistente doméstico que solo escucha al usuario propietario, reduciendo errores en su acento concreto.
- Dictado en entornos con acento indio: desplegar el adaptador para transcribir reuniones o apuntes de hablantes con acento de Mumbai, forzando `language="en"` para evitar la clasificación errónea como hindi.
- Investigación sobre personalización de ASR: servir como referencia reproducible de cómo un LoRA de rango 16 sobre el decodificador mejora el WER con menos de 40 minutos de audio.
- Prototipado de pipelines PEFT: ejemplo práctico de carga con `PeftModel.from_pretrained` sobre un modelo base congelado para experimentar con adaptadores de bajo coste.
- Transcripción de audio corto en aplicaciones móviles o edge: al ser un adaptador pequeño sobre whisper-small, puede combinarse con cuantización del modelo base para despliegue en dispositivos con recursos limitados.
- Evaluación de sesgos de identificación de idioma: útil para estudiar y documentar el comportamiento erróneo de Whisper con acentos no nativos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (habla leída reservada, 45 clips, 445 palabras):

| Modelo | WER | CER |
|---|---|---|
| whisper-small (idioma automático) | 4,49 % | 2,14 % |
| whisper-small + este LoRA (language=en) | 3,15 % | 1,52 % |

El propio autor advierte que el conjunto de prueba es pequeño y de un solo hablante, por lo que la mejora es solo indicativa. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de tamaño despreciable (repo de 0,0 GB); el modelo base whisper-small requiere aproximadamente 1 GB en fp32 y menos de 500 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares, e incluso en CPU.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor), y potencialmente llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este adaptador (whisper-small + LoRA) | 244 M (base) + LoRA r16 | 30 s | Inglés (un hablante) | MIT | Personalización de un hablante |
| openai/whisper-small | 244 M | 30 s | Multilingüe | MIT | ASR general |
| openai/whisper-base | 74 M | 30 s | Multilingüe | MIT | ASR general ligero |
| openai/whisper-medium | 769 M | 30 s | Multilingüe | MIT | ASR general de mayor precisión |

No se dispone de comparativas de rendimiento con otros adaptadores personales en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con un único hablante: el rendimiento en otras voces, acentos o idiomas no está garantizado y probablemente sea peor que el del modelo base.
- Conjunto de prueba muy pequeño (45 clips, 445 palabras): la mejora de WER es indicativa, no concluyente.
- La identificación automática de idioma de Whisper clasifica erróneamente inglés con acento indio como hindi; es obligatorio forzar `language="en"` para obtener los resultados reportados.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios o habla solapada.
- Sesgos potenciales derivados del único hablante y del acento concreto; no representa diversidad lingüística.
- Licencia MIT, que permite uso comercial, pero el autor no publica los datos de entrenamiento ni garantiza su idoneidad para producción.
- No apto para aplicaciones multilingües ni para transcripción de múltiples hablantes.
- El adaptador depende del modelo base openai/whisper-small; cualquier cambio en este afecta al comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhaneendraN/whisper-small-personal-asr-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
