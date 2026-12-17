# perissin/clasificador-muchocine

## Resumen

`perissin/clasificador-muchocine` es un modelo de clasificación de texto en español obtenido mediante fine-tuning del discriminador ELECTRA `mrm8488/electricidad-base-discriminator`. El autor es el usuario de Hugging Face `perissin` y el modelo está pensado para tareas de clasificación textual, presumiblemente relacionadas con reseñas de cine (por el nombre "muchocine"), aunque la model card no detalla la taxonomía de clases ni el dataset empleado.

Arquitectura ELECTRA (discriminador) con 109.854.725 parámetros totales en pesos, guardado en formato safetensors y compatible con la librería `transformers` y con endpoints de inferencia. El entrenamiento se realizó con el `Trainer` de Hugging Face durante 3 épocas, alcanzando una precisión de 0,9993 y una pérdida de validación de 0,0066 sobre el conjunto de evaluación.

Es relevante como ejemplo de fine-tuning ligero y reproducible de un encoder español para clasificación, aunque la ausencia de documentación sobre el dataset, las etiquetas y la licencia limita su uso directo en producción sin verificación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador, transformer encoder) |
| Parámetros totales | 109.854.725 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo base orientado a español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tarea | text-classification |
| Tamaño del repositorio | 1,8 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `mrm8488/electricidad-base-discriminator`, un discriminador ELECTRA preentrenado en español. ELECTRA sustituye el objetivo de modelado de lenguaje enmascarado por detección de tokens reemplazados, lo que produce encoders más eficientes en parámetros que BERT a igualdad de capacidad. El modelo resultante tiene 109.854.725 parámetros y se distribuye en safetensors.

El entrenamiento se realizó con el `Trainer` de Hugging Face sobre un dataset no especificado ("unknown dataset" en la model card). Hiperparámetros: learning rate 5e-05, batch size de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas. La evolución fue: época 1 con pérdida 0,6733 y precisión 0,9856; época 2 con pérdida 0,0363 y precisión 0,9968; época 3 con pérdida 0,0037 y precisión 0,9993. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto en español (tarea `text-classification`).
- Salida de etiquetas de clase con puntuaciones asociadas, según el pipeline estándar de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de reseñas de cine: el modelo puede etiquetar automáticamente reseñas de películas en español (por ejemplo, sentimiento positivo/negativo) si la taxonomía de clases coincide con la del fine-tuning; requiere verificar previamente las etiquetas del dataset de entrenamiento.
- Moderación de comentarios: aplicar el clasificador sobre comentarios de usuarios en plataformas de contenido para filtrar o priorizar según la etiqueta predicha, con umbrales de confianza ajustables.
- Enrutado de tickets de soporte: usar las etiquetas como señal de categorización en un pipeline de atención al cliente, siempre que las clases del modelo se mapeen a las categorías del negocio.
- Análisis de opinión a escala: procesar lotes de textos en español con el pipeline de `transformers` en CPU o GPU para obtener etiquetas y puntuaciones de confianza agregadas.
- Filtrado previo en datasets: emplear el clasificador como paso de limpieza para separar documentos relevantes de ruido antes de un entrenamiento posterior.
- Prototipado de clasificadores específicos de dominio: servir como punto de partida (fine-tuning adicional) para tareas de clasificación en español con presupuesto computacional reducido, dado su tamaño de ~110 M de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,0066 |
| Accuracy (evaluación) | 0,9993 |

Evolución durante el entrenamiento:

| Época | Paso | Validation Loss | Accuracy |
|---|---|---|---|
| 1.0 | 872 | 0,0586 | 0,9856 |
| 2.0 | 1744 | 0,0147 | 0,9968 |
| 3.0 | 2616 | 0,0066 | 0,9993 |

El `model-index` del autor está vacío (`results: []`), por lo que no hay benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para 110 M de parámetros; menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); también funciona en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline de text-classification), endpoints de Hugging Face (marcado como `endpoints_compatible`), exportación a ONNX no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perissin/clasificador-muchocine | 109,9 M | no disponible | Clasificación de texto (español) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M (ELECTRA base) | no disponible | Encoder preentrenado (español) | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Encoder preentrenado (español) | no disponible | Hugging Face |

La comparativa se limita al modelo base y a un encoder español de tamaño equivalente; no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, la taxonomía de clases ni el dominio exacto, lo que impide validar su comportamiento fuera del conjunto de evaluación original.
- La precisión de 0,9993 procede de un conjunto de evaluación no descrito; puede reflejar sobreajuste o un conjunto de evaluación poco representativo.
- No se especifica la licencia, por lo que el uso comercial no está autorizado de forma explícita.
- No se documentan sesgos conocidos, pero al derivar de un encoder español preentrenado hereda los sesgos de su corpus de preentrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de clasificaciones erróneas con alta confianza fuera de la distribución de entrenamiento.
- No se documenta la longitud máxima de contexto soportada; los modelos ELECTRA base suelen limitarse a 512 tokens, pero este dato no está confirmado en la ficha.
- El repositorio ocupa 1,8 GB, muy por encima de lo esperable para 110 M de parámetros en safetensors, lo que sugiere artefactos adicionales (checkpoints, optimizador) en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/perissin/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
