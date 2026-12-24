# Nhatcam/xlm-roberta-large-nli-vietnamese

## Resumen

`Nhatcam/xlm-roberta-large-nli-vietnamese` es un modelo de clasificación de pares de secuencias especializado en inferencia de lenguaje natural (NLI) y verificación de hechos (fact-checking) en vietnamita. Lo publica el usuario Nhatcam en Hugging Face y se obtiene mediante ajuste fino (fine-tuning) del checkpoint `joeddav/xlm-roberta-large-xnli`, una variante multilingüe de XLM-RoBERTa Large ya adaptada a NLI. El modelo clasifica la relación entre una afirmación (claim) y un fragmento de evidencia en tres etiquetas: `SUPPORTS`, `NOT_ENOUGH_INFO` y `REFUTES`.

La arquitectura es un transformer encoder de 24 capas, dimensión oculta 1024 y 16 cabezas de atención, con aproximadamente 559,9 millones de parámetros. La ventana de contexto efectiva en inferencia se limita a 512 tokens y el truncado debe aplicarse solo al primer segmento (el contexto o evidencia), por lo que el diseño está pensado para pares evidencia-afirmación relativamente cortos más que para documentos largos.

Su relevancia práctica está en que cubre una tarea poco servida en vietnamita: la verificación automatizada de afirmaciones con evidencia textual. El autor reporta un Macro F1 de desarrollo de aproximadamente 87,94 % y de test de aproximadamente 86,49 % aplicando un vector de desplazamiento de logits (`best_offsets.npy`) que forma parte del repositorio. La licencia MIT facilita su integración en productos, aunque el autor advierte de que las métricas de test no están cerradas en una única cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Large (transformer encoder), 24 capas, hidden size 1024, 16 cabezas de atencion |
| Parametros totales | 559.893.507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncation="only_first" sobre el primer segmento) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa en su variante Large: 24 capas de atención, dimensión de representación de 1024 y 16 cabezas de atención por capa, con una cabeza de clasificación de tres clases. Se parte de `joeddav/xlm-roberta-large-xnli`, un checkpoint ya entrenado para NLI multilingüe, y se realiza un ajuste fino específico sobre datos de NLI y verificación de hechos en vietnamita cuyo volumen, composición y procedimiento exacto no están documentados en la información disponible.

Un detalle operativo relevante es que el modelo requiere aplicar un vector de desplazamiento de logits (`best_offsets.npy`, con valores `[0.6425, 0.0, 0.375]`) antes de tomar el `argmax` para reproducir las métricas reportadas. El orden de entrada debe ser evidencia primero y afirmación después, con truncado aplicado únicamente al primer segmento y longitud máxima de 512 tokens. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de pares (evidencia, afirmación) en tres etiquetas: `SUPPORTS`, `NOT_ENOUGH_INFO` y `REFUTES`.
- Verificación de hechos en vietnamita: determinar si un fragmento de evidencia respalda, refuta o no permite verificar una afirmación.
- Inferencia de lenguaje natural (NLI) en vietnamita, útil para detección de contradicciones entre textos.
- Procesamiento de secuencias de hasta 512 tokens por par.
- Etiquetado de abstención explícita mediante la clase `NOT_ENOUGH_INFO`, que permite distinguir "refutado" de "sin evidencia suficiente".
- Ajuste del umbral de decisión mediante el vector de offsets incluido en el repositorio.
- No dispone de generación de texto libre, tool calling, capacidades multimodales ni modo de razonamiento extendido, al ser un modelo de clasificación.

## Casos de uso

- Moderación de contenidos en plataformas vietnamitas: comparar publicaciones o comentarios de usuarios con artículos de referencia y clasificar automáticamente si se contradicen, para priorizar revisiones humanas.
- Asistencia a redacciones en verificación de declaraciones: dado un extracto de una fuente oficial y una afirmación de un político, obtener una señal previa `SUPPORTS`/`REFUTES`/`NOT_ENOUGH_INFO` antes de la comprobación manual.
- Búsqueda y filtrado de contenido contradictorio en corpus: procesar pares de párrafos de noticias y marcar contradicciones, aprovechando la clase `REFUTES` para construir listas de revisión.
- Calidad de bases de conocimiento: validar afirmaciones extraídas de documentos frente a pasajes de soporte y descartar las que no tengan evidencia suficiente.
- Detección de reclamaciones sin respaldo en atención al cliente: comparar afirmaciones de agentes o usuarios contra la documentación oficial en vietnamita y marcar las no verificables.
- Análisis de discurso parlamentario o informativo: cruzar declaraciones con transcripciones o comunicados y cuantificar proporciones de afirmaciones refutadas o sin evidencia.
- Construcción de un clasificador de abstención en pipelines de QA: usar `NOT_ENOUGH_INFO` como señal de baja confianza para derivar consultas a revisión humana, dado que el modelo distingue explícitamente la falta de evidencia.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev | Macro F1 (con logit offsets) | ~87,94 % |
| Test | Macro F1 (con logit offsets) | ~86,49 % |
| Test | Macro F1 (segun `final_benchmark_metrics.json`) | 87,25 % (el autor indica que debe re-evaluarse sobre `best_model/` y `test.jsonl` para fijar una única cifra) |

El autor no publica resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no son aplicables a un modelo de clasificación de pares. Tampoco se han publicado resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB de pesos, con un pico de unos 3-4 GB incluyendo activaciones para secuencias de 512 tokens y batch pequeño.
- VRAM estimada en fp16/bf16: aproximadamente 1,1-1,2 GB de pesos, con pico de unos 2-3 GB.
- GPU recomendadas para producción: A100, H100, L40S o L4 para servir con batching; A10G o RTX 4090 para cargas medias.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4070 con 12 GB o superiores en fp16; también en GPUs de 8 GB con batch pequeño y secuencias acotadas.
- Tambien puede ejecutarse en CPU para cargas de baja latencia o por lotes, con latencias por petición mayores; no se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, y serialización vía TGI, vLLM (oportunista para clasificación), Infinity o TorchServe. No hay GGUF publicado, por lo que llama.cpp y Ollama requerirían conversión propia y no están soportados de forma oficial.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Nhatcam/xlm-roberta-large-nli-vietnamese` | 559,9 M | 512 tokens | NLI y fact-checking en vi (3 clases) | MIT | Hugging Face, 58 descargas, 1 like |
| `joeddav/xlm-roberta-large-xnli` | ~559 M (misma arquitectura) | 512 tokens | NLI multilingüe, 15 idiomas, clasificacion zero-shot | MIT | Hugging Face |
| `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli` | ~278 M | 512 tokens | NLI multilingüe zero-shot | MIT | Hugging Face |
| `cambridgeltl/vilt`-basados o modelos por idioma para vi | no disponible | no disponible | NLI en vietnamita | no disponible | no disponible |

Comparado con `joeddav/xlm-roberta-large-xnli`, este modelo reutiliza la misma base pero opera con datos de vietnamita y añade un corpus y etiquetas específicos de fact-checking, además de un ajuste de offsets. Frente a `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli`, este modelo duplica aproximadamente los parámetros a cambio de un ajuste específico en vietnamita, a costa de perder cobertura multilingüe. No se dispone de resultados de benchmark de modelos alternativos en la información proporcionada para hacer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado exclusivamente para vietnamita; su comportamiento en otros idiomas, incluido el castellano, no está documentado y previsiblemente será deficiente.
- La ventana de contexto está limitada a 512 tokens y el truncado se aplica únicamente al primer segmento; evidencias largas pueden perder la parte relevante y provocar clasificaciones erroneas hacia `NOT_ENOUGH_INFO` o `REFUTES`.
- El orden de entrada (evidencia primero, afirmación después) y el uso de `truncation="only_first"` son parte del protocolo de entrenamiento; invertirlos degrada el rendimiento.
- El autor advierte de que las métricas de test no están unificadas (86,49 % frente a 87,25 % según el archivo `final_benchmark_metrics.json`) y recomienda re-evaluar sobre `best_model/` y `test.jsonl` antes de tomar una cifra de referencia.
- Las métricas reportadas dependen de aplicar el vector de offsets `[0.6425, 0.0, 0.375]`; sin él, los resultados pueden diferir.
- Riesgo de alucinación no aplica en sentido estricto al no generar texto, pero existe riesgo de falsos positivos en `SUPPORTS` y `REFUTES` cuando la evidencia es ambigua; no se han documentado estudios de calibración por clase.
- La ficha no documenta datos de sesgo; al ser un modelo ajustado en vietnamita, puede heredar sesgos de los corpus de origen y de la base XLM-R.
- Licencia MIT: permite uso comercial y modificaciones con atribución, pero conviene revisar las restricciones de la licencia del checkpoint base `joeddav/xlm-roberta-large-xnli`, que también es MIT.
- La popularidad es baja (58 descargas, 1 like en el momento de la consulta), por lo que no hay evidencia de uso extensiva en producción.
- No hay cuantizaciones publicadas; cualquier despliegue cuantizado requeriría conversión y validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nhatcam/xlm-roberta-large-nli-vietnamese
- Checkpoint base: https://huggingface.co/joeddav/xlm-roberta-large-xnli
- Modelo NLI multilingüe alternativo: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- Documentación de `AutoModelForSequenceClassification`: https://huggingface.co/docs/transformers/model_doc/auto
