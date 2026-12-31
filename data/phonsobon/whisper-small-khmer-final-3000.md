# phonsobon/Whisper-Small-Khmer-Final-3000

## Resumen

Whisper-Small-Khmer-Final-3000 es un modelo de reconocimiento automático del habla (ASR) especializado en jemer (khmer), desarrollado por el usuario de Hugging Face phonsobon. Se trata de un ajuste fino (fine-tuning) del modelo Whisper Small de OpenAI, partiendo del checkpoint intermedio phonsobon/Whisper-Small-Khmer-Final-v2. El modelo resuelve la transcripción de audio en jemer, un idioma de bajos recursos para el que los modelos ASR multilingües genéricos suelen ofrecer una precisión limitada.

El modelo emplea la arquitectura encoder-decoder transformer propia de la familia Whisper, con 241.734.912 parámetros totales según los metadatos del Hub, y se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 1,0 GB. Su relevancia radica en que ofrece una alternativa específica y ligera para transcripción en jemer, un caso de uso con demanda creciente en aplicaciones de accesibilidad, subtitulado y procesamiento de voz para comunidades jemeres.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (familia Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos, propia de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Whisper Small, un transformer encoder-decoder diseñado para ASR que procesa audio en ventanas de 30 segundos y genera transcripciones de forma autorregresiva. El checkpoint publicado es un ajuste fino del modelo phonsobon/Whisper-Small-Khmer-Final-v2, orientado específicamente al idioma jemer. Los metadatos del Hub confirman 241.734.912 parámetros, coherentes con el tamaño Small de la familia Whisper.

No se dispone de información sobre el número de tokens de audio utilizados en el ajuste fino, la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras). Toda esta información debe considerarse no disponible en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en jemer: transcripción de audio a texto en idioma km.
- Procesamiento de audio en ventanas de 30 segundos, según el diseño estándar de Whisper.
- Generación de transcripciones en texto jemer.
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al jemer (km) según los metadatos del modelo.
- No se documentan modos especiales como thinking mode, visión ni audio adicional más allá del ASR.

## Casos de uso

- Subtitulado automático de contenido en jemer: el modelo transcribe audio en jemer a texto, lo que permite generar subtítulos para vídeos, podcasts o material educativo dirigido a hablantes de jemer.
- Accesibilidad para personas con discapacidad auditiva: transcripción de conversaciones, conferencias o clases en jemer para generar actas o resúmenes escritos.
- Atención al cliente en jemer: integración en sistemas de call center para transcribir llamadas y alimentar sistemas de análisis o búsqueda posterior.
- Archivado y digitalización de audio histórico: conversión de grabaciones en jemer a texto indexable para archivos, bibliotecas o investigación lingüística.
- Procesamiento de voz en aplicaciones móviles: transcripción en dispositivos o servidores para asistentes de voz o dictado en jemer, aprovechando el tamaño relativamente reducido del modelo (241 millones de parámetros).
- Investigación lingüística y corpus: generación de transcripciones para construir corpus de jemer o evaluar modelos ASR en un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 241 millones de parámetros y pesos safetensors de aproximadamente 1 GB, la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, y con cuantización podría reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones específicas.
- GPU recomendadas: no disponible; por el tamaño del modelo, es plausible su ejecución en GPU consumer, pero no hay datos oficiales.
- Cabe en GPU consumer: no confirmado oficialmente; por el tamaño de parámetros es razonable esperar que funcione en GPUs consumer con suficiente VRAM, pero debe verificarse.
- Opciones de despliegue: no disponible; al ser un modelo Whisper en safetensors, podría integrarse en frameworks compatibles con Whisper, pero no se documentan opciones concretas (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Small-Khmer-Final-3000 | 241.734.912 | No disponible (ventana de audio de 30 s) | No disponible | Apache 2.0 | Gated en Hugging Face |
| Whisper Small (OpenAI) | No disponible en la información | No disponible | No disponible | No disponible en la información | Público |
| phonsobon/Whisper-Small-Khmer-Final-v2 | No disponible | No disponible | No disponible | No disponible en la información | No disponible en la información |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: los modelos ASR de la familia Whisper pueden generar transcripciones plausibles pero incorrectas en segmentos de audio ambiguo o ruidoso; no hay evaluación publicada para este checkpoint.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al jemer (km); su rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: no hay benchmarks publicados, no se documentan cuantizaciones ni opciones de despliegue, y el modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria. Se recomienda evaluar el modelo con datos propios antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/phonsobon/Whisper-Small-Khmer-Final-3000
- Modelo base: https://huggingface.co/phonsobon/Whisper-Small-Khmer-Final-v2
