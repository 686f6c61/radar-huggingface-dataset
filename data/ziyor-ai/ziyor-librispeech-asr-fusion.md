# ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion

## Resumen

ZiYor-LibriSpeech-ASR-Fusion es un sistema de reconocimiento automático del habla (ASR) en inglés orientado a audiolibros, desarrollado por ziyor-ai. No es un modelo único, sino un ensamblado (ensemble) que combina múltiples sistemas de transcripción y mecanismos de decisión para producir una transcripción final. Según la model card, Cohere Transcribe genera ocho transcripciones candidatas por cada enunciado, mientras que ARK, Parakeet y Qwen3-ASR aportan una hipótesis adicional cada uno; el sistema emplea re-scoring acústico, modelos de lenguaje y evidencia a nivel de palabra para seleccionar entre candidatos, con comprobaciones condicionales de Granite y Zipformer.

El sistema reporta un WER del 0,83774 % en LibriSpeech test-clean (2.620 enunciados, 53.000 palabras de referencia) y del 1,77135 % en test-other (2.939 enunciados, 52.841 palabras), evaluado el 2 de diciembre de 2026. Es relevante como ejemplo de enfoque de fusión multi-modelo para ASR de alta precisión, aunque el propio autor advierte que los splits públicos se evaluaron al menos 15 veces a lo largo del proyecto, por lo que las cifras describen rendimiento sobre un benchmark repetidamente evaluado.

El repositorio no contiene un checkpoint único cargable: incluye código de decisión, una tabla de confusión de palabras ajustada, predicciones por enunciado y recetas de inferencia. Su tamaño de repositorio es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado multi-modelo (Cohere Transcribe, ARK, Parakeet, Qwen3-ASR, con comprobaciones condicionales de Granite y Zipformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene inference-recipe.json, fusion-inference.zip, predictions.jsonl y results.json; no hay checkpoint único cargable) |

## Arquitectura y entrenamiento

El sistema sigue un esquema de fusión por etapas. En la primera etapa, Cohere Transcribe produce ocho transcripciones candidatas por enunciado; ARK, Parakeet y Qwen3-ASR añaden una hipótesis cada uno. En la etapa de decisión se aplican re-scoring acústico, modelos de lenguaje y evidencia a nivel de palabra para elegir entre los candidatos, con comprobaciones condicionales adicionales de Granite y Zipformer. El código de decisión y la tabla de confusión de palabras ajustada se distribuyen en `fusion-inference.zip`, y `inference-recipe.json` identifica los ocho checkpoints componentes y las etapas de inferencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que, dados los outputs intermedios grabados de los modelos, el código liberado reprodujo los 5.559 transcripts finales en cada una de las dos ejecuciones; generar esos outputs intermedios desde audio crudo requiere además los decodificadores nativos y los pipelines de extracción de características descritos en la receta. Dos ejecuciones de inferencia independientes sobre el audio original produjeron transcripciones finales idénticas para los 5.559 enunciados.

## Capacidades

- Reconocimiento automático del habla en inglés, orientado a audiolibros (LibriSpeech).
- Fusión de múltiples hipótesis de ASR mediante re-scoring acústico y modelos de lenguaje.
- Selección de transcripciones con evidencia a nivel de palabra y tabla de confusión de palabras ajustada.
- Comprobaciones condicionales con Granite y Zipformer.
- Reproducibilidad verificable: incluye predicciones por enunciado, resultados agregados, hashes y versión exacta del scorer.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción de audiolibros: el sistema está diseñado específicamente para habla de audiolibros en inglés, un dominio con condiciones acústicas relativamente controladas donde el ensamblado de múltiples ASR reduce errores de sustitución, borrado e inserción.
- Evaluación comparativa de sistemas ASR: el repositorio incluye `predictions.jsonl`, `results.json` y un script de scoring reproducible, útil para verificar WER con el scorer de Open ASR Leaderboard.
- Investigación en fusión de modelos: la receta de inferencia y el código de decisión permiten estudiar cómo combinar hipótesis de Cohere Transcribe, ARK, Parakeet y Qwen3-ASR con re-scoring acústico y modelos de lenguaje.
- Benchmarking de ASR en inglés: las cifras de LibriSpeech test-clean y test-other sirven como referencia para comparar pipelines de ensamblado frente a modelos individuales.
- Auditoría de reproducibilidad: el flujo de dos ejecuciones independientes con transcripciones idénticas y verificación con el scorer oficial es un caso práctico de validación de pipelines de ASR en producción.
- Generación de transcripciones de referencia para datasets: las predicciones liberadas pueden usarse como material de análisis de errores (sustituciones, borrados, inserciones) en corpus de audiolibros.

## Benchmarks y rendimiento

| Split | Enunciados | Palabras de referencia | Sustituciones | Borrados | Inserciones | Errores | WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| test-clean | 2.620 | 53.000 | 376 | 30 | 38 | 444 | 0,83774 % |
| test-other | 2.939 | 52.841 | 784 | 61 | 91 | 936 | 1,77135 % |

El scorer Open ASR English, incluida su alineación de palabras compuestas, produjo los mismos recuentos de errores con referencias de la release de Hugging Face y de la release original de OpenSLR. Las entradas del Hub usan la visualización con dos decimales del scorer: 0,84 y 1,77.

Advertencia del autor: a lo largo del proyecto se puntuaron al menos 15 conjuntos completos distintos de predicciones sobre estos splits públicos de test, por lo que las cifras describen rendimiento sobre un benchmark evaluado repetidamente. Tanto las ejecuciones de inferencia como las comprobaciones de scoring fueron realizadas por los autores del sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el despliegue requiere los decodificadores nativos y pipelines de extracción de características de los componentes descritos en `inference-recipe.json`, además del código de decisión de `fusion-inference.zip`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con modelos alternativos. El sistema se posiciona frente a ASR individuales (Cohere Transcribe, ARK, Parakeet, Qwen3-ASR), pero no se ofrecen cifras de esos componentes por separado ni de otros sistemas de referencia.

## Limitaciones y advertencias

- El repositorio no incluye un checkpoint único cargable; es un sistema multi-etapa que depende de los checkpoints componentes y de sus decodificadores nativos.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Los splits públicos de LibriSpeech se evaluaron al menos 15 veces durante el proyecto, lo que puede inflar la percepción de rendimiento frente a una evaluación ciega.
- Las ejecuciones de inferencia y el scoring fueron realizados por los propios autores, sin verificación independiente documentada.
- La licencia del sistema no está disponible, lo que impide confirmar si se permite uso comercial.
- El dominio está restringido a habla de audiolibros (LibriSpeech); el rendimiento en otros dominios acústicos (conversación, ruido, acentos) no está documentado.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser ASR, el riesgo principal es de sustituciones, borrados e inserciones, cuantificados en la tabla de benchmarks.
- El tamaño del repositorio es de 0,0 GB, coherente con la ausencia de pesos; no se puede desplegar el sistema sin obtener los checkpoints componentes por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion
- Corpus original y licencia de LibriSpeech: https://www.openslr.org/12/
- Benchmark en Hugging Face: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Repositorio del scorer: https://github.com/huggingface/open_asr_leaderboard
