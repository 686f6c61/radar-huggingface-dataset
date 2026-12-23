# Phillo26/ocr-checkpoints-xlmr-large

## Resumen

El repositorio `Phillo26/ocr-checkpoints-xlmr-large` es una colección de 20 checkpoints finales de ajuste fino (fine-tuning) del modelo base `facebook/xlm-roberta-large` (560 millones de parámetros), entrenados como clasificadores para tareas de clasificación persona-lugar en documentos históricos. Los checkpoints se citan en el artículo académico *"When Stable Predictions Mask Constant Answers in Historical Person–Place Classification"*, actualmente en revisión, y forman parte del estudio de escalado intra-familia (tabla 17 / apéndice S) y de tres ejecuciones retenidas de gran tamaño (apéndice C).

El paquete ocupa 44,80 GB y contiene únicamente el archivo `best.pt` de cada ejecución (sin checkpoints intermedios de época), junto con un `train_log.json` que documenta la receta de entrenamiento, semilla y curva de pérdida. No es un modelo de propósito general sino un conjunto de artefactos de investigación: la carga requiere los scripts de inferencia del proyecto incluidos en el dataset complementario `Phillo26/ocr`, que instancian el modelo base y cargan el `state_dict` de PyTorch.

Su relevancia radica en la reproducibilidad: cada checkpoint va acompañado de manifiesto con sumas de verificación SHA-256 y de la receta exacta de entrenamiento, lo que permite auditar los resultados del artículo. No obstante, el repositorio carece de model card funcional, licencia declarada, idiomas especificados y pipeline definido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación |
| Parametros totales | 560 millones (modelo base `facebook/xlm-roberta-large`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (XLM-R-large base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch `best.pt` (`torch.save` del `state_dict` más metadatos del entrenador) |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste fino de `facebook/xlm-roberta-large`, un transformer encoder de 560 millones de parámetros. La cabeza de clasificación se ha entrenado para la tarea de clasificación persona-lugar en documentos históricos, según se describe en el artículo asociado. El repositorio incluye 20 ejecuciones finales correspondientes a las pruebas de escalado intra-familia (RETRAIN_V1/V4 large, FULLspanfix_V2/V3 large con la repetición s1337 r2, y HOLDfix_V3 large con la receta base).

Los archivos `train_log.json` adjuntos registran la receta exacta: épocas, tasa de aprendizaje, tamaño de lote, warmup, weight decay, longitud máxima y la curva de pérdida. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si se emplearon técnicas de RLHF o DPO; al tratarse de un encoder de clasificación, estas técnicas no son de aplicación habitual. Los checkpoints de optimizador, las ejecuciones en cuarentena y las ejecuciones sustituidas de la implementación original se excluyeron deliberadamente, y sus predicciones sin procesar se archivan en el dataset complementario.

## Capacidades

- Clasificación de entidades de tipo persona y lugar en documentos históricos (tarea principal del ajuste fino).
- Extracción de predicciones sobre la rejilla B2 o sobre dominios externos mediante los scripts de inferencia del proyecto.
- Reproducción de los resultados del artículo mediante los manifiestos SHA-256 y las recetas registradas.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio ni tool calling, al ser un encoder de clasificación.
- No se documentan capacidades multilingües específicas más allá de las del modelo base XLM-R, no disponibles en la información proporcionada.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción académica de los experimentos del artículo: cargar cada `best.pt` con los scripts de `code/infer/` del dataset complementario para regenerar las predicciones de la tabla 17 y del apéndice S.
- Auditoría de resultados de investigación: verificar la integridad de los checkpoints mediante las sumas SHA-256 de `CHECKPOINTS.md` antes de evaluar.
- Estudio de escalado intra-familia: comparar el comportamiento de RETRAIN, FULLspanfix y HOLDfix sobre la misma tarea de clasificación persona-lugar.
- Análisis de estabilidad predictiva: examinar con `train_log.json` cómo la curva de pérdida se relaciona con respuestas constantes en la clasificación, objeto central del artículo.
- Evaluación en dominio externo: ejecutar la inferencia sobre dominios no vistos con los scripts del proyecto para medir generalización.
- Integración en pipelines de procesamiento de archivo histórico: usar los clasificadores como componente de extracción de personas y lugares en corpus digitalizados, siempre que se disponga de la infraestructura de inferencia del proyecto.
- Docencia y formación en NLP histórico: emplear los checkpoints como material didáctico reproducible para experimentos de ajuste fino de encoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite al artículo en revisión y a la tabla 17 y apéndices S y C para los resultados, pero no se incluyen métricas en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un encoder de 560 millones de parámetros en precisión FP32 requiere aproximadamente 2,2 GB solo para pesos, más memoria para activaciones y lotes.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPU de consumo como RTX 3090 o RTX 4090 en FP32 o FP16.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del modelo base, aunque no se documenta en el repositorio.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga se realiza mediante los scripts de inferencia del proyecto (`code/infer/` del dataset complementario) que instancian el modelo base y cargan el `state_dict`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phillo26/ocr-checkpoints-xlmr-large | 560 M | no disponible (base: 512) | Clasificación persona-lugar histórica | no disponible | Hugging Face (repo de 44,8 GB) |
| facebook/xlm-roberta-large | 560 M | 512 tokens | Encoder multilingüe general | MIT (según el modelo base) | Hugging Face |
| Modelos NER históricos tipo MacBERTh o hmBERT | ~110-125 M | 512 tokens | NER en texto histórico | variables según modelo | Hugging Face |

La comparativa se limita a señalar el modelo base y alternativas de encoder histórico; no se dispone de métricas comparativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia en el repositorio, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se especifican idiomas soportados ni pipeline en Hugging Face.
- El repositorio contiene únicamente artefactos de investigación; no es un modelo listo para producción ni incluye scripts de carga autónomos.
- Los checkpoints son específicos de la tarea de clasificación persona-lugar y no deben emplearse para generación de texto u otras tareas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones constantes o sesgadas, precisamente el fenómeno estudiado en el artículo.
- El tamaño de 44,8 GB y la ausencia de checkpoints intermedios limitan la inspección del proceso de entrenamiento.
- Las ejecuciones en cuarentena y las sustituidas se excluyeron; sus predicciones solo están en el dataset complementario.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de las del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phillo26/ocr-checkpoints-xlmr-large
- Dataset complementario: https://huggingface.co/datasets/Phillo26/ocr
- Modelo base: https://huggingface.co/facebook/xlm-roberta-large
- Manifiesto de checkpoints: CHECKPOINTS.md (incluido en el repositorio)
