# Neurobrix/canary-qwen-2.5b-nbx

## Resumen

Neurobrix/canary-qwen-2.5b-nbx es una conversión y empaquetado del modelo NVIDIA Canary-Qwen 2.5B, un sistema de reconocimiento automático del habla (ASR) basado en la arquitectura FastConformer de NVIDIA combinada con un decodificador Qwen de 2.5B parámetros. El modelo original pertenece a la familia Canary de NVIDIA y está diseñado para transcripción de audio con soporte de contextualización mediante prompts de texto.

La versión publicada por Neurobrix (sufijo "nbx") se distribuye en el formato y la librería propios de Neurobrix, con kernels Triton para inferencia local, y mantiene el pipeline de `automatic-speech-recognition`. El repositorio ocupa 15,4 GB y está sujeto a acceso restringido (gated) en Hugging Face, por lo que requiere aceptar las condiciones de uso antes de la descarga.

Su relevancia radica en que ofrece una alternativa de transcripción de alta precisión (el modelo base de NVIDIA reporta tasas de error competitivas en benchmarks de ASR en inglés) ejecutable en infraestructura local mediante el stack Neurobrix, aunque la documentación pública de esta conversión concreta es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder Qwen (2.5B) |
| Parámetros totales | 2,5B (según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato nbx propietario; el repo ocupa 15,4 GB) |
| Idiomas soportados | no disponible en la model card; el modelo base Canary está orientado a inglés |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato Neurobrix (nbx); no se indica safetensors ni GGUF |
| Librería | neurobrix |
| Pipeline | automatic-speech-recognition |
| Modelo base | nvidia/canary-qwen-2.5b |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base nvidia/canary-qwen-2.5b combina un encoder FastConformer (variante de Conformer con downsampling de atención) para procesar características de audio con un decoder basado en Qwen de 2,5B parámetros que genera la transcripción token a token. Esta hibridación permite aprovechar la capacidad de modelado de lenguaje de un LLM para mejorar la precisión de la transcripción y admitir prompts de contexto (por ejemplo, listas de palabras o dominios específicos).

La versión de Neurobrix no documenta detalles adicionales de entrenamiento: no se indica el número de tokens de audio utilizados, la composición del dataset, ni si hubo etapas de ajuste fino o RLHF en esta conversión. Tampoco se especifican innovaciones técnicas propias más allá del uso de kernels Triton para inferencia local, que es el rasgo distintivo del stack Neurobrix.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Procesamiento de audio con encoder FastConformer y decodificación con un LLM Qwen de 2,5B.
- Inferencia local con kernels Triton (tag `triton`, `local-inference`).
- Posible contextualización mediante prompts de texto heredada del modelo base Canary (no confirmado en la model card de esta conversión).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés.
- Capacidades especiales (visión, audio de entrada sí, thinking mode): entrada de audio; sin confirmación de otras modalidades.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio en texto con un decoder LLM de 2,5B, adecuado para generar actas y resúmenes posteriores en pipelines locales.
- Subtitulado de vídeo y podcasts: integración en flujos de postproducción donde se requiere transcripción precisa en inglés sin depender de APIs en la nube.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones para extraer intenciones, palabras clave y métricas de calidad mediante el prompt de contexto del modelo.
- Generación de datos para entrenamiento de ASR: uso del modelo como pseudo-etiquetador para crear corpus transcritos a partir de audio no etiquetado.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones locales con requisitos de privacidad.
- Investigación en ASR: evaluación y comparación de arquitecturas híbridas Conformer+LLM en entornos controlados con kernels Triton.
- Sistemas de dictado offline: despliegue en estaciones de trabajo sin conexión gracias a la inferencia local con el stack Neurobrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 15,4 GB, lo que sugiere pesos en precisión alta (posiblemente FP16/BF16) y un requisito de VRAM en torno a 8-16 GB según el formato de carga, aunque no se confirma.
- GPU recomendadas: no disponible. Por tamaño (2,5B) y uso de Triton, cabría esperar compatibilidad con GPUs NVIDIA Ampere o superiores (A100, H100, RTX 3090/4090), pero no está documentado.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 2,5B es manejable en GPUs de consumo con 8-16 GB de VRAM si la cuantización lo permite, pero la model card no lo especifica.
- Opciones de despliegue: librería `neurobrix` con kernels Triton; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/canary-qwen-2.5b-nbx | 2,5B | no disponible | CC-BY-4.0 | Gated en HF | Conversión Neurobrix con Triton |
| nvidia/canary-qwen-2.5b | 2,5B | no disponible | no disponible en la información | HF (modelo base) | Modelo original de NVIDIA |
| Whisper large-v3 | ~1,55B | 30 s por ventana | MIT (según versión) | Abierto | ASR multilingüe ampliamente usado |
| Parakeet TDT 0.6B (NVIDIA) | 0,6B | no disponible | no disponible en la información | HF | ASR rápido en inglés de NVIDIA |

La comparativa se basa en conocimiento general de la familia Canary y de modelos ASR populares; los datos de licencia y contexto de los modelos alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card de esta conversión es mínima: no hay datos de idiomas, contexto, cuantización ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga, lo que puede bloquear automatizaciones.
- El formato de pesos es propietario (nbx) y depende de la librería `neurobrix`; no hay evidencia de compatibilidad con ecosistemas estándar como transformers, vLLM o llama.cpp.
- El modelo base está orientado a inglés; el soporte multilingüe no está confirmado y probablemente sea limitado.
- Riesgo de alucinación inherente al decoder LLM en pasajes de audio ambiguo o con ruido; no hay documentación sobre mitigaciones.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base NVIDIA, que pueden imponer restricciones adicionales.
- No se documentan sesgos conocidos ni evaluaciones de robustez en esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/canary-qwen-2.5b-nbx
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
