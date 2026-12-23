# Phillo26/ocr-checkpoints-xlmr-base-legacy

## Resumen

`Phillo26/ocr-checkpoints-xlmr-base-legacy` es un repositorio de checkpoints de ajuste fino (fine-tuning) sobre el modelo base `facebook/xlm-roberta-base` (110M parámetros), publicado por el usuario Phillo26 como material suplementario de un artículo académico titulado *"When Stable Predictions Mask Constant Answers in Historical Person--Place Classification"*, actualmente en revisión. No es un modelo generativo ni un asistente conversacional: es un conjunto de pesos entrenados para una tarea concreta de clasificación de entidades persona-lugar en documentos históricos con ruido OCR.

El repositorio contiene 9 ejecuciones de ajuste fino correspondientes a las variantes V1, V2 y V3 (3 semillas cada una) sobre el split completo, en su implementación original previa a una corrección metodológica. Cada ejecución incluye un `best.pt` y un `train_log.json` con la receta, semilla y curva de pérdida. El peso total del repositorio es de 10,01 GB, lo que refleja el almacenamiento de múltiples checkpoints de un modelo de 110M parámetros.

Su relevancia es estrictamente de reproducibilidad científica: permite reproducir bit a bit los resultados originales del artículo (tablas 2 y 3, discusión y validación externa sobre los diarios de Paston, Evelyn y Pepys). Para desarrolladores que buscan un modelo utilizable en producción, este repositorio no es el artefacto adecuado; las variantes V2 y V3 están superadas por las ejecuciones corregidas en `Phillo26/ocr-checkpoints-xlmr-base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 110M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `best.pt`) |
| Idiomas soportados | no disponible (el modelo base XLM-R soporta multilingue, pero no se detalla en la ficha) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo base es `facebook/xlm-roberta-base`, un transformer encoder de 110M parámetros. Sobre él se realizaron ajustes finos supervisados para una tarea de clasificación de persona-lugar en textos históricos con ruido OCR. Se entrenaron tres variantes (V1, V2 y V3), cada una con 3 semillas, sumando 9 ejecuciones sobre el split completo. Cada ejecución guarda un `best.pt` y un `train_log.json` con receta, semilla y curva de pérdida.

No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO (poco habituales en un encoder de clasificación). La innovación metodológica del trabajo no reside en la arquitectura sino en el análisis: el artículo aborda cómo predicciones estables pueden enmascarar respuestas constantes, y las variantes V2/V3 dependen de spans (fragmentos) que fueron corregidos en ejecuciones posteriores (`FULLspanfix_V2/V3`). Las ejecuciones aquí incluidas son la implementación original previa a esa corrección.

## Capacidades

- Clasificación de entidades persona-lugar en documentos históricos con ruido OCR.
- Inferencia sobre dominios externos (diarios de Paston, Evelyn y Pepys) mediante scripts del proyecto.
- Reproducción bit a bit de resultados experimentales del artículo asociado.
- No es un modelo generativo: no produce texto libre, no hace razonamiento, no soporta tool calling ni agentes.
- No se documentan capacidades multilingües específicas más allá de las del modelo base XLM-R.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Reproducibilidad de resultados académicos: cargar los `best.pt` con los scripts de `code/infer/` del dataset compañero `Phillo26/ocr` para regenerar las predicciones de las tablas 2 y 3 del artículo.
- Auditoría metodológica: comparar las predicciones de la implementación original (V2/V3) con las corregidas (`FULLspanfix_V2/V3`) para evaluar el impacto de la corrección de spans en las métricas.
- Validación externa en corpus históricos: ejecutar `run_paston_inference.py`, `run_pepys_inference.py` o el script equivalente para Evelyn sobre los diarios citados en los apéndices E/F/G.
- Investigación en clasificación con ruido OCR: usar los checkpoints como línea base para estudiar cómo el ruido de OCR afecta a la clasificación de entidades en textos históricos.
- Docencia y formación: ilustrar en un curso de PLN histórico el problema de predicciones estables que enmascaran respuestas constantes, con artefactos reproducibles.
- Análisis de estabilidad entre semillas: los 3 seeds por variante permiten medir varianza de entrenamiento y sensibilidad a la inicialización en una tarea de clasificación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 2 y 3 del artículo en revisión, pero no incluye cifras concretas (F1, accuracy, etc.) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 110M parámetros, la inferencia en fp32 requiere aproximadamente 0,5 GB de pesos, más overhead de activaciones; en fp16 rondaría 0,25 GB. No se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: los checkpoints están en formato PyTorch (`best.pt`) y se cargan con los scripts del proyecto (`code/infer/`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phillo26/ocr-checkpoints-xlmr-base-legacy | 110M | no disponible | Clasificacion persona-lugar historica | no disponible | Hugging Face (repo publico, 0 descargas) |
| facebook/xlm-roberta-base | 110M | 512 tokens (estandar XLM-R base) | Modelo base multilingue | MIT (segun ficha oficial de Facebook) | Hugging Face |
| Phillo26/ocr-checkpoints-xlmr-base | 110M | no disponible | Clasificacion persona-lugar (variantes corregidas) | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la versión corregida del mismo autor, ya que no se dispone de información sobre alternativas específicas para clasificación de entidades en documentos históricos con ruido OCR en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints V2 y V3 están superados por las ejecuciones corregidas (`FULLspanfix_V2/V3`); su uso en producción no está recomendado.
- No es un modelo generativo: no puede usarse para chat, generación de texto, código ni razonamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- El repositorio pesa 10,01 GB por acumulación de 9 checkpoints; no es eficiente para despliegue.
- Depende de scripts específicos del proyecto (`code/infer/`); no hay integración estándar con frameworks de inferencia.
- Riesgo de sobreajuste a los dominios históricos concretos (diarios de Paston, Evelyn, Pepys) y al ruido OCR específico del corpus.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de predicciones erróneas en entidades ambiguas o mal transcritas por OCR.
- Sin datos de benchmarks públicos que permitan validar el rendimiento de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Phillo26/ocr-checkpoints-xlmr-base-legacy
- Dataset compañero: `Phillo26/ocr` (referenciado en la model card)
- Repositorio de checkpoints corregidos: `Phillo26/ocr-checkpoints-xlmr-base` (referenciado en la model card)
- Modelo base: https://huggingface.co/facebook/xlm-roberta-base
- Manifiesto de checksums: `CHECKPOINTS.md` dentro del repositorio
