# RafaOnieva/hw1-hc3-detector

## Resumen

RafaOnieva/hw1-hc3-detector es un clasificador de texto afinado a partir de sentence-transformers/all-MiniLM-L6-v2, un transformer encoder de tipo BERT con 22,7 millones de parámetros. Su tarea es la detección de texto generado por IA, concretamente la discriminación entre texto humano y texto producido por ChatGPT en el corpus HC3 (Human ChatGPT Comparison Corpus). Lo publica el usuario RafaOnieva bajo licencia Apache 2.0.

El modelo resuelve un problema acotado y bien delimitado: dada una pieza de texto en inglés, asignarle una etiqueta binaria que indique si procede de un humano o de un modelo generativo. Se apoya en la representación densa que produce MiniLM, un encoder ligero pensado originalmente para similitud semántica y recuperación, reconvertido aquí en cabeza de clasificación de secuencias.

Su relevancia práctica deriva de dos factores: el tamaño reducido (0,1 GB de repositorio, 22,7 M de parámetros) lo hace desplegable en hardware muy modesto, y la model card declara una exactitud del 99,01 % en test frente a un baseline del 84,49 %. No obstante, esas cifras proceden de la propia model card y no se acompañan de detalle metodológico sobre la partición de evaluación, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, MiniLM) con cabeza de clasificación de secuencias |
| Parametros totales | 22.713.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de all-MiniLM-L6-v2; típicamente 512 tokens, no confirmado en la información) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización posterior vía herramientas estándar) |
| Idiomas soportados | inglés (campo `language: en` en la model card; el campo de idiomas del repo figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de all-MiniLM-L6-v2, un encoder BERT destilado de 6 capas y 384 dimensiones ocultas, diseñado para producir embeddings de frase. Sobre esa base se añade una cabeza de clasificación de secuencias y se afina de forma supervisada para una tarea binaria (humano frente a ChatGPT). No se trata, por tanto, de un modelo generativo sino de un clasificador discriminativo: no produce texto, emite una etiqueta y su distribución de probabilidad asociada.

El entrenamiento se realiza sobre el dataset Hello-SimpleAI/HC3, un corpus que empareja preguntas con respuestas escritas por humanos y por ChatGPT. La model card no detalla el número de tokens de entrenamiento, la composición exacta del split, la presencia de RLHF/DPO (irrelevante en un clasificador) ni hiperparámetros como tasa de aprendizaje, épocas o técnica de congelación de capas. Tampoco se documenta si se aplicó aumentación de datos o balanceo de clases. La única innovación reseñable es el propio enfoque: reutilizar un encoder de embeddings ligeros como detector de texto sintético, lo que abarata enormemente la inferencia frente a alternativas basadas en modelos generativos.

## Capacidades

- Clasificación binaria de texto en inglés: humano frente a generado por ChatGPT.
- Detección de texto sintético en respuestas a preguntas, alineada con el formato del corpus HC3.
- Inferencia muy rápida y económica gracias a sus 22,7 M de parámetros y su naturaleza encoder.
- Integración con la librería transformers mediante pipeline de text-classification.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Cobertura multilingüe no disponible: la model card declara únicamente inglés.

## Casos de uso

- Moderación de contenido en foros y plataformas: filtrar respuestas sospechosas de haber sido generadas por ChatGPT antes de su publicación, usando el clasificador como primera barrera de bajo coste en un pipeline de moderación.
- Control de integridad académica: precribar entregas o respuestas de cuestionarios en inglés para señalar posibles textos generados, derivando los casos positivos a revisión humana.
- Auditoría de datasets: detectar contaminación por texto sintético en corpus recopilados de la web, etiquetando muestras sospechosas antes de usarlas en entrenamiento.
- Enriquecimiento de pipelines de datos: añadir una columna de probabilidad de generación sintética a grandes volúmenes de texto, aprovechando su reducido coste computacional para procesar lotes masivos.
- Filtrado en sistemas de atención al cliente: identificar respuestas de agentes o de usuarios que hayan sido redactadas por un modelo generativo, útil para métricas de calidad interna.
- Prototipado e investigación en detección de IA: servir como línea base ligera y reproducible sobre HC3 para comparar con detectores más grandes o con enfoques basados en perplexidad.
- Despliegue en entornos con recursos limitados: ejecutar la detección en CPU o en GPUs de gama baja dentro de servicios edge, dado el tamaño de 0,1 GB del repositorio.

## Benchmarks y rendimiento

La model card únicamente declara dos cifras de exactitud en test, sin desglose por clase, sin matriz de confusión y sin especificar la partición empleada.

| Metrica | Baseline | Fine-tuned |
|---|---|---|
| Accuracy (test) | 84,49 % | 99,01 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible, lo que es esperable dado que se trata de un clasificador y no de un modelo generativo. Tampoco se aportan métricas de precisión, recall o F1, que serían las relevantes para evaluar un detector binario.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32; unos pocos cientos de MB en fp16 o int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el modelo funciona bien en CPU. Cualquier GPU moderna (RTX 3060 en adelante, T4, A10, A100, H100) lo ejecuta con latencias despreciables.
- Cabe en GPU consumer: sí, en todas, incluidas GPUs integradas y entornos sin GPU dedicada.
- Opciones de despliegue: transformers con pipeline de text-classification, text-embeddings-inference, endpoints compatibles, y exportación a ONNX o cuantización con herramientas estándar para servir en CPU.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput alto en lotes sobre CPU y muy alto sobre GPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RafaOnieva/hw1-hc3-detector | 22,7 M | no disponible | Detección humano/ChatGPT (HC3) | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 (base) | 22,7 M | 512 tokens (típico) | Embeddings de frase | Apache 2.0 | Hugging Face |
| Detectores basados en RoBERTa afinados sobre HC3 | ~125 M | 512 tokens | Detección humano/ChatGPT | variable según autor | Hugging Face |

La comparación con alternativas específicas de detección de texto generado no está disponible en la información proporcionada: no se han localizado en la búsqueda modelos directamente comparables con métricas publicadas en el mismo corpus. Frente a su modelo base, la diferencia es de propósito (clasificación frente a embeddings), no de escala. Frente a detectores basados en RoBERTa, este modelo sacrifica capacidad representacional a cambio de un coste de inferencia mucho menor.

## Limitaciones y advertencias

- El modelo se entrena y evalúa sobre HC3, un corpus concreto de respuestas a preguntas; su generalización a otros dominios, formatos o generadores distintos de ChatGPT no está documentada.
- La exactitud del 99,01 % procede de la model card sin detalle del split ni de las métricas por clase; un desbalanceo en el corpus podría inflar la exactitud aparente.
- No hay información sobre sesgos demográficos, temáticos o estilísticos del corpus de entrenamiento.
- Riesgo de falsos positivos sobre texto humano con estilo formal o repetitivo, y de falsos negativos sobre texto generado y posteriormente editado por humanos.
- Cobertura limitada al inglés; no se declaran otros idiomas.
- La longitud de contexto efectiva no está documentada en la información disponible; textos largos podrían truncarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Con 18 descargas y 0 likes, el modelo carece de validación comunitaria independiente; no debe adoptarse en producción crítica sin una evaluación propia sobre el dominio objetivo.
- No es un modelo generativo: no puede emplearse para producir texto, razonar ni invocar herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RafaOnieva/hw1-hc3-detector
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Repositorio original de HC3 (Hello-SimpleAI): https://github.com/Hello-SimpleAI/chatgpt-comparison-detection
- Documentación de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
