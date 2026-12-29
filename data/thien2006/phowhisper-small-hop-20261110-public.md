# thien2006/phowhisper-small-hop-20261110-public

## Resumen

PhoWhisper-small-hop-20261110-public es un fine-tune del modelo de reconocimiento automático del habla vinai/PhoWhisper-small, orientado a la transcripción de audio vietnamita en contextos de reuniones, sesiones parlamentarias, ruedas de prensa, reportajes y podcasts conversacionales. Lo publica el usuario thien2006 en Hugging Face y se distribuye en formato safetensors con 241.734.912 parámetros y un tamaño de repositorio de 1.0 GB.

El modelo parte de la arquitectura Whisper-small, un transformer encoder-decoder diseñado para ASR supervisado, y ha sido afinado sobre 346 horas de audio vietnamita junto con 56 muestras sintéticas de lectura de números. El autor reporta mejoras sustanciales en la tasa de error de palabras (WER) frente al modelo base, pasando de 5,8% a 3,3% en validación, de 11,3% a 6,2% en test y de 12,5% a 6,9% en dos archivos de reunión reales no utilizados en entrenamiento.

Es relevante porque cubre un caso de uso poco atendido en ASR vietnamita: audio conversacional de reuniones con múltiples hablantes, ruido de fondo y terminología parlamentaria o periodística, donde los modelos multilingües genéricos suelen degradarse. No obstante, la licencia no está disponible en los metadatos, las etiquetas de entrenamiento fueron generadas automáticamente por Gemini lite sin verificación humana y el modelo no cuenta con descargas ni valoraciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper-small de vinai/PhoWhisper-small, un transformer encoder-decoder pensado para transcripción de audio mono con sampling de 16 kHz. El fine-tuning se realizó sobre 346 horas de audio vietnamita procedente de sesiones de la Asamblea Nacional (Quốc hội), ruedas de prensa, reportajes y podcasts conversacionales, más 56 muestras sintéticas de lectura de números diseñadas para reducir errores en cifras escritas.

Las transcripciones de entrenamiento fueron generadas automáticamente con Gemini lite y los marcas temporales se alinearon mediante forced alignment con wav2vec2. La model card indica que las etiquetas de entrenamiento conservan exactamente lo dicho y que los números se escriben en forma verbal (con letras), lo cual condiciona el formato de salida esperado. El autor aconseja instruir al modelo con `language=vi` y `task=transcribe`, y habilitar anti-repetición (`no_repeat_ngram_size`) durante la inferencia para evitar bucles de decodificación.

## Capacidades

- Transcripción automática de audio en vietnamita (pipeline `automatic-speech-recognition`).
- Orientación específica a audio conversacional de reuniones, sesiones parlamentarias, ruedas de prensa y podcasts.
- Manejo de números hablados escrito en letras como resultado del entrenamiento con muestras sintéticas.
- Detección a nivel de modelo del idioma (`language=vi`) y de la tarea (`transcribe`) mediante el formato estándar de Whisper.
- No dispone de soporte de tool calling, function calling, agentes, visión, audio a texto multimodal ni modo thinking: no es una capacidad de este tipo de modelo.
- No se han documentado capacidades multilingües adicionales; el entrenamiento y las etiquetas son únicamente vietnamitas.

## Casos de uso

- Transcripción de actas parlamentarias: el modelo se ha entrenado sobre sesiones reales de la Asamblea Nacional vietnamita, lo que permite transcribir discursos largos con terminología institucional y voces de múltiples diputados, reduciendo el trabajo manual de actas.
- Resumen y documentación de reuniones corporativas: al mejorar el WER en audio de reunión real (6,9% frente a 12,5% del base en los dos archivos de prueba), es adecuado para generar actas, notas y búsqueda textual de reuniones internas en vietnamita.
- Subtitulado de ruedas de prensa y reportajes: el entrenamiento sobre habla periodística y reporta valor añadido para generar subtítulos o transcripciones indexables de boletines informativos.
- Indexación y búsqueda de podcasts conversacionales: facilita pipelines de transcripción en bruto para archivar contenido en vietnamita, con la ventaja de que el modelo base y el fine-tune comparten la misma API de Whisper.
- Sistemas de accesibilidad para el idioma vietnamita: transcripción en directo o diferida de eventos, clases o videollamadas con estudiantes y público vietnamita donde se requiera salida en texto.
- Procesamiento de archivos numéricos dictados: las 56 muestras sintéticas de lectura de números aportan cobertura para informes financieros o lecturas de cifras aofficial, siempre que el formato de salida en letras sea aceptado por el consumidor final.
- Pipeline de ASR combinado con un LLM downstream: puede servir como etapa inicial de entrada de audio para un asistente conversacional vietnamita, exponiendo las notas como texto para un modelo de razonamiento.

## Benchmarks y rendimiento

El autor publica únicamente WER calculado contra etiquetas generadas por Gemini lite, sin verificación humana. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, FLEURS o similares) en la información disponible.

| Tanda | small original | Modelo |
|---|---|---|
| Val | 5,8% | 3,3% |
| Test | 11,3% | 6,2% |
| 2 archivos de reunión real (no usados en entrenamiento) | 12,5% | 6,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~242 M de parámetros en safetensors, se puede ejecutar en GPU con menos de 1 GB de VRAM en precisión bf16/fp16; las cifras exactas no están documentadas.
- GPU recomendadas: cualquier GPU con suficiencia de memoria para un modelo de este tamaño; en la práctica, tarjetas de consumo (RTX 3060, 4060, 4090) son suficientes. No se ha especificado un hardware de referencia.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica, llama.cpp soporta Whisper mediante ggml-whisper con conversión a GGUF, y Whisper también puede servirse con Faster-Whisper o WhisperX si se convierte a ct2/ctranslate2. No se han publicado instrucciones de despliegue concretas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| vinai/PhoWhisper-small (base) | no disponible en la ficha, pero es el mismo esqueleto Whisper-small (~242 M) | no disponible | no disponible | vi | WER en Val 5,8%, Test 11,3%, reunión real 12,5% |
| thien2006/phowhisper-small-hop-20261110-public | 241.734.912 | no disponible | no disponible | vi | WER en Val 3,3%, Test 6,2%, reunión real 6,9% |
| openai/whisper-small | ~242 M | no disponible | MIT (según la ficha pública de Whisper de OpenAI) | multilingüe | Sin adaptación específica al vietnamita conversacional; no hay resultados comparativos publicados para esta tanda |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento fueron generadas automáticamente por Gemini lite y no han sido revisadas por humanos; el WER reportado mide la coincidencia con esas etiquetas, no con transcripciones de referencia humanas.
- La licencia no está disponible en los metadatos del Hub ni en la model card, por lo que no se puede afirmar que el uso comercial esté permitido. Es necesario contactar con el autor antes de cualquier despliegue en producción.
- El modelo está entrenado exclusivamente en vietnamita y no se ha documentado su comportamiento en otros idiomas.
- Se recomienda activar anti-repetición (`no_repeat_ngram_size`) en inferencia; de lo contrario, la decodificación de Whisper puede entrar en bucles.
- Los números hablados se emiten en letras, no en dígitos; los consumidores que esperen cifras numéricas deben normalizar la salida.
- Al ser un fine-tune de Whisper-small, hereda sesgos y errores del modelo base en acentos, calidad de audio y solapamiento de hablantes; la transcripción de reuniones con varias voces simultáneas puede degradarse.
- El repositorio no registra descargas ni valoraciones, y la información sobre cuantización y contexto es limitada.
- Riesgo de alucinación en pasajes silenciosos o con música, habitual en Whisper; no es un modelo validado específicamente para audio no verbal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thien2006/phowhisper-small-hop-20261110-public
- Modelo base: https://huggingface.co/vinai/PhoWhisper-small
