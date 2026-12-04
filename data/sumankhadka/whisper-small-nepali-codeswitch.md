# sumankhadka/whisper-small-nepali-codeswitch

## Resumen

Whisper Small Nepali Code-Switch es un modelo de reconocimiento automático del habla (ASR) derivado de OpenAI Whisper Small, ajustado por el investigador sumankhadka dentro del proyecto Nepali Voice Lab. Su particularidad es que transcribe el habla nepalí que incorpora préstamos del inglés escribiendo esas palabras en alfabeto latino, tal como los hablantes las teclean habitualmente (por ejemplo, "मेरो phone को battery छिटो सकियो"), en lugar de transliterarlas al devanagari. Resuelve así un problema práctico del ASR nepalí: los modelos convencionales devuelven "कम्प्युटर" donde el usuario espera "computer".

El modelo parte de sumankhadka/whisper-small-nepali-slr54-4shards y continúa su entrenamiento sobre OpenSLR SLR54 con las referencias reescritas mediante una lista curada de 267 préstamos ingleses. Con 241,7 millones de parámetros y una arquitectura transformer encoder-decoder propia de Whisper, mantiene la ventana nativa de 30 segundos por segmento y soporta nepalí e inglés. Es relevante porque aborda el code-switching nepalí-inglés, omnipresente en el habla cotidiana y en contextos tecnológicos, con un coste de entrenamiento mínimo (86 minutos en una T4).

Se trata de un ajuste fino pequeño y de alcance acotado: el propio autor advierte que los resultados proceden de conjuntos de prueba reducidos y que el modelo no está pensado para transcripción de alto riesgo sin revisión humana. Su licencia CC BY-SA 4.0 y su tamaño contenido lo hacen adecuado para experimentación y prototipado en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana de audio nativa de 30 s por segmento (procesamiento por chunks con `chunk_length_s=30`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; admite las cuantizaciones habituales de transformers/Whisper, no verificadas) |
| Idiomas soportados | Nepalí (ne), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper Small estándar: transformer encoder-decoder con atención completa, preprocesado de audio a espectrograma mel y decodificación autorregresiva con tokens especiales de idioma y tarea. Se inicializa desde sumankhadka/whisper-small-nepali-slr54-4shards con idioma `ne` y tarea `transcribe`, y se ajusta durante 2.000 pasos con batch de 16, AdamW, learning rate 1e-5, schedule lineal, 100 pasos de warmup y semilla 42, en fp16 con gradient checkpointing sobre una única NVIDIA T4 (86 minutos).

Los datos de entrenamiento son OpenSLR SLR54 (© Google, CC BY-SA 4.0) con partición a nivel de hablante 80/10/10: los shards 0-3 completos (32.924 clips) más 4.024 clips con inglés de los shards 4-f, totalizando 36.551 clips. Las etiquetas se reescribieron con una lista curada de 267 préstamos ingleses (términos cotidianos, tecnológicos y científico-sanitarios), excluyendo nombres propios, meses, unidades y palabras con significado nepalí, y separando las posposiciones adjuntas ("computer मा"). Aproximadamente el 13% de los clips (4.900) contienen al menos una palabra reescrita. No se menciona RLHF ni DPO; la selección del checkpoint se hizo por menor CER de validación sobre 300 clips aleatorios.

## Capacidades

- Transcripción de voz a texto en nepalí con escritura de préstamos ingleses en alfabeto latino.
- Manejo de code-switching nepalí-inglés a nivel de palabra (palabras de la lista de préstamos).
- Reconocimiento de términos online y científico-sanitarios frecuentes (Facebook, Google, email, virus, cancer, oxygen).
- Procesamiento de audio largo mediante segmentación en chunks de 30 segundos.
- Salida en devanagari para el texto nepalí y en latín para los préstamos reconocidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de notas de voz personales: el modelo convierte audios cortos de habla nepalí mixta con inglés en texto que refleja cómo el usuario escribe habitualmente, gracias a la preservación del alfabeto latino en los préstamos.
- Prototipado de asistentes de voz para el mercado nepalí: sirve como componente ASR en pipelines de demostración donde los términos tecnológicos (email, upload, meeting) deben aparecer legibles en inglés.
- Investigación en code-switching: proporciona una línea base reproducible para estudiar la reescritura de préstamos y comparar estrategias de transliteración frente a escritura latina.
- Subtitulado de contenido educativo o divulgativo: adecuado para clips cortos y locución leída, que es el dominio de entrenamiento (frases leídas de SLR54).
- Evaluación de calidad ASR en nepalí: útil como referencia para medir CER/WER en conjuntos con hablantes no vistos, dado su particionado a nivel de hablante.
- Experimentación docente o de bajo presupuesto: su tamaño (241,7 M de parámetros) y su entrenamiento en una sola T4 permiten reproducir el ajuste fino en entornos con recursos limitados.
- Integración en demos web: el autor ofrece un Space de Hugging Face que ilustra el despliegue en navegador para pruebas interactivas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`).

Conjunto SLR54 (703 enunciados, 39 hablantes no vistos en entrenamiento):

| Modelo | CER vs referencias con préstamos reescritos | CER vs referencias originales en devanagari |
|---|---|---|
| whisper-small-nepali-slr54-4shards (base) | 7,7% | 6,5% |
| whisper-small-nepali-codeswitch | 6,8% | 8,0% |

Conjunto mixto nepalí-inglés (100 frases cotidianas con 215 palabras inglesas, un hablante no visto):

| Modelo | WER | CER | Palabras inglesas escritas en inglés |
|---|---|---|---|
| whisper-small-nepali-slr54-4shards (base) | 69,6% | 50,7% | 0% |
| whisper-small-nepali-codeswitch | 53,2% | 35,7% | 29% |

El recall de palabras inglesas es del 82% para términos de la lista de préstamos y del 11% para los que no están en ella. En frases de control puramente nepalíes el CER pasa de 10,9% a 11,5%.

Métricas de validación durante el entrenamiento (300 clips aleatorios):

| Paso | Train loss | Val loss | Val WER | Val CER |
|---|---|---|---|---|
| 500 | 0,060 | 0,146 | 28,1% | 8,7% |
| 1000 | 0,058 | 0,135 | 26,6% | 7,9% |
| 1500 | 0,048 | 0,126 | 24,2% | 7,2% |
| 2000 | 0,036 | 0,119 | 23,1% | 7,1% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,5-1 GB para los pesos (241,7 M de parámetros), más overhead de activaciones y del pipeline de audio; cómodo por debajo de 2-3 GB en la práctica.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Funciona en CPU para audios cortos, con mayor latencia; el autor entrenó en una única NVIDIA T4 (Kaggle).
- Opciones de despliegue: pipeline de transformers (`automatic-speech-recognition`), y en general los runners compatibles con Whisper (por ejemplo llama.cpp/whisper.cpp u Ollama no están confirmados en la informacion proporcionada); el tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-small-nepali-codeswitch | 241,7 M | 30 s por segmento | ne, en | CC BY-SA 4.0 | Ajuste específico para préstamos ingleses en latín |
| sumankhadka/whisper-small-nepali-slr54-4shards | 241,7 M (Whisper Small) | 30 s por segmento | ne | No disponible | Modelo base; escribe todo en devanagari |
| openai/whisper-small | 241,7 M | 30 s por segmento | Multilingüe (incluye ne) | Apache-2.0 | Modelo original de OpenAI; sin ajuste específico al nepalí |
| Modelos ASR nepalíes alternativos | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Los verbos y muletillas inglesas (please, wait, check, ok, actually) y la mayoría de marcas (WhatsApp, Zoom, eSewa) suelen quedar en devanagari, porque SLR54 apenas los contiene.
- Las frases completas en inglés se transliteran al devanagari en lugar de escribirse en latín.
- Las palabras inglesas raras fuera de la lista de préstamos se escriben mayoritariamente en devanagari (recall del 11%).
- Los números hablados suelen escribirse como dígitos (दस बजे → १० बजे).
- Entrenado con frases cortas leídas: se esperan más errores en audio conversacional, con ruido o de larga duración.
- No apto para transcripción de alto riesgo sin revisión humana.
- Los resultados declarados no están verificados y proceden de conjuntos de prueba pequeños; el propio autor los califica de indicativos.
- Riesgo de sesgo por el corpus SLR54 (locutores de lectura, dominio acotado) y posible infrarrepresentación de variedades dialectales.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las adaptaciones bajo la misma licencia; el modelo base original de OpenAI es Apache-2.0.
- Riesgo de alucinación inherente a Whisper en segmentos silenciosos o ruidosos; conviene aplicar umbrales de confianza y revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumankhadka/whisper-small-nepali-codeswitch
- Modelo base: https://huggingface.co/sumankhadka/whisper-small-nepali-slr54-4shards
- Demo en navegador: https://huggingface.co/spaces/sumankhadka/nepali-speech-to-text
- Corpus OpenSLR SLR54: https://www.openslr.org/54/
- Paper de Whisper (referencia arXiv del modelo): https://arxiv.org/abs/2212.04356
- Cita del corpus (Kjartansson et al., SLTU 2018): incluida en la model card del autor
