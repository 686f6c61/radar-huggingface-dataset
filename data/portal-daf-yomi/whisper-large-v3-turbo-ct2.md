# portal-daf-yomi/whisper-large-v3-turbo-ct2

## Resumen

Whisper large-v3-turbo CT2 es una conversión al formato CTranslate2 del modelo portal-daf-yomi/whisper-large-v3-turbo, un ajuste fino de Whisper large-v3-turbo orientado al reconocimiento automático de voz en hebreo con especial énfasis en el Talmud y el ciclo de estudio del Daf Yomi. Lo desarrolla el proyecto portal-daf-yomi, que también publica el dataset de entrenamiento portal-daf-yomi-whisper-talmud-dataset. El modelo resuelve un problema muy concreto: la transcripción de grabaciones de estudio talmúdico, un dominio con vocabulario arameo-hebreo, terminología jurídica y una estructura discursiva muy alejada del hebreo moderno estándar.

La relevancia de esta ficha es doble. Por un lado, es un ejemplo de especialización vertical de Whisper sobre un dominio religioso y académico poco representado en los corpus generales. Por otro, la conversión a CTranslate2 permite ejecutar el modelo con faster-whisper, lo que reduce requisitos de memoria y mejora el rendimiento en comparación con la implementación original de PyTorch.

El repositorio es de acceso restringido (gated): requiere aceptar condiciones en Hugging Face. El tamaño del repo es de 1,6 GB, coherente con los pesos en formato CTranslate2 de un modelo Whisper turbo. La licencia declarada es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CTranslate2 |
| Parametros totales | no disponible (deriva de Whisper large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; el repo ocupa 1,6 GB) |
| Idiomas soportados | he (hebreo) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (libreria ctranslate2) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper: un transformer encoder-decoder con atención completa, diseñado para transcripción de audio en ventanas de 30 segundos. La variante large-v3-turbo reduce el número de capas del decoder respecto a large-v3, lo que disminuye la latencia de decodificación manteniendo la calidad del encoder. Sobre esta base, portal-daf-yomi aplica un ajuste fino supervisado con el dataset portal-daf-yomi-whisper-talmud-dataset, centrado en audio de estudio talmúdico en hebreo.

No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset, ni si se emplearon técnicas de aumento de datos o regularización específicas. Tampoco se documenta si hubo etapas de RLHF o DPO, algo poco habitual en modelos ASR. La innovación principal es la conversión a CTranslate2, que habilita la inferencia con faster-whisper: pesos en precisión reducida, mayor throughput en CPU y GPU, y menor huella de memoria frente a la implementación estándar de Transformers.

## Capacidades

- Reconocimiento automático de voz en hebreo, orientado a grabaciones de estudio del Talmud y del Daf Yomi.
- Transcripción de audio con vocabulario especializado: términos arameos, nombres de tratados, fórmulas jurídicas y referencias rabínicas.
- Manejo de audio de larga duración mediante segmentación en ventanas de 30 segundos, propia de Whisper.
- Inferencia eficiente con faster-whisper gracias al formato CTranslate2.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al hebreo según la metadata del modelo.

## Casos de uso

- Transcripción de clases y shiurim de Talmud: el ajuste fino sobre el dataset talmúdico permite reconocer terminología que los modelos Whisper generales suelen transcribir mal, lo que facilita generar actas o resúmenes de las sesiones.
- Archivado y búsqueda de bibliotecas de audio del Daf Yomi: transcribir grandes volúmenes de grabaciones para indexarlas y permitir búsqueda por texto en la plataforma del proyecto.
- Subtitulado automático de vídeos de estudio: generar subtítulos en hebreo para contenido educativo religioso, reduciendo el trabajo manual de corrección.
- Accesibilidad para personas con discapacidad auditiva: producir transcripciones de contenido talmúdico en hebreo, un dominio donde los ASR comerciales rinden peor.
- Investigación académica en lingüística del hebreo rabínico: disponer de transcripciones normalizadas para análisis de corpus orales.
- Integración en pipelines de procesamiento por lotes: al estar en CTranslate2, se puede desplegar con faster-whisper en servidores CPU o GPU para procesar colas de audio con bajo coste por hora.
- Prototipado de asistentes de estudio: combinar la transcripción con un LLM para responder preguntas sobre el texto transcrito, usando este modelo como primera etapa del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo CTranslate2 ocupa 1,6 GB, lo que sugiere que la inferencia en GPU puede caber en tarjetas con 4-8 GB según la precisión de los pesos.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del formato CTranslate2, es plausible su uso en RTX 3060, RTX 4090, A100 o H100, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo, aunque no está confirmado por el autor.
- Opciones de despliegue: faster-whisper sobre CTranslate2 es la vía natural; también se puede usar la librería ctranslate2 directamente. No se documenta compatibilidad con vLLM, TGI o llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| portal-daf-yomi/whisper-large-v3-turbo-ct2 | no disponible | ventana de 30 s | he | CC BY 4.0 | CTranslate2 |
| openai/whisper-large-v3-turbo | no disponible | ventana de 30 s | multilingüe | MIT (según modelo original) | safetensors / PyTorch |
| openai/whisper-large-v3 | no disponible | ventana de 30 s | multilingüe | MIT (según modelo original) | safetensors / PyTorch |
| Systran/faster-whisper-large-v3 | no disponible | ventana de 30 s | multilingüe | MIT (según modelo original) | CTranslate2 |

La comparativa se limita a la familia Whisper porque no se dispone de información sobre modelos ASR especializados en hebreo rabínico con los que contrastar. El modelo de portal-daf-yomi se diferencia por el ajuste fino de dominio y por la conversión a CTranslate2, pero no hay datos públicos de precisión (WER) que permitan cuantificar la mejora frente a Whisper large-v3-turbo original.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Dominio muy específico: el ajuste fino sobre Talmud y Daf Yomi puede degradar el rendimiento en hebreo moderno general o en otros registros del idioma.
- Sesgos de dominio: el vocabulario y las expresiones del corpus de entrenamiento pueden introducir sesgos hacia terminología talmúdica en transcripciones de audio ajeno al dominio.
- Riesgo de alucinación en ASR: como todos los modelos Whisper, puede generar texto plausible en segmentos con ruido, silencios o audio ininteligible.
- Limitación de contexto: la ventana de 30 segundos por segmento es inherente a Whisper; audios más largos requieren segmentación externa.
- Cobertura lingüística: la metadata declara únicamente hebreo; no se garantiza soporte de otros idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del acceso gated y la licencia del modelo base.
- Falta de benchmarks: no hay métricas públicas de WER que permitan validar la calidad antes de desplegar en producción.
- Fecha de creación futura en la metadata (2026-12-03): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/portal-daf-yomi/whisper-large-v3-turbo-ct2
- Modelo base: https://huggingface.co/portal-daf-yomi/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/portal-daf-yomi/portal-daf-yomi-whisper-talmud-dataset
- Whisper large-v3-turbo original (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- faster-whisper (implementación CTranslate2): https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
