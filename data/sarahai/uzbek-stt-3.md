# sarahai/uzbek-stt-3

## Resumen

`uzbek-stt-3` es un modelo de reconocimiento automático del habla (ASR) para uzbeko, desarrollado por Sara Musaeva (cuenta `sarahai`) y publicado en Hugging Face. Se trata de un ajuste fino de `oyqiz/uzbek_stt`, un modelo basado en la arquitectura Wav2Vec2 de Meta AI, orientado a la transcripción de audio a texto en uzbeko con énfasis en dominios jurídicos y militares.

Con 315 millones de parámetros y un repositorio de 1,3 GB en formato safetensors, el modelo emplea `Wav2Vec2ForCTC` con decodificación CTC (Connectionist Temporal Classification), lo que permite transcribir audio sin necesidad de un modelo de lenguaje externo. Su licencia Apache 2.0 facilita el uso comercial y la integración en productos.

Su relevancia radica en cubrir una lengua de bajos recursos como el uzbeko, donde existen pocos modelos ASR públicos de calidad. Las más de 449.000 descargas registradas en el Hub indican una adopción notable dentro de la comunidad, probablemente por su disponibilidad abierta y su compatibilidad con el ecosistema Transformers y con endpoints de despliegue en Azure.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder con cabeza CTC) |
| Parametros totales | 315.472.545 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la entrada es audio a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2, un encoder transformer preentrenado de forma auto-supervisada sobre audio sin etiquetar y posteriormente ajustado con supervisión para reconocimiento del habla mediante una cabeza de clasificación CTC. La entrada esperada es audio mono a 16 kHz, y la salida es una secuencia de tokens decodificada directamente por `Wav2Vec2Processor.batch_decode` sin necesidad de un modelo de lenguaje externo.

El ajuste fino parte de `oyqiz/uzbek_stt` y, según la model card, se ha realizado principalmente sobre un conjunto de datos de temática jurídica y militar. No se especifican en la información disponible el número de horas de audio, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el uso de RLHF, DPO u otras técnicas de alineación, lo cual es habitual en modelos ASR. Un detalle técnico relevante es que el código de ejemplo del autor sustituye el token `[UNK]` por el carácter `ʼ` (apóstrofo modificador), lo que sugiere que el modelo puede emitir tokens desconocidos en ciertos contextos y que el autor recomienda un postprocesado específico para el uzbeko.

## Capacidades

- Transcripción de voz a texto en uzbeko a partir de audio a 16 kHz.
- Decodificación CTC directa sin modelo de lenguaje externo.
- Procesamiento de audio mediante la librería `transformers` (`Wav2Vec2ForCTC` y `Wav2Vec2Processor`).
- Compatibilidad con `torchaudio` para carga y remuestreo de audio.
- Soporte de despliegue mediante endpoints compatibles y Azure (según los tags del Hub).
- No dispone de capacidades de traducción, resumen, diálogo ni generación de texto libre.
- No soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al uzbeko.

## Casos de uso

- Transcripción de documentos jurídicos orales: el modelo se ha ajustado específicamente sobre datos legales, por lo que puede transcribir audiencias, declaraciones o grabaciones de procedimientos judiciales en uzbeko con vocabulario especializado.
- Dictado en entornos militares o de defensa: el ajuste sobre datos militares lo hace adecuado para transcribir comunicaciones o informes orales en ese dominio, siempre que se valide su precisión en el contexto concreto.
- Subtitulado automático de contenido en uzbeko: integrado en un pipeline de `transformers` con `torchaudio`, permite generar subtítulos para vídeo o audio en uzbeko, con remuestreo a 16 kHz.
- Digitalización de archivos sonoros: grabaciones históricas o administrativas en uzbeko pueden convertirse a texto para su indexación y búsqueda, aprovechando la licencia Apache 2.0 para uso institucional.
- Integración en asistentes de voz para uzbeko: al ser un modelo ASR ligero (315 M de parámetros), puede desplegarse en servidores modestos o en endpoints gestionados para alimentar interfaces de voz en uzbeko.
- Análisis de llamadas o grabaciones de atención al cliente: transcripción por lotes para extraer texto de conversaciones en uzbeko y aplicar posteriormente análisis de sentimiento o búsqueda de palabras clave.
- Investigación en ASR de bajos recursos: sirve como punto de partida para ajustes finos adicionales en uzbeko o como referencia comparativa en estudios sobre lenguas túrquicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB para los pesos (315 M de parámetros), más overhead de activaciones y procesador de audio; en la práctica, entre 2 y 3 GB de VRAM.
- VRAM estimada en fp16: alrededor de 0,7 GB para los pesos, con un total práctico de 1,5 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3050, RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas, aunque las GPU de gama alta están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con PyTorch, `torchaudio` para preprocesado, endpoints compatibles con la API de Hugging Face, Azure (según los tags del Hub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas orientadas a modelos de lenguaje y no a ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sarahai/uzbek-stt-3` | 315 M | Audio 16 kHz | Uzbeko | Apache 2.0 | Hugging Face |
| `oyqiz/uzbek_stt` | no disponible | Audio 16 kHz | Uzbeko | no disponible | Hugging Face (modelo base) |
| Whisper (OpenAI) | 39 M – 1,55 B según variante | Audio 16 kHz, ventana de 30 s | Multilingüe (incluye uzbeko) | MIT | Abierto |
| Wav2Vec2 base (Meta) | 95 M | Audio 16 kHz | Multilingüe (preentrenado) | MIT / Apache 2.0 según variante | Abierto |

El modelo se posiciona como una alternativa especializada en uzbeko frente a soluciones genéricas multilingües como Whisper, con la ventaja de un ajuste específico en dominios jurídico y militar, pero sin datos públicos de benchmarks que permitan comparar su precisión frente a Whisper en uzbeko.

## Limitaciones y advertencias

- El ajuste se ha realizado principalmente sobre datos jurídicos y militares, por lo que el rendimiento puede degradarse en otros dominios (conversación informal, medios de comunicación, etc.).
- Riesgo de alucinación y de errores de transcripción en audio con ruido, acentos marcados o vocabulario fuera del dominio de entrenamiento.
- El código del autor reemplaza `[UNK]` por `ʼ`, lo que indica que el modelo puede emitir tokens desconocidos; es necesario aplicar ese postprocesado para obtener texto limpio.
- Soporte limitado al uzbeko; no está entrenado para otros idiomas ni para cambio de código (code-switching).
- No se documentan datos sobre sesgos, composición del dataset ni evaluación cuantitativa, lo que dificulta estimar su fiabilidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que los datos de entrenamiento (jurídicos y militares) no impongan restricciones adicionales no reflejadas en la licencia.
- La model card es mínima y no incluye información sobre el proceso de entrenamiento, hiperparámetros ni métricas de validación.
- No se recomienda su uso en aplicaciones críticas de seguridad sin una validación exhaustiva en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/sarahai/uzbek-stt-3
- Modelo base: https://huggingface.co/oyqiz/uzbek_stt
- Documentación de Wav2Vec2 en Transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Repositorio de Transformers: https://github.com/huggingface/transformers
