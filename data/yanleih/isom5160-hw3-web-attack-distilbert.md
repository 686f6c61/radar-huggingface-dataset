# YanLeiH/isom5160-hw3-web-attack-distilbert

## Resumen

El modelo `isom5160-hw3-web-attack-distilbert` es un clasificador binario de texto desarrollado por el usuario YanLeiH como parte de un trabajo académico (Homework 3 de la asignatura ISOM5160). Se trata de un ajuste fino de DistilBERT base uncased que distingue entre tráfico benigno (etiqueta 0) y tráfico de ataque (etiqueta 1) en textos con formato de petición HTTP o línea de log. El modelo se entrenó sobre 6.000 registros del conjunto de datos YangYang-Research/web-attack-detection y se validó sobre 2.000 registros separados.

Con 66.955.010 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para tareas de demostración educativa y apoyo a la revisión humana, no como un sistema de producción. La ventana de contexto efectiva está limitada a 512 tokens, el máximo nativo de DistilBERT. Su licencia Apache 2.0 y su compatibilidad con la librería transformers y con text-embeddings-inference facilitan su despliegue en entornos de prueba.

La relevancia de esta ficha es limitada: se trata de un checkpoint educativo sin descargas ni interacciones en el momento de la consulta, y el propio autor advierte que las métricas describen el conjunto muestreado, no tráfico real. Aun así, resulta un ejemplo representativo de cómo se adapta un encoder pequeño a una tarea de seguridad web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de entrada usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en precisión original) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Etiquetas | 0 = Benign, 1 = Attack |
| Tarea | Clasificación de texto binaria (text-classification) |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | YangYang-Research/web-attack-detection |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT base uncased, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT base. Sobre esa base se añadió una cabeza de clasificación binaria y se ajustaron los pesos completos. El ajuste fino se realizó sobre 6.000 registros del dataset YangYang-Research/web-attack-detection, con una partición de validación separada de 2.000 registros. La configuración declarada incluye semilla 5160, optimizador AdamW, tasa de aprendizaje 5e-5, tamaño de lote 16 y longitud máxima de entrada de 512 tokens. La release publicada corresponde a los pesos guardados tras la época 3.

No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset (proporción de clases, tipos de ataque cubiertos) ni si se aplicaron técnicas de aumento de datos o balanceo. Tampoco se indica el uso de RLHF, DPO ni ninguna innovación arquitectónica adicional. El modelo es, por tanto, un ajuste fino estándar de clasificación supervisada, sin decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Clasificación binaria de texto en dos clases: Benign (0) y Attack (1).
- Procesamiento de entradas con formato de petición HTTP o línea de log, según la descripción de la model card.
- Manejo de secuencias de hasta 512 tokens.
- Inferencia rápida en CPU y GPU gracias al tamaño reducido del encoder.
- Compatibilidad con la pipeline `text-classification` de transformers.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Capacidades multilingües no declaradas; el modelo base es uncased y entrenado principalmente en inglés.

## Casos de uso

- Filtrado previo en un WAF educativo: el modelo puede puntuar líneas de log o peticiones normalizadas y marcar las sospechosas para revisión humana, aprovechando su bajo coste computacional y su contexto de 512 tokens.
- Etiquetado asistido de datasets de seguridad: útil para preanotar muestras de tráfico web antes de una revisión manual, reduciendo el esfuerzo en la construcción de corpus.
- Demostración docente de pipelines de NLP: sirve para ilustrar el ciclo completo de ajuste fino de un encoder, evaluación con precisión/recall/F1 y publicación en Hugging Face.
- Prototipado de clasificadores de logs en entornos de laboratorio: permite validar la viabilidad de un enfoque basado en transformers pequeños antes de invertir en modelos mayores.
- Monitorización de tráfico en entornos de pruebas: integrable en scripts que procesen logs de un servidor de desarrollo y alerten de patrones anómalos con fines de aprendizaje.
- Comparación de arquitecturas en investigación: como línea base de 66 millones de parámetros frente a modelos mayores o enfoques basados en reglas en tareas de detección de ataques web.
- Clasificación por lotes en CPU: su tamaño permite procesar grandes volúmenes de líneas de log en máquinas sin GPU, adecuado para análisis offline de corpus históricos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en validación (2.000 registros) | 99,00 % |
| Exactitud en test independiente balanceado (2.000 registros) | 98,20 % (1.964 aciertos) |
| Precisión clase Attack | 99,08 % |
| Recall clase Attack | 97,30 % |
| F1 clase Attack | 98,18 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores proceden exclusivamente de la model card y describen el conjunto muestreado del dataset, no tráfico real.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB solo para pesos, más activaciones; en la práctica cabe holgadamente en cualquier GPU con 1 GB o más.
- VRAM estimada en FP16: en torno a 135 MB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso iGPU; también A100/H100 para despliegues por lotes a gran escala.
- Cabe en GPU consumer y en CPU: el modelo es viable en Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: transformers con pipeline `text-classification`, text-embeddings-inference, y conversión posible a ONNX; no se documenta soporte nativo de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isom5160-hw3-web-attack-distilbert | 66,9 M | 512 | Clasificación binaria web attack | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base general (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base general (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos especializados en detección de ataques web | no disponible | no disponible | Clasificación de tráfico | variable | no disponible |

La comparación con alternativas especializadas en detección de ataques web no está disponible en la información proporcionada. Frente a los modelos base, la diferencia principal es la cabeza de clasificación ajustada y el dominio específico, no la arquitectura.

## Limitaciones y advertencias

- Modelo educativo: el propio autor lo describe como prototipo para demostración y apoyo a la revisión humana, no como sistema de producción.
- Métricas sobre dataset muestreado: las cifras de precisión y recall describen el conjunto de YangYang-Research/web-attack-detection y pueden no generalizar a tráfico real con distinto formato, balance de clases o patrones de ataque.
- Sesgos desconocidos: no se documenta análisis de sesgos ni de robustez frente a ataques adversariales o evasión.
- Riesgo de falsos negativos: con un recall del 97,30 % en la clase Attack, aproximadamente 1 de cada 37 ataques podría no detectarse en el conjunto de evaluación.
- Limitación de contexto: entradas superiores a 512 tokens se truncan, lo que puede perder información relevante en logs largos.
- Idiomas no declarados: el modelo base es uncased en inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación comunitaria: al no tener descargas ni interacciones, no hay evidencia externa de su comportamiento.
- Fecha de creación futura en los metadatos (2026-12-06), lo que sugiere que los datos de la ficha pueden no ser fiables o estar mal registrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YanLeiH/isom5160-hw3-web-attack-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
