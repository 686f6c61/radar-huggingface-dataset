# nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B

## Resumen

NVIDIA Nemotron-3.5-Transcribe-30B-A4B es un modelo abierto de voz y audio desarrollado por NVIDIA para transcripción multilingüe, traducción de voz, diarización de hablantes y respuesta a preguntas sobre audio. Se trata de un Speech-Augmented Language Model (SALM) que procesa grabaciones junto con instrucciones de texto y contexto opcional, y devuelve respuestas de texto. Su relevancia actual radica en que unifica en un solo modelo tareas que tradicionalmente requerían pipelines separados (ASR, diarización, identificación de idioma, timestamps y traducción), con soporte para grabaciones de hasta una hora.

La arquitectura es un híbrido Mamba-2–Transformer con mezcla de expertos (MoE) y un codificador paralelo de expertos que combina un codificador ASR de tipo Transformer con un codificador de hablantes. El modelo totaliza 34B parámetros (33.697.781.029 según los pesos en safetensors), de los cuales aproximadamente 4,3B están activos en cada paso, incluido el codificador de audio. Dispone de una longitud de contexto de 65.536 tokens y se distribuye en precisión BF16, con variantes FP8 y NVFP4.

El modelo se publica bajo licencia OpenMDW-1.1, está listo para uso comercial y no comercial, y se apoya en el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. Cubre 40 idiomas y está pensado para despliegue offline, lo que lo hace adecuado para entornos con requisitos de privacidad o sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrido Mamba-2–Transformer con mezcla de expertos (MoE) y codificador paralelo de expertos (codificador ASR Transformer y codificador de hablantes) |
| Parametros totales | 34B (33.697.781.029 en safetensors), incluido el codificador de audio |
| Parametros activos | Aproximadamente 4,3B, incluido el codificador de audio |
| Longitud de contexto | 65.536 tokens; grabaciones de hasta 1 hora |
| Tipos de cuantizacion | BF16 (referencia), FP8 y NVFP4 |
| Idiomas soportados | 40 idiomas: cs, nl, en, fr, de, hi, it, ko, pl, pt, ru, sk, es, bg, hr, da, et, fi, hu, ja, lv, lt, ro, sl, sv, th, tr, uk, ar, bn, zh, el, he, id, mt, mr, tl, ta, te, vi |
| Licencia | OpenMDW-1.1 (uso comercial y no comercial) |
| Formato de pesos | safetensors (librería nemo); variantes BF16, FP8 y NVFP4 |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje híbrido Mamba-2–Transformer con mezcla de expertos, al que se acopla un codificador paralelo de expertos formado por un codificador ASR de tipo Transformer y un codificador de hablantes. Esta combinación permite procesar audio de forma nativa dentro de un modelo de lenguaje, manteniendo un coste de activación reducido (aproximadamente 4,3B parámetros activos sobre 34B totales) gracias al enrutamiento MoE. El contexto de 65.536 tokens posibilita la transcripción de grabaciones de hasta una hora en una sola pasada.

El entrenamiento se realizó sobre el dataset nvidia/Granary-v2 y la mezcla incluye tareas de transcripción multilingüe, traducción de voz, transcripción contextual, transcripción con atribución de hablante, transcripción enriquecida, predicción de timestamps, identificación de idioma y respuesta a preguntas sobre audio. Además, la mezcla incorpora una pequeña proporción de tareas de seguimiento de instrucciones de texto y de etiquetado y redacción de PII. La model card referencia el informe técnico de Nemotron 3.5 Transcribe, si bien no se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Transcripción multilingüe en 40 idiomas, con soporte de audio de formato largo (hasta una hora).
- Traducción de voz (speech translation) entre idiomas.
- Diarización y transcripción con atribución de hablante.
- Transcripción contextual: el modelo acepta contexto textual opcional para mejorar el reconocimiento.
- Transcripción enriquecida (rich transcription) con predicción de timestamps.
- Identificación de idioma (language identification) y manejo de code-switching.
- Respuesta a preguntas sobre audio (audio question answering).
- Seguimiento de instrucciones de texto, incluyendo tareas de etiquetado y redacción de PII.
- Procesamiento offline, adecuado para entornos sin conectividad o con requisitos de privacidad.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar grabaciones de hasta una hora con diarización y timestamps, generando actas con hablantes identificados y marcas temporales para su revisión posterior.
- Subtitulado y localización de vídeo: gracias a la traducción de voz y a la predicción de timestamps, permite generar subtítulos en distintos idiomas alineados temporalmente con el audio original.
- Atención al cliente y análisis de llamadas: la transcripción con atribución de hablante y el etiquetado de PII facilitan el análisis de conversaciones y la redacción automática de datos sensibles antes de almacenarlos.
- Investigación cualitativa y entrevistas: la transcripción multilingüe con contexto permite procesar entrevistas en 40 idiomas y obtener texto estructurado para análisis.
- Accesibilidad: generación de transcripciones y subtítulos para contenido audiovisual, con soporte de formatos largos y múltiples idiomas.
- Búsqueda y análisis de archivos de audio: la respuesta a preguntas sobre audio permite consultar grabaciones de forma directa sin transcripción manual previa.
- Cumplimiento y auditoría: el etiquetado y redacción de PII ayuda a preparar grabaciones para su almacenamiento conforme a normativas de protección de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de resultados y un informe técnico, pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 34B parámetros totales, la variante BF16 requiere del orden de 68 GB solo para pesos, la FP8 alrededor de 34 GB y la NVFP4 aproximadamente 17 GB, sin contar caché ni overhead.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las variantes FP8 y NVFP4 podrían ejecutarse en GPU de datacenter con suficiente memoria, mientras que la BF16 completa requiere memoria de gama alta.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; la variante NVFP4 podría ser la más viable en GPU de consumo con memoria suficiente, pero no se especifica.
- Opciones de despliegue: NeMo Speech (librería nemo), SGLang-Omni (receta de servicio publicada), transformers y despliegue en Azure según los tags del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- No se detallan en la información disponible sesgos conocidos del modelo; la model card incluye una sección de consideraciones éticas que conviene revisar.
- Riesgo de alucinación: como modelo de lenguaje, puede generar texto no presente en el audio, especialmente en condiciones de ruido o audio de baja calidad; se recomienda validación en producción.
- El rendimiento puede variar según el idioma; aunque se declaran 40 idiomas, no se especifica la cobertura ni la calidad por idioma.
- El modelo es offline y procesa grabaciones de hasta una hora; grabaciones más largas requerirían segmentación.
- Licencia OpenMDW-1.1: permite uso comercial y no comercial, pero conviene revisar los términos completos en el enlace de licencia para obligaciones adicionales.
- El etiquetado y redacción de PII no garantiza una detección perfecta; debe complementarse con controles adicionales en entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Variante FP8: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-FP8
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Página de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Repositorio NeMo Speech: https://github.com/NVIDIA-NeMo/Speech
- Informe técnico: https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nvidia/nemotron-transcribe
- Receta SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/nemotron_transcribe.html
- Dataset Granary-v2: https://huggingface.co/datasets/nvidia/Granary-v2
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Paper SALM: https://arxiv.org/abs/2310.09424
