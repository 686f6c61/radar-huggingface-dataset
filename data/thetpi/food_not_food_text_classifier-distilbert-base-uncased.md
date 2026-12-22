# ThetPi/food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`food_not_food_text_classifier-distilbert-base-uncased` es un modelo de clasificación de texto binaria (comida / no comida) publicado por el usuario ThetPi en Hugging Face. Se trata de un fine-tuning de `distilbert/distilbert-base-uncased`, el encoder distilled de 6 capas y 66,9 millones de parámetros derivado de BERT-base, orientado a etiquetar fragmentos de texto según su temática gastronómica.

El modelo se entrenó con el `Trainer` de la librería Transformers durante 10 épocas sobre un conjunto de datos no documentado, alcanzando una precisión de 1,0 y una pérdida de validación de 0,0006 en la evaluación reportada por el autor. Por su tamaño reducido y su licencia Apache 2.0, es apto para filtrar o enrutar contenidos en pipelines de datos a gran escala con coste de inferencia muy bajo.

Es relevante como ejemplo de clasificador ligero y desplegable en CPU, aunque la ausencia de documentación sobre el dataset, los idiomas y la metodología de evaluación limita seriamente su uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de DistilBERT-base; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización dinámica posible vía Transformers/ONNX) |
| Idiomas soportados | no disponible (modelo base en inglés; no se documenta el idioma del dataset de ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT-base-uncased, un encoder de 6 capas y 12 cabezas de atención con 66,9 millones de parámetros, destilado de BERT-base y preentrenado en inglés. Sobre esa base se añade una cabeza de clasificación de secuencia para la tarea binaria comida / no comida, siguiendo el flujo estándar de `AutoModelForSequenceClassification`.

El ajuste se realizó con `Trainer` durante 10 épocas, con tasa de aprendizaje 1e-4, tamaño de lote 32 (entrenamiento y evaluación), semilla 42, optimizador AdamW fusionado (`ADAMW_TORCH_FUSED`, betas 0,9 y 0,999, epsilon 1e-8) y planificador lineal. La tabla de resultados muestra 70 pasos totales (7 pasos por época), lo que implica un conjunto de entrenamiento de aproximadamente 224 ejemplos. La pérdida de entrenamiento desciende de 0,4584 en la época 1 a 0,0007 en la época 10, y la precisión de validación pasa de 0,98 a 1,0 desde la época 2. No se documenta el dataset, su composición, el número de tokens ni si se aplicó algún tipo de regularización o aumento de datos.

## Capacidades

- Clasificación binaria de texto: asigna una etiqueta de comida o no comida a una secuencia de entrada.
- Procesamiento de texto en inglés (heredado del modelo base `uncased`); el idioma del conjunto de ajuste no está documentado.
- Inferencia rápida en CPU y GPU de gama baja gracias a sus 66,9 millones de parámetros.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face (etiquetas `endpoints_compatible` y `region:us`).
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Filtrado de contenidos gastronómicos en agregadores de recetas: el modelo puede etiquetar titulares, descripciones o reseñas para separar contenido culinario del resto antes de indexarlo.
- Moderación y enrutamiento en foros de cocina: clasificar mensajes entrantes para dirigirlos al subforo adecuado o descartar spam no relacionado con alimentación.
- Construcción de datasets temáticos: procesar grandes volúmenes de texto (tuits, reseñas, artículos) y conservar solo los fragmentos etiquetados como comida para entrenar otros modelos.
- Enriquecimiento de catálogos de productos: etiquetar descripciones de ítems en marketplaces para detectar automáticamente los que pertenecen a la categoría alimentación.
- Análisis de tendencias sociales: monitorizar menciones en redes y cuantificar la proporción de conversación sobre comida frente a otros temas.
- Prefiltro en pipelines de búsqueda: reducir el corpus antes de aplicar modelos más costosos (embeddings, rerankers) en un sistema de recuperación de recetas.
- Clasificación de consultas de usuario en asistentes culinarios: decidir si una pregunta entrante debe dirigirse al módulo de recetas o a otro dominio.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (no se especifica el conjunto ni su tamaño):

| Metrica | Valor |
|---|---|
| Accuracy | 1,0 |
| Loss (evaluación) | 0,0006 |

Evolución durante el entrenamiento (extracto de la model card):

| Epoca | Training Loss | Validation Loss | Accuracy |
|---|---|---|---|
| 1 | 0,4584 | 0,1142 | 0,98 |
| 2 | 0,0435 | 0,0088 | 1,0 |
| 5 | 0,0014 | 0,0010 | 1,0 |
| 10 | 0,0007 | 0,0006 | 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La precisión de 1,0 debe interpretarse con cautela: con 7 pasos por época y 10 épocas, el conjunto de evaluación es muy pequeño y probablemente solapa con el de entrenamiento o está insuficientemente documentado.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 M de parámetros ≈ 268 MB de pesos más activaciones); en FP16 aproximadamente 134 MB de pesos.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, T4, L4, etc.
- Cabe holgadamente en GPU consumer e incluso en CPU (inferencia de milisegundos por secuencia en un núcleo moderno).
- Opciones de despliegue: Transformers (`pipeline("text-classification")`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), ONNX Runtime, y exportación a GGUF para llama.cpp si se requiere. No es compatible con vLLM ni TGI en su configuración habitual para modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera throughput de miles de secuencias por segundo en GPU y cientos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThetPi/food_not_food_text_classifier-distilbert-base-uncased | 66,9 M | 512 tokens (estándar DistilBERT) | Clasificación binaria comida/no comida | Apache 2.0 | Hugging Face (24 descargas) |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (MLM, sin cabeza de clasificación) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base encoder | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base encoder | MIT | Hugging Face |

No se han identificado clasificadores públicos equivalentes de comida / no comida en la información disponible. Frente a los modelos base de la tabla, este fine-tuning aporta una cabeza específica de clasificación binaria, pero carece de la documentación y el respaldo de los modelos oficiales.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones vacías ("More information needed"): no se documenta el dataset de entrenamiento, su tamaño, su origen ni su composición.
- La precisión de 1,0 y la pérdida de 0,0006 sugieren un conjunto de evaluación muy pequeño (7 pasos por época) y posible sobreajuste; no hay garantía de generalización a datos reales.
- No se especifican los idiomas soportados; el modelo base es en inglés y el dataset de ajuste es desconocido, por lo que el comportamiento en castellano o en otros idiomas es impredecible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos; al ser un clasificador temático, puede heredar sesgos del corpus de ajuste no declarado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se mantenga el aviso de licencia.
- El modelo tiene solo 24 descargas y 0 likes, sin evidencia de uso en producción ni validación independiente.
- No es adecuado para tareas distintas de la clasificación binaria comida / no comida; no debe emplearse como modelo generativo ni como extractor de características sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThetPi/food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
