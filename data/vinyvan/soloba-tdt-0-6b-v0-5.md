# VinyVan/soloba-tdt-0.6b-v0.5

## Resumen

Soloba-TDT-0.6b-v0.5 es un modelo de reconocimiento automático del habla (ASR) para bambara (bm), desarrollado por VinyVan como un ajuste fino de `nvidia/parakeet-tdt-0.6b-v2` sobre el conjunto de datos African Next Voices (ANV) de RobotsMali. El modelo resuelve la transcripción de voz en bambara, un idioma de bajos recursos con poca cobertura en sistemas ASR comerciales, y se distribuye bajo licencia CC-BY-4.0 con fines principalmente de investigación.

Arquitectura FastConformer con decodificador Token-and-Duration Transducer (TDT), una variante de RNN-T que predice conjuntamente el token y su duración. El modelo tiene aproximadamente 0,6 mil millones de parámetros y fue entrenado durante 82 628 pasos con NVIDIA NeMo. Es relevante porque amplía la disponibilidad de ASR para lenguas africanas poco representadas y porque la serie v0 incluye este modelo como el único no entrenado sobre `RobotsMali/bam-asr-early` ni derivados de Jeli-ASR.

El modelo acepta audio mono de 16 kHz y produce transcripciones sin capitalización ni puntuación consistente, y no genera etiquetas de eventos acústicos presentes en ANV. Se trata de un esfuerzo de investigación en curso, con mejoras esperadas en versiones futuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador Token-and-Duration Transducer (TDT) |
| Parametros totales | ~0,6 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (audio mono de entrada, remuestreado a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bambara (bm) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`), PyTorch |

## Arquitectura y entrenamiento

El modelo emplea un codificador FastConformer, una versión optimizada de Conformer con downsampling convolucional separable en profundidad de factor 8, seguido de un decodificador autorregresivo Token-and-Duration Transducer (TDT). TDT es una variante de RNN-T que aprende conjuntamente a predecir el token y su duración, lo que reduce la latencia de decodificación frente a RNN-T estándar.

Fue ajustado durante 82 628 pasos con NVIDIA NeMo sobre `nvidia/parakeet-tdt-0.6b-v2`, usando un subconjunto de 100 horas del dataset African Next Voices (pre-completion). El tokenizador se entrenó sobre las transcripciones de texto del conjunto de entrenamiento de `RobotsMali/afvoices` con el script oficial de NeMo. No se indica que el ajuste fino haya incluido RLHF o DPO. La model card advierte de que este modelo es el único de la serie v0 que no se entrenó sobre `RobotsMali/bam-asr-early` ni sobre derivados de Jeli-ASR, de ahí su nomenclatura v0.5.

## Capacidades

- Reconocimiento automático del habla en bambara (bm) a partir de audio mono en formato WAV remuestreado a 16 kHz.
- Transcripción de voz con decodificación TDT (token y duración) mediante NeMo.
- Compatible con `nemo.collections.asr.models.ASRModel.from_pretrained`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión ni audio más allá de la transcripción.
- Capacidades multilingües limitadas al bambara.
- No genera capitalización, puntuación ni etiquetas de eventos acústicos de forma consistente.

## Casos de uso

- Transcripción de grabaciones de campo en bambara: el modelo convierte audio mono de 16 kHz en texto para proyectos de documentación lingüística o investigación, dado que está ajustado específicamente sobre African Next Voices.
- Subtitulado y archivado de contenido oral: útil para generar transcripciones preliminares de entrevistas o programas en bambara que después se revisan manualmente.
- Evaluación de ASR de bajos recursos: sirve como referencia reproducible en benchmarks sobre `RobotsMali/afvoices` y `RobotsMali/nyana-eval` con métricas WER y CER.
- Integración en pipelines de investigación con NeMo: al cargarse con `ASRModel.from_pretrained`, puede insertarse en flujos existentes de NVIDIA NeMo para experimentación y ajuste adicional.
- Prototipos de asistentes de voz para comunidades bambaraparlantes: permite construir demos de dictado o búsqueda por voz en un idioma sin cobertura comercial amplia.
- Generación de datos etiquetados para entrenamiento posterior: las transcripciones pueden servir como pseudoetiquetas para destilar o ampliar corpus de bambara, con revisión humana por el WER reportado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index:

| Benchmark | Split | WER (%) | CER (%) |
|---|---|---|---|
| African Next Voices (`RobotsMali/afvoices`, bm) | test | 29,75 | 13,50 |
| Nyana Eval (`RobotsMali/nyana-eval`, bm) | test | 42,43 | 23,35 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 2,5 GB, lo que da una referencia del espacio en disco necesario para pesos en precisión completa.
- GPU recomendadas: no disponible. Al tratarse de un modelo de ~0,6 B de parámetros, es previsible que quepa en GPU de consumo, pero la información proporcionada no lo confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit['asr']`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota de compatibilidad: el checkpoint se creó con NeMo 2.5.0; con NeMo 2.7.x puede fallar por el esquema estricto de decodificación (`key_phrase_items_list`), con un workaround documentado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soloba-TDT-0.6b-v0.5 | ~0,6 B | no disponible | bm | CC-BY-4.0 | Hugging Face, NeMo |
| nvidia/parakeet-tdt-0.6b-v2 (base) | ~0,6 B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas ASR para bambara | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos más allá de la variabilidad entre condiciones de habla y dialectos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto o idioma: solo bambara; el modelo puede no generalizar bien entre todos los acentos, condiciones de grabación y dialectos.
- El modelo no produce capitalización ni puntuación de forma consistente.
- No genera etiquetas de eventos acústicos como las presentes en el dataset ANV.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero la model card indica que se publica principalmente con fines de investigación; conviene verificar los términos antes de un despliegue en producción.
- Es un esfuerzo de investigación en curso: los autores advierten de que se esperan mejoras y refinamientos en versiones futuras.
- El WER de 29,75 % en ANV y 42,43 % en Nyana Eval son valores no verificados declarados por el autor; en producción requieren revisión humana.
- Compatibilidad: puede fallar al cargarse con NeMo 2.7.x sin el workaround documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/soloba-tdt-0.6b-v0.5
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset African Next Voices: https://huggingface.co/datasets/RobotsMali/afvoices
- Repositorio de código de ajuste fino: https://github.com/RobotsMali-AI/bambara-asr/
- Manifiestos del subconjunto de entrenamiento: https://github.com/RobotsMali-AI/bambara-asr/afvoices/pre-manifests
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Script de tokenizador: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
- Documentación de FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Issue de compatibilidad NeMo: https://github.com/NVIDIA-NeMo/Speech/issues/15658
