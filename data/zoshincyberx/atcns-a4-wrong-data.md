# ZoshinCyberX/atcns-a4-wrong-data

## Resumen
`atcns-a4-wrong-data` es un clasificador de sentimiento en texto en inglés, publicado por el usuario ZoshinCyberX en Hugging Face el 30 de diciembre de 2026. Se trata de un fine-tuning de `prajjwal1/bert-tiny`, un transformer encoder de la familia BERT con 4.386.178 parámetros, entrenado sobre el conjunto de datos `stanfordnlp/sst2` (análisis de sentimiento de frases en inglés con etiquetas binarias positivo/negativo).

Su relevancia es fundamentalmente didáctica o experimental: el nombre del repositorio ("wrong-data") sugiere que el modelo se entrenó deliberadamente con datos incorrectos o etiquetas invertidas, probablemente como parte de un ejercicio de auditoría, detección de datos envenenados o análisis de robustez en pipelines de IA. No está pensado para producción ni para uso general, y no presenta métricas de evaluación publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder Transformer, `bert-tiny`) |
| Parámetros totales | 4.386.178 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se declara en la model card; bert-tiny estándar admite 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el dataset de entrenamiento es en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un fine-tuning completo de `prajjwal1/bert-tiny`, un encoder Transformer de dos capas con dimensiones ocultas de 128 y 2 cabezas de atención, diseñado originalmente como una alternativa ultraligera para tareas de NLP con recursos limitados. La cabeza de clasificación produce dos logits (positivo/negativo) para tareas de sentimiento binario.

El entrenamiento se realizó sobre `stanfordnlp/sst2`, el corpus de Stanford Sentiment Treebank en su configuración binaria (STSA-2), que contiene aproximadamente 67.000 frases etiquetadas como positivas o negativas. No se aportan datos en la model card sobre el número de épocas, la semilla de entrenamiento, la composición detallada del split ni si hubo modificación deliberada de etiquetas. El nombre del modelo ("wrong-data") indica que los datos utilizados en el fine-tuning pueden haber sido corruptos o adversarialmente manipulados, lo que constituye el principal aspecto técnico distintivo: probablemente se diseñó para estudiar el impacto de datos envenenados o etiquetas incorrectas en la precisión de un clasificador pequeño.

No se documenta ninguna innovación técnica adicional: ni decodificación especulativa, ni atención lineal, ni entrenamiento con RLHF/DPO (no aplicable a un clasificador).

## Capacidades
- Clasificación de sentimiento en texto inglés: devuelve la probabilidad de que una frase sea positiva o negativa.
- Inferencia sobre secuencias cortas (frases), limitada por la ventana de contexto estándar de bert-tiny (512 tokens como máximo, aunque no se confirma en la model card).
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni capacidades multilingües declaradas.
- No dispone de modo "thinking" ni etiquetas think.
- Su utilidad real, si el nombre "wrong-data" refleja el proceso de entrenamiento, radica en servir como caso de estudio para auditoría y depuración de modelos entrenados con datos erróneos.

## Casos de uso
- Auditoría de pipelines de datos: utilizar el modelo como ejemplo negativo en ejercicios de detección de etiquetas corruptas; se pueden comparar sus predicciones con las de un modelo entrenado sobre SST2 limpio para medir el impacto del ruido en las etiquetas.
- Investigación en robustez adversaria: emplear este clasificador en experimentos sobre sensibilidad a datos envenenados en modelos pequeños de la familia BERT, sirviendo como baseline "dañado" para comparar estrategias de mitigación.
- Pruebas de integración en Hugging Face Inference Endpoints: el tag `endpoints_compatible` y `text-embeddings-inference` indica que el repositorio es desplegable en la infraestructura gestionada de Hugging Face; útil para probar el flujo de despliegue de clasificadores mínimos.
- Docencia en fine-tuning: ejemplo práctico de cómo ajustar un bert-tiny (4,4 millones de parámetros) sobre un dataset de clasificación estándar y observar el efecto de la calidad de los datos.
- Generación de datos sintéticos adversarios: producción de predicciones erróneas controladas para evaluar la robustez de ensembles o filtros de datos en un pipeline de anotación.
- Benchmarking de cuantización e infraestructura: modelo de tamaño reducido para validar el rendimiento de `text-embeddings-inference` o de librerías de inferencia en entornos con pocos recursos.

No se recomienda su uso en atención al cliente, moderación de contenido ni análisis de sentimiento de producción, dado que el nombre y la falta de métricas suponen un riesgo grave de respuestas erróneas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (fp32), dado que el modelo tiene 4,38 millones de parámetros; en fp16 o bf16 ocupa en torno a 9 MB de pesos.
- GPU recomendadas: cualquier GPU moderna o incluso integrada es suficiente; no se necesita A100, H100 ni RTX 4090. Un CPU moderno puede ejecutar inferencia en milisegundos por frase.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, iGPU, Apple Silicon) y también en CPU sin aceleración.
- Opciones de despliegue: transformers (pipeline de `text-classification`), Hugging Face Inference Endpoints (por los tags `endpoints_compatible` y `text-embeddings-inference`), y posiblemente llama.cpp si se convierte a GGUF, aunque no se documenta. vLLM y Ollama no son necesarios ni recomendados para este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia esperada en CPU sería de pocos milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento SST2 | Licencia | Estado |
|---|---|---|---|---|---|
| atcns-a4-wrong-data | 4,39 M | no declarado (estándar 512) | Sí (posiblemente datos erróneos) | MIT | 0 descargas, 0 likes |
| prajjwal1/bert-tiny | 4,39 M | 512 | No (base general) | Apache 2.0 | Muy popular |
| distilbert-base-uncased | 66 M | 512 | Requiere fine-tuning | Apache 2.0 | Muy popular |
| textattack/bert-base-uncased-SST-2 | 109 M | 512 | Sí (SST2 limpio) | Apache 2.0 | Ampliamente validado |

La comparativa directa con `textattack/bert-base-uncased-SST-2` muestra la diferencia esperable: aquel modelo, entrenado sobre SST2 con etiquetas limpias, alcanza cerca del 93 % de precisión en la tarea; `atcns-a4-wrong-data`, si los datos son corruptos, debería presentar una precisión muy inferior o degradada, aunque no se publican cifras.

## Limitaciones y advertencias
- Sesgos desconocidos: no hay evaluación de sesgos ni de toxicidad publicada; el dataset SST2 tiene sesgos propios de reseñas de películas en inglés.
- Riesgo elevado de alucinación en el sentido de predicciones incorrectas: el nombre del modelo implica que los datos de entrenamiento pueden ser incorrectos, por lo que sus salidas no deben tomarse como fiables.
- La model card no documenta idiomas soportados; se asume inglés por procedencia de SST2, pero no existe confirmación.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es apto para producción por su origen y falta de evaluación.
- Restricción de contexto no confirmada: la model card no declara la longitud máxima de secuencia; aunque bert-tiny admite hasta 512 tokens, el entrenamiento sobre SST2 (frases cortas) probablemente limita el rendimiento a entradas cortas.
- Falta total de métricas: no hay precisión, F1, matriz de confusión ni comparativa con la línea base; un despliegue real sería irresponsable sin validación previa.
- Advertencia nominal: el identificador "wrong-data" sugiere que el modelo fue entrenado deliberadamente con datos incorrectos, por lo que no se recomienda su uso fuera de contextos de auditoría, docencia o investigación.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ZoshinCyberX/atcns-a4-wrong-data
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/sst2
- Librería de inferencia: https://github.com/huggingface/text-embeddings-inference
