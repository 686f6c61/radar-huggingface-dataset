# shtarty/whisper-large-v3-turbo-ct2-int8

## Resumen

whisper-large-v3-turbo-ct2-int8 es una conversión a CTranslate2 con cuantización int8 del modelo openai/whisper-large-v3-turbo, publicada por el usuario shtarty. No se trata de un modelo nuevo ni de un fine-tuning: es el mismo conjunto de pesos de OpenAI reempaquetado para su uso con faster-whisper, una implementación de inferencia optimizada que reduce latencia y consumo de memoria frente a la implementación de referencia de Transformers.

El modelo resuelve el problema del despliegue eficiente de reconocimiento automático de voz (ASR) en entornos con recursos limitados. Frente a los 1,6 GB del checkpoint en fp16, esta versión ocupa 0,8 GB y requiere aproximadamente 1,2 GB de VRAM en GPU NVIDIA usando el tipo de cómputo `int8_float16`, lo que permite ejecutarlo en GPUs de consumo e incluso en modo CPU con cuantización int8 pura.

Es relevante porque whisper-large-v3-turbo es la variante destilada de Whisper large-v3, con menos capas de decodificador y por tanto mucho más rápida que large-v3, y esta conversión mantiene esa ventaja añadiendo compresión de pesos. El autor indica que, en pruebas propias de dictado en ruso, inglés y hebreo, el texto generado coincidió con el del modelo fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), convertido a CTranslate2 |
| Parametros totales | no disponible (el repo ocupa 0,8 GB en int8; el checkpoint fp16 original, 1,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | int8_float16 (GPU), int8 (CPU y GPUs GTX 10xx) |
| Idiomas soportados | multilingue (heredados de Whisper large-v3-turbo) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atención completa que procesa espectrogramas Mel de 30 segundos y genera tokens de texto, con tokens especiales para detección de idioma, marcas de tiempo y tareas de transcripción o traducción. La variante turbo de large-v3 reduce el número de capas del decodificador respecto a large-v3, lo que rebaja el coste de decodificación manteniendo el encoder de large-v3. No se ha realizado ningún entrenamiento adicional en esta conversión: el autor solo aplica `ct2-transformers-converter` con `--quantization int8_float16` usando CTranslate2 4.7.1 y copia `tokenizer.json` y `preprocessor_config.json`.

No se dispone de información sobre el dataset de entrenamiento original en la información proporcionada; se hereda íntegramente del modelo base de OpenAI. La innovación técnica de esta publicación es exclusivamente de despliegue: la cuantización int8 de pesos reduce el tamaño a la mitad y habilita inferencia con faster-whisper, que implementa decodificación por lotes y gestión de memoria más eficiente que la librería de referencia.

## Capacidades

- Transcripción de voz a texto multilingüe, con detección automática de idioma.
- Traducción de voz a texto en inglés desde otros idiomas (tarea translate de Whisper).
- Generación de marcas de tiempo a nivel de segmento y de palabra (según configuración de faster-whisper).
- Procesamiento de audio con ruido moderado y múltiples hablantes, sin diarización nativa.
- Ejecución en GPU con `compute_type="int8_float16"` y en CPU con `compute_type="int8"`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene modo thinking, visión ni audio más allá de la entrada de voz.

## Casos de uso

- Dictado por pulsar para hablar en escritorio: el autor lo usa en una aplicación local de dictado para Windows; los 0,8 GB y los ~1,2 GB de VRAM permiten tenerlo residente en segundo plano sin competir por memoria con otras aplicaciones.
- Transcripción de reuniones y notas de voz: la ventana de 30 s por segmento y las marcas de tiempo permiten trocear audio largo y generar subtítulos sincronizados.
- Subtitulado automático de vídeo: la salida con timestamps se integra en pipelines de postproducción para generar ficheros SRT sin intervención manual.
- Asistentes de voz en local: al ser multilingüe y ejecutable en CPU con int8, sirve para prototipos de interfaz por voz en dispositivos sin GPU dedicada.
- Procesamiento por lotes de archivos de audio: faster-whisper permite batchear segmentos, de modo que el modelo se usa para transcribir grandes volúmenes de grabaciones en servidores con una sola GPU de gama media.
- Traducción de audio a inglés: para contenidos en otros idiomas que necesitan una versión textual en inglés sin pasar por un traductor externo.
- Aplicaciones de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, con latencia baja gracias a la variante turbo y a la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo afirma que, en sus pruebas de dictado en ruso, inglés y hebreo, la salida de texto coincidió con la del modelo fp16. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: ~1,2 GB en GPU NVIDIA con `compute_type="int8_float16"`; en CPU, el modelo ocupa 0,8 GB en disco y algo menos en RAM con int8.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor menciona explícitamente GTX 10xx, que deben usar `compute_type="int8"` en lugar de `int8_float16`.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM, incluidas GTX 1050/1060, RTX 2060, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: faster-whisper (librería prevista), CTranslate2 directamente; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada; la variante turbo es sensiblemente más rápida que large-v3 por su decodificador reducido, pero no se aportan medidas concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shtarty/whisper-large-v3-turbo-ct2-int8 | no disponible (0,8 GB int8) | 30 s por segmento | CTranslate2 int8 | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible (1,6 GB fp16) | 30 s por segmento | safetensors / PyTorch | MIT | Hugging Face |
| openai/whisper-large-v3 | no disponible | 30 s por segmento | safetensors / PyTorch | MIT | Hugging Face |
| Conversiones CT2 de large-v3 | no disponible | 30 s por segmento | CTranslate2 | MIT | Hugging Face (múltiples autores) |

La comparación relevante es frente al checkpoint original de OpenAI: misma licencia y mismos pesos, pero la mitad de tamaño y menor consumo de VRAM. Frente a large-v3, la variante turbo sacrifica algo de precisión en favor de velocidad de decodificación. No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Alucinaciones en audio silencioso, ruidoso o con música: Whisper puede generar texto inventado, un comportamiento conocido del modelo base que esta conversión no corrige.
- Sesgos heredados del entrenamiento de OpenAI: posible peor rendimiento en acentos, dialectos y variedades lingüísticas poco representadas en los datos originales.
- Sin diarización de hablantes: no distingue quién habla en una conversación múltiple.
- Ventana de 30 segundos por segmento: audios más largos requieren troceado y gestión manual de solapamientos para evitar cortes en palabras.
- La cuantización int8 puede introducir pequeñas diferencias respecto a fp16; el autor solo verificó coincidencia en tres idiomas y en tareas de dictado, no en traducción ni en audio difícil.
- No sirve para tareas de texto, código o razonamiento: es exclusivamente un modelo ASR.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones del modelo base de OpenAI y citar la autoría original.
- Repositorio con muy pocas descargas y sin validación comunitaria: conviene evaluar el WER en el dominio propio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shtarty/whisper-large-v3-turbo-ct2-int8
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
