# TechnoBaptist/ZONOS3-Small

## Resumen

ZONOS3-Small es un modelo omni de audio y lenguaje desarrollado por Zyphra, publicado en Hugging Face bajo el identificador TechnoBaptist/ZONOS3-Small. Se trata de un modelo de mezcla de expertos (MoE) con 61.000 millones de parámetros totales y 3.900 millones activos, diseñado para unificar en una sola arquitectura tareas de texto a voz (TTS), reconocimiento automático de voz (ASR), traducción de habla y comprensión general de audio.

El modelo se apoya en un backbone híbrido de 48 capas que combina Gated DeltaNet con atención global y un MoE latente, acoplado al códec de audio Zyphra Audio Codec 1 (ZAC 1), que opera a 44,1 kHz con 10 libros de códigos y 15 fps. Cubre más de 100 idiomas de habla y 195 idiomas de traducción, e incorpora clonación de voz zero-shot, diseño de voz por descripción textual y generación de efectos de sonido y paisajes sonoros.

Su relevancia actual radica en que agrupa en un único modelo pesos abiertos (Apache 2.0) capacidades que habitualmente requieren pipelines separados de TTS, ASR y modelos de audio comprensivo, con control del formato de salida mediante lenguaje natural y soporte de tool calling en el formato de OpenAI. El tamaño del repositorio es de 499,4 GB, lo que refleja la presencia de múltiples formatos de pesos (safetensors y GGUF).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención global con MoE latente (48 capas) y códec de audio ZAC 1 |
| Parámetros totales | 61.000 millones |
| Parámetros activos | 3.900 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (formatos concretos no disponibles) |
| Idiomas soportados | Más de 100 idiomas de habla y 195 idiomas de traducción |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

ZONOS3-Small emplea un backbone de 48 capas que combina capas Gated DeltaNet (una arquitectura de espacio de estados lineal) con capas de atención global, organizadas como un MoE latente con 61.000 millones de parámetros totales y 3.900 millones activos por token. El modelo integra el códec de audio Zyphra Audio Codec 1 (ZAC 1), que representa el audio a 44,1 kHz con 10 libros de códigos y una tasa de 15 fps, lo que permite modelar conjuntamente habla, audio general y texto en un mismo espacio.

El entrenamiento ha utilizado dos conjuntos de datos abiertos publicados por Zyphra: Zyphra/ZONOS3-dataset, con audio de habla y etiquetas de ASR, y Zyphra/ZONOS3-Omni-Atlas, con etiquetas de tareas conversacionales. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá de la propia arquitectura híbrida.

## Capacidades

- Generación de voz (TTS) controlable mediante lenguaje natural, con control de entrega y entorno de grabación a través del prompt de sistema o del parámetro `instructions`.
- Clonación de voz zero-shot a partir de uno o varios clips de referencia de hasta 240 segundos en total, con o sin transcripciones.
- Diseño de voz a partir de una descripción escrita (por ejemplo, voz susurrada o con características concretas de locución).
- Uso de etiquetas inline en lenguaje natural como `[laughs]`, `[dog barking in the background]` o `[clears throat and pauses]`, además de 65 eventos sonoros no verbales canónicos y pausas temporizadas con `[pause:x]`.
- Generación de diálogos multi-hablante y escenas completas mediante etiquetas `[speaker:1]`, `[speaker:2]`, etc., cada una con su propio clip de referencia o descripción.
- Reconocimiento automático de voz (ASR) con formato de salida controlado por prompt: transcripciones limpias, turnos de hablante, etiquetado de cambio de idioma, tarjetas de enunciado en YAML/JSON o ASR descriptivo enriquecido.
- Traducción de habla a 195 idiomas de destino.
- Comprensión de audio (Omni): respuesta a preguntas abiertas y descripciones libres de eventos, hablantes y entornos de grabación.
- Generación de paisajes sonoros no verbales a partir de prompts de texto y continuación de clips de audio.
- Soporte de salidas estructuradas y de audio tool use en el formato de tool use de OpenAI.

## Casos de uso

- Atención al cliente automatizada con voz: el modelo puede gestionar conversaciones multi-turno con clonación de voz de marca y control de estilo mediante el prompt de sistema, manteniendo coherencia de hablante gracias a los clips de referencia de hasta 240 segundos.
- Doblaje y localización de contenidos: la traducción de habla a 195 idiomas combinada con clonación de voz zero-shot permite generar versiones dobladas preservando el timbre del hablante original a partir de un único clip de referencia.
- Accesibilidad y audiolibros: la generación de TTS con etiquetas de pausa, respiración y eventos no verbales permite producir narraciones con prosodia controlada y marcas de expresión sin postprocesado adicional.
- Transcripción estructurada de reuniones y entrevistas: el ASR controlado por prompt puede emitir tarjetas YAML/JSON con turnos de hablante, emociones y sonidos de fondo, integrándose directamente en pipelines de análisis de reuniones.
- Producción de escenas de audio y videojuegos: la generación de diálogos multi-hablante con etiquetas `[speaker:N]` y paisajes sonoros a partir de texto permite crear escenas completas con un solo modelo.
- Moderación y análisis de audio: las capacidades Omni de descripción de eventos, hablantes y entornos permiten clasificar y resumir clips de audio en flujos de moderación o monitorización.
- Asistentes de voz con tool calling: el soporte de tool use en formato OpenAI y salidas estructuradas permite construir agentes de voz que invocan herramientas externas durante la conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 61.000 millones de parámetros totales, la inferencia en precisión completa requeriría varios centenares de GB; el tamaño del repositorio (499,4 GB) incluye múltiples formatos y no permite inferir una cifra de VRAM concreta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible. La model card recomienda ZONOS3-Mini y sus runtimes WebGPU y GGML para navegadores, móviles y portátiles, lo que sugiere que ZONOS3-Small no está orientado a ese escenario.
- Opciones de despliegue: motor de inferencia nativo `zonos3-serve`, librería de Python y UI Studio del repositorio GitHub; también existe API alojada en Zyphra Inference Cloud. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Small | 61.000 M totales / 3.900 M activos | No disponible | Apache 2.0 | Hugging Face, Zyphra Inference Cloud |
| ZONOS3-Mini | No disponible | No disponible | No disponible | Mencionado por el autor como recomendado para navegadores, móviles y portátiles |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos omni de audio comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad; como modelo generativo de audio y texto, existe riesgo de transcripciones o descripciones inexactas.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; aunque se cubren más de 100 idiomas de habla y 195 de traducción, no se detalla la cobertura por tarea.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales de la plataforma Zyphra.
- Caveats para producción: el autor recomienda ZONOS3-Mini en lugar de ZONOS3-Small para navegadores, móviles y portátiles; el modelo no está pensado para entornos de consumo. No hay datos públicos de benchmarks ni de latencia para dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/ZONOS3-Small
- Blog de lanzamiento: https://www.zyphra.com/our-work/zonos3-small
- Repositorio GitHub: https://github.com/Zyphra/ZONOS3-Small
- API alojada: https://platform.zyphra.com/
- Dataset ZONOS3-dataset: https://huggingface.co/datasets/Zyphra/ZONOS3-dataset
- Dataset ZONOS3-Omni-Atlas: https://huggingface.co/datasets/Zyphra/ZONOS3-Omni-Atlas
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
