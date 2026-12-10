# sil-ai/wav2vec2-bloom-speech-kek

## Resumen

wav2vec2-bloom-speech-kek es un modelo de reconocimiento automático del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) como parte del proyecto Bloom Speech. Se trata de un ajuste fino de la arquitectura wav2vec2 sobre el corpus Bloom Speech para el idioma identificado con el código ISO `kek`, que corresponde al q'eqchi', una lengua maya hablada principalmente en Guatemala y Belice. El modelo convierte audio en texto para una lengua de bajos recursos, un caso de uso donde los sistemas ASR comerciales suelen fallar por falta de datos de entrenamiento.

El modelo se distribuye a través de Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones de uso antes de la descarga. Su relevancia actual reside en el esfuerzo por documentar y preservar lenguas minorizadas mediante tecnología de voz, aunque sus métricas de error (WER del 53,21 % y CER del 14,52 %) indican que se trata de un modelo experimental más que de un sistema listo para producción.

La ficha se basa exclusivamente en la información disponible en la model card y en el model-index publicado por el autor; los datos no verificados se señalan como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la tasa de muestreo y la configuración de wav2vec2) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | kek (q'eqchi') |
| Licencia | other (acceso restringido, requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | PyTorch (transformers); tamaño del repo 2,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un encoder transformer que opera sobre representaciones latentes extraídas de la forma de onda mediante capas convolucionales. Se ha generado con la librería `transformers` y la utilidad `Trainer` (tag `generated_from_trainer`), partiendo presumiblemente de un checkpoint wav2vec2 preentrenado y ajustado sobre el subconjunto `kek` del dataset Bloom Speech. No se dispone de información sobre el número de horas de audio, la composición del corpus, el uso de aumentación de datos ni de técnicas de regularización o decodificación con modelo de lenguaje.

Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El entrenamiento se registró con TensorBoard (tag `tensorboard`), pero los detalles de hiperparámetros no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) para audio en q'eqchi' (`kek`).
- Transcripción de audio a texto en una única lengua de bajos recursos.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints (`endpoints_compatible`), lo que facilita su despliegue como servicio de inferencia.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documentan capacidades multilingües: el modelo está entrenado únicamente para `kek`.

## Casos de uso

- Transcripción de entrevistas y testimonios en q'eqchi': el modelo permite digitalizar grabaciones de campo para proyectos lingüísticos y antropológicos, aunque la tasa de error exige revisión humana posterior.
- Documentación y preservación lingüística: útil para generar corpus escritos a partir de audio en una lengua con escasa representación digital, alimentando diccionarios y materiales educativos.
- Subtitulado asistido de vídeos comunitarios: como primera pasada automática que un hablante nativo corrige, reduciendo el coste frente a la transcripción manual completa.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible para comparar técnicas de adaptación (fine-tuning, aumentación, modelos multilingües) en q'eqchi'.
- Prototipos de accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en contextos donde no existen soluciones comerciales para esta lengua.
- Evaluación comparativa de modelos: al estar integrado en el ecosistema `transformers` y con métricas declaradas, permite medir mejoras frente a otros checkpoints del proyecto Bloom Speech.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Speech Recognition | Bloom Speech kek | Test WER | 53,21 |
| Speech Recognition | Bloom Speech kek | Test CER | 14,52 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo (2,5 GB) sugiere pesos en fp32 de un wav2vec2 de tamaño base o similar, que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles de forma oficial; por la familia wav2vec2, una GPU consumer (RTX 3060 o superior) es suficiente para inferencia en tiempo real o por lotes.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del checkpoint.
- Opciones de despliegue: pipeline de `transformers`, endpoints compatibles, exportación a ONNX o TorchScript no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Contexto | WER (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wav2vec2-bloom-speech-kek | kek | wav2vec2 | no disponible | 53,21 | other (gated) | Hugging Face, acceso restringido |
| Otros checkpoints Bloom Speech (por idioma) | varios | wav2vec2 | no disponible | no disponible | other | Hugging Face |
| wav2vec2-base-960h | en | wav2vec2 | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, abierto |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- WER del 53,21 % y CER del 14,52 % (no verificados): el rendimiento es bajo para uso en producción sin revisión humana.
- Entrenado exclusivamente para `kek`; no debe esperarse calidad en otras lenguas ni en code-switching.
- No hay información sobre sesgos, composición del dataset ni representatividad de acentos o variantes dialectales del q'eqchi'.
- Riesgo de alucinación y de transcripciones incorrectas en audio con ruido, solapamiento de hablantes o vocabulario fuera de dominio.
- Licencia "other" con acceso restringido: es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso comercial o redistribución.
- No se documentan requisitos de atribución ni restricciones específicas más allá del gating.
- Modelo de 2022 con actualización posterior del repo; no hay garantía de mantenimiento ni de soporte.
- Adecuado como herramienta de investigación y documentación, no como sistema ASR de producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-kek
- Organización SIL AI: https://huggingface.co/sil-ai
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Documentación de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
