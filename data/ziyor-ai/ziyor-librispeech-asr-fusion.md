# ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion

## Resumen

ZiYor-LibriSpeech-ASR-Fusion es un sistema de reconocimiento automático del habla (ASR) en inglés especializado en audiolibros, publicado por el usuario ziyor-ai en Hugging Face. No se trata de un modelo único con pesos cargables, sino de un ensemble multi-etapa que combina varios sistemas ASR preexistentes (Cohere Transcribe, ARK, Parakeet, Qwen3-ASR, Granite y Zipformer) mediante rescoring acústico, modelos de lenguaje y evidencia a nivel de palabra para seleccionar la transcripción final entre múltiples hipótesis candidatas.

El sistema reporta tasas de error de palabra (WER) muy bajas sobre el benchmark LibriSpeech: 0,83774 % en test-clean y 1,77135 % en test-other, sobre 2.620 y 2.939 enunciados respectivamente. Estas cifras sitúan al sistema en la parte alta de la tabla del Open ASR Leaderboard para inglés, aunque el propio autor advierte que las particiones de test públicas se evaluaron al menos 15 veces a lo largo del proyecto, por lo que las métricas reflejan un benchmark sometido a evaluación repetida.

La relevancia actual del artefacto es doble: por un lado, documenta una estrategia de fusión de hipótesis (ensemble) reproducible mediante un script de scoring incluido en el repositorio; por otro, sirve como caso de estudio sobre buenas prácticas de evaluación, ya que publica predicciones por enunciado, hashes, revisión de datos y versión exacta del scorer para permitir la verificación independiente. El repositorio no contiene pesos de modelo y su licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble multi-etapa de sistemas ASR (Cohere Transcribe, ARK, Parakeet, Qwen3-ASR, Granite, Zipformer) con rescoring acústico y de lenguaje |
| Parametros totales | No disponible (no hay checkpoint único cargable) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio solo contiene predictions.jsonl y results.json) |

## Arquitectura y entrenamiento

El sistema es un pipeline de fusión, no un modelo entrenado de extremo a extremo. Cohere Transcribe genera ocho transcripciones candidatas por enunciado; ARK, Parakeet y Qwen3-ASR aportan una hipótesis adicional cada uno. Sobre ese conjunto de candidatas se aplica rescoring acústico, modelos de lenguaje y evidencia a nivel de palabra, con comprobaciones condicionales de Granite y Zipformer. La selección final entre hipótesis se realiza con estos criterios combinados, y los autores describen el sistema como "congelado" (frozen) en el momento de la evaluación.

No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que los componentes individuales son modelos preexistentes y el ensemble no se entrena como tal. La innovación técnica destacable es la verificación de reproducibilidad: dos ejecuciones de inferencia independientes sobre el audio original produjeron transcripciones idénticas para los 5.559 enunciados evaluados, y el scorer de Open ASR (con su alineamiento de palabras compuestas) dio los mismos recuentos de errores usando las referencias de Hugging Face y las del release original de OpenSLR.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de audiolibros (dominio LibriSpeech).
- Generación de múltiples hipótesis por enunciado y selección de la mejor mediante rescoring.
- Fusión de evidencia acústica, de modelo de lenguaje y a nivel de palabra.
- Comprobaciones condicionales con modelos auxiliares (Granite, Zipformer).
- Evaluación reproducible con scorer versionado y predicciones por enunciado publicadas.
- No soporta tool calling, agentes, visión, audio multimodal ni otras capacidades generativas: es un sistema ASR de dominio específico.

## Casos de uso

- Transcripción de audiolibros y corpus de lectura: el sistema está ajustado al dominio de LibriSpeech (lectura de libros en inglés), por lo que es adecuado para digitalizar audiolibros y material de lectura narrada con alta fidelidad.
- Evaluación comparativa de ASR: sirve como referencia de ensemble para medir la ganancia de fusionar varios sistemas frente a un único modelo en benchmarks públicos.
- Investigación en ensembles ASR: el repositorio documenta la estrategia de fusión y permite reproducir el scoring, útil para estudiar técnicas de rescoring y selección de hipótesis.
- Verificación de pipelines de evaluación: el script `score_predictions.py` y los ficheros `predictions.jsonl`/`results.json` permiten auditar el cálculo de WER con el scorer oficial de Open ASR Leaderboard.
- Generación de datos de referencia para inglés: las transcripciones de alta precisión sobre test-clean pueden emplearse como pseudo-etiquetas en experimentos controlados.
- Docencia sobre buenas prácticas de benchmark: el aviso explícito sobre evaluación repetida del test set lo convierte en un ejemplo útil para discutir contaminación de benchmarks y transparencia en la publicación de resultados.

## Benchmarks y rendimiento

| Test split | Enunciados | Palabras de referencia | Sustituciones | Deleciones | Inserciones | Errores | WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| test-clean | 2.620 | 53.000 | 376 | 30 | 38 | 444 | 0,83774 % |
| test-other | 2.939 | 52.841 | 784 | 61 | 91 | 936 | 1,77135 % |

El Hub muestra los valores con dos decimales del scorer: 0,84 y 1,77. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir un checkpoint único cargable; el coste depende de los sistemas componentes (Cohere Transcribe, ARK, Parakeet, Qwen3-ASR, Granite, Zipformer).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para el ensemble como tal; los componentes individuales podrían desplegarse con sus propios runners, pero no se documenta en esta ficha.
- Latencia y throughput: no disponibles; el sistema ejecuta ocho candidatas de Cohere Transcribe más hipótesis adicionales por enunciado, lo que implica un coste computacional elevado por utterance.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | WER test-clean | WER test-other | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZiYor-LibriSpeech-ASR-Fusion | Ensemble ASR (inglés) | No disponible | 0,84 % | 1,77 % | No disponible | Solo predicciones y scripts |
| Whisper large-v3 | Modelo único ASR multilingüe | 30 s de audio | No disponible en esta ficha | No disponible en esta ficha | MIT (según su model card) | Pesos abiertos |
| Parakeet (NVIDIA) | Modelo único ASR inglés | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Pesos abiertos |
| Qwen3-ASR | Modelo único ASR | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Pesos abiertos |

No se han publicado en la información disponible resultados comparativos directos entre este ensemble y los modelos citados; la tabla anterior solo recoge la existencia de alternativas, no cifras verificadas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de funcionamiento en otros idiomas.
- Dominio restringido a audio de lectura de libros (LibriSpeech); el rendimiento en habla espontánea, ruido ambiental o acentos no está documentado.
- Las particiones de test públicas se evaluaron al menos 15 veces durante el proyecto, por lo que las cifras pueden estar optimizadas respecto al benchmark y no reflejan necesariamente generalización a datos no vistos.
- No existe un checkpoint único cargable: el repositorio contiene únicamente predicciones, resultados y scripts de scoring, lo que limita su reutilización directa en producción.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- Las dos ejecuciones de inferencia y la verificación del scoring fueron realizadas por los propios autores; no se documenta una replicación independiente.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un ensemble de ASR, los errores se manifiestan como sustituciones, deleciones e inserciones, no como texto generado libremente.
- El corpus LibriSpeech original se distribuye bajo CC BY 4.0, pero esa licencia aplica al corpus, no al sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion
- Predicciones: https://huggingface.co/ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion/blob/main/predictions.jsonl
- Resultados agregados: https://huggingface.co/ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion/blob/main/results.json
- Script de scoring: https://huggingface.co/ziyor-ai/ZiYor-LibriSpeech-ASR-Fusion/blob/main/score_predictions.py
- Open ASR Leaderboard (repositorio): https://github.com/huggingface/open_asr_leaderboard
- Open ASR Leaderboard (dataset): https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Corpus LibriSpeech original: https://www.openslr.org/12/
