# tokenaii/Replica-Preview-0.7B-EN

## Resumen

Replica Preview 0.7B EN es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por TokenAI, una startup fundada en mayo de 2025 por Assem Sabry. El modelo está diseñado para generar habla natural y clonación de voz basada en una grabación de referencia de un hablante que consiente su uso. Emplea una arquitectura autoregresiva T3 combinada con S3Gen, con una salida de audio a 24 kHz.

Con aproximadamente 746 millones de parámetros activos (reportados comercialmente como 0,7B), el modelo se posiciona en la categoría de TTS de tamaño medio, orientado a aplicaciones de producción que requieren baja latencia y calidad conversacional. No dispone de un catálogo fijo de locutores: la identidad de la voz se condiciona mediante una grabación de referencia, lo que permite clonación de voz sin necesidad de un inventario predefinido de hablantes.

La relevancia actual del modelo radica en su enfoque en clonación de voz con referencia y en su integración con la librería chatterbox, lo que facilita su despliegue en pipelines de generación de audio. El modelo está publicado en Hugging Face bajo el identificador `tokenaii/Replica-Preview-0.7B-EN`, con un tamaño de repositorio de 4,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoregresiva T3 + S3Gen |
| Parametros totales | 746.425.718 (~0,74B; reportado como 0,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Frecuencia de muestreo de salida | 24 kHz |
| Pipeline | text-to-speech |
| Libreria | chatterbox |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura autoregresiva T3 (text-to-token) combinada con S3Gen, un componente de generación de audio. Esta combinación es característica de los sistemas TTS modernos basados en difusión y modelos autoregresivos, donde T3 se encarga de la generación de tokens de audio y S3Gen produce la forma de onda final a 24 kHz. La model card menciona "diffusion" entre las etiquetas, lo que sugiere el uso de técnicas de difusión en alguna etapa del pipeline de generación.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La validación reportada por el autor incluye comparaciones de regresión, muestras de estrés de clonación de voz en inglés, mediciones de inferencia en CPU y GPU, comprobaciones de clipping y carga en directorios limpios. El autor indica explícitamente que la evaluación no estableció una puntuación validada de similitud de hablante, por lo que no se hacen afirmaciones no respaldadas al respecto.

## Capacidades

- Generación de voz en inglés (text-to-speech) con salida a 24 kHz.
- Clonación de voz basada en una grabación de referencia de un hablante que consiente su uso (preferiblemente de más de cinco segundos y con ruido de fondo limitado).
- Generación de habla conversacional natural.
- Soporte para enunciados cortos y largos en inglés.
- Generación reproducible con ajustes configurables de temperatura y muestreo (temperatura=0,8, top_p=0,95, top_k=1000, repetition_penalty=1,2).
- No se reporta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede generar respuestas de voz naturales en inglés para sistemas de atención telefónica o asistentes virtuales, condicionando la identidad de la voz mediante una grabación de referencia del locutor de la empresa.
- **Generación de audiolibros y narración**: con capacidad para enunciados largos y ajuste de temperatura y muestreo, el modelo puede narrar textos extensos en inglés manteniendo una voz consistente a partir de una referencia.
- **Clonación de voz para creadores de contenido**: creadores que desean generar contenido en audio con su propia voz pueden usar una grabación de referencia consentida para producir locuciones sin grabar cada pieza manualmente.
- **Prototipado de interfaces de voz**: desarrolladores que construyen asistentes de voz o aplicaciones de accesibilidad pueden integrar el modelo mediante la librería chatterbox para generar audio en inglés durante el desarrollo.
- **Doblaje y localización de contenido en inglés**: el modelo permite generar pistas de voz en inglés para vídeos, presentaciones o materiales formativos, condicionando la voz a un locutor de referencia.
- **Sistemas de lectura de texto (screen readers)**: integración en aplicaciones de accesibilidad que convierten texto en voz en inglés con una voz personalizable mediante referencia.
- **Generación de audio para videojuegos y experiencias interactivas**: producción de líneas de diálogo en inglés para personajes, usando referencias de voz distintas para cada personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación incluyó comparaciones de regresión, muestras de estrés de clonación de voz, mediciones de inferencia en CPU/GPU y comprobaciones de clipping, pero no se reportan métricas numéricas como MOS, WER ni puntuaciones de similitud de hablante.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Con ~0,74B parámetros en safetensors (aproximadamente 3 GB en fp32, ~1,5 GB en fp16), se estima que la inferencia en fp16 requiere alrededor de 2-4 GB de VRAM, aunque el autor no publica cifras concretas.
- **GPU recomendadas**: no disponible. El autor menciona mediciones de inferencia en CPU y GPU, pero no especifica modelos de GPU.
- **¿Cabe en GPU de consumo?**: probablemente sí, dado el tamaño del modelo (~0,74B parámetros), aunque no se confirma en la documentación.
- **Opciones de despliegue**: el modelo usa la librería chatterbox; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor advierte que el modelo puede requerir inferencia en GPU para uso en producción con baja latencia.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con modelos TTS alternativos (como XTTS, Bark, Tortoise TTS o Piper). Los datos disponibles no incluyen parámetros comparables de otros modelos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Replica Preview 0.7B EN | ~0,74B | No disponible | Inglés | No disponible | Hugging Face |
| Alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Alcance lingüístico**: el idioma validado es únicamente inglés; no se afirma soporte multilingüe.
- **Cobertura de género, edad y acento**: no verificada como dimensiones de evaluación etiquetadas.
- **Similitud de hablante**: varía según la calidad y duración de la grabación de referencia; no se ha establecido una puntuación validada de similitud.
- **Calidad de pausas, repetición y alucinación**: requieren revisión humana adicional o evaluación automatizada validada.
- **Latencia en producción**: el modelo puede requerir inferencia en GPU para uso de baja latencia.
- **Licencia**: no disponible; se desconoce si permite uso comercial. Es un caveat importante para producción.
- **Uso ético**: no debe usarse para suplantar a personas sin autorización; la clonación de voz debe basarse en un hablante que consienta.
- **Riesgo de alucinación**: la model card menciona que el comportamiento de alucinación requiere revisión adicional, lo que implica riesgo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tokenaii/Replica-Preview-0.7B-EN
- Página del proyecto Replica Preview: https://tokenai.llc/projects/replica-preview
- Página oficial del modelo: https://tokenai.llc/projects/models/replica-preview-0.7b-en
- Sitio web de TokenAI: https://assem.one
- Contacto: info@tokenai.llc
