# Phillo26/ocr-checkpoints-deberta

## Resumen

`Phillo26/ocr-checkpoints-deberta` es un repositorio de checkpoints de ajuste fino (fine-tuning) de DeBERTa-v3-base (86M parámetros) publicados como material suplementario de un artículo académico en revisión titulado *"When Stable Predictions Mask Constant Answers in Historical Person–Place Classification"*. No es un modelo único, sino un paquete de 11 checkpoints finales (`best.pt` + `train_log.json` por ejecución) organizados en tres variantes: S (estándar, 4 semillas), V (con vinculación temporal, 4 semillas) y DEB_Scw24 (brazo estándar con ponderación de clases, 3 semillas).

El problema que aborda es la clasificación de entidades persona–lugar en documentos históricos, un dominio con clases desequilibradas y sesgos de anotación, donde predicciones aparentemente estables pueden enmascarar respuestas constantes. La relevancia actual es metodológica: el repositorio documenta exhaustivamente semillas, recetas de entrenamiento, curvas de pérdida y sumas de verificación sha256, lo que facilita la reproducibilidad y la auditoría de resultados.

El repositorio ocupa 8,1 GB (solo `best.pt` por ejecución), lo que implica checkpoints con estado del optimizador u otros artefactos del entrenador, muy por encima de los ~350 MB esperables para los pesos de un DeBERTa-v3-base en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención desacoplada con enmascaramiento mejorado) |
| Parametros totales | 86M (modelo base `microsoft/deberta-v3-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el `train_log.json` registra `max length`, pero no se indica el valor) |
| Tipos de cuantizacion | No disponible (solo checkpoints PyTorch `best.pt`) |
| Idiomas soportados | No disponibles (el modelo base DeBERTa-v3 está entrenado principalmente en inglés) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`torch.save` del state dict + bookkeeping del entrenador); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3-base, un encoder transformer de 86M parámetros con atención desacoplada (disentangled attention) y enmascaramiento mejorado, preentrenado con Replaced Token Detection (RTD). Sobre ese modelo base se han realizado 11 ajustes finos independientes para una tarea de clasificación de entidades persona–lugar en documentos históricos.

Las tres variantes son: S (receta estándar, 4 semillas), V (vinculación temporal, 4 semillas) y DEB_Scw24 (receta estándar con ponderación de clases, 3 semillas). Cada ejecución guarda `best.pt` y `train_log.json`, que documenta receta (épocas, learning rate, batch, warmup, weight decay, longitud máxima) y curva de pérdida. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (poco habitual en tareas de clasificación encoder). Los checkpoints de época (`ep0..epN.pt`), las ejecuciones en cuarentena y las ejecuciones sustituidas de la implementación original se excluyen deliberadamente; sus predicciones crudas se archivan en el dataset complementario `Phillo26/ocr`.

## Capacidades

- Clasificación de entidades persona–lugar en documentos históricos (tarea principal).
- Clasificación con ponderación de clases para mitigar desequilibrios (variante DEB_Scw24).
- Vinculación temporal de menciones (variante V).
- Inferencia sobre rejilla B2 o dominio externo mediante los scripts del proyecto (`code/infer/` del dataset complementario).
- Reproducibilidad multi-semilla: 11 ejecuciones con curvas de pérdida y sumas sha256 documentadas.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un encoder de clasificación.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Clasificación de menciones en corpus históricos: usar `best.pt` de la variante S como línea base para etiquetar menciones de personas y lugares en transcripciones OCR, cargando el state dict sobre `microsoft/deberta-v3-base` con los scripts de `code/infer/`.
- Auditoría de estabilidad de predicciones: comparar las 4 semillas de la variante S para detectar clases donde el modelo colapsa a una respuesta constante, el fenómeno central del artículo.
- Control de desequilibrio de clases: emplear los 3 checkpoints DEB_Scw24 cuando las clases minoritarias (p. ej., lugares poco frecuentes) tengan pocos ejemplos etiquetados.
- Resolución de ambigüedad temporal: usar la variante V cuando la misma mención deba resolverse contra entidades distintas según el período histórico del documento.
- Validación de pipelines OCR: integrar la inferencia B2-grid en un pipeline de digitalización para medir la calidad de las transcripciones a partir de la confianza de clasificación.
- Reproducción de resultados de investigación: reentrenar o verificar el artículo comparando los `train_log.json` y las sumas sha256 de `CHECKPOINTS.md` con las predicciones archivadas en `Phillo26/ocr`.
- Evaluación de transferencia a dominio externo: aplicar los checkpoints a un corpus histórico distinto del de entrenamiento para medir degradación fuera de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los checkpoints están citados en el Apéndice J (Tabla 6) del artículo, pero no se incluyen métricas (F1, precisión, recall) en el repositorio ni en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: un DeBERTa-v3-base en fp32 ocupa aproximadamente 350 MB de pesos; con overhead de activaciones y batch pequeño, cabe holgadamente en 2–4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para procesar corpus grandes en paralelo, A100 o H100 aportan mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: los checkpoints son `best.pt` de PyTorch con bookkeeping del entrenador, por lo que no se cargan directamente con `from_pretrained` de Transformers; es necesario instanciar el modelo base y aplicar `load_state_dict` con los scripts del proyecto. No se publican versiones ONNX, GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no son aplicables sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phillo26/ocr-checkpoints-deberta | 86M | No disponible | Clasificación persona–lugar histórica | No disponible | Repo HF (0 descargas, 0 likes) |
| microsoft/deberta-v3-base | 86M | 512 tokens (estándar del modelo base) | Encoder general (NLU) | MIT | Repo HF oficial |
| microsoft/deberta-v3-small | 44M | 512 tokens | Encoder general (NLU) | MIT | Repo HF oficial |
| bert-base-uncased | 110M | 512 tokens | Encoder general (NLU) | Apache 2.0 | Repo HF oficial |

La comparativa relevante es con el propio modelo base `microsoft/deberta-v3-base`: los checkpoints aquí publicados son ajustes finos de ese modelo para una tarea concreta, con licencia no especificada (el modelo base es MIT, pero la licencia del ajuste no se declara). Frente a `bert-base-uncased` o `deberta-v3-small`, la diferencia principal es el ajuste específico al dominio histórico, no una ventaja arquitectónica.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial está permitido; el modelo base es MIT, pero el ajuste no hereda automáticamente esa licencia.
- Formato no estándar: `best.pt` contiene el state dict más bookkeeping del entrenador y requiere los scripts del proyecto para cargarse; no es compatible con `AutoModel.from_pretrained` sin conversión.
- Tamaño del repo (8,1 GB) desproporcionado para 86M parámetros, probablemente por incluir estado del optimizador; conviene verificar antes de descargar.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones constantes o sesgadas hacia clases mayoritarias, precisamente el fenómeno que motiva el artículo.
- Dominio muy restringido: clasificación de entidades persona–lugar en documentos históricos; no debe esperarse buen rendimiento en otras tareas de NLU sin reentrenamiento.
- Idioma: el modelo base está orientado al inglés; el rendimiento en documentos históricos en castellano u otros idiomas no está documentado.
- Cero tracción en el repositorio (0 descargas, 0 likes) y artículo aún en revisión: los resultados no han sido validados por pares de forma pública.
- No se publican métricas de evaluación en el repositorio; la evaluación debe consultarse en el artículo o reproducirse con el dataset complementario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phillo26/ocr-checkpoints-deberta
- Dataset complementario: https://huggingface.co/datasets/Phillo26/ocr
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Manifiesto de checkpoints: `CHECKPOINTS.md` dentro del repositorio (sumas sha256 por archivo)
