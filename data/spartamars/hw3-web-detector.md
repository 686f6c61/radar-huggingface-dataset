# SpartaMars/hw3-web-detector

## Resumen

El modelo `SpartaMars/hw3-web-detector` es un clasificador de texto binario derivado de `google/bert_uncased_L-2_H-128_A-2`, un transformer BERT extremadamente compacto (2 capas, 128 dimensiones ocultas, 2 cabezas de atención) diseñado para ejecutarse en CPU. El autor, SpartaMars, lo ha afinado para distinguir entre peticiones web benignas (etiqueta 0) y cargas maliciosas o payloads (etiqueta 1), dentro del contexto de un trabajo académico (ISOM5160 Homework 3). El modelo se entrenó sobre 6.000 filas balanceadas del dataset `YangYang-Research/web-attack-detection`.

Con 4.386.178 parámetros totales y un tamaño de repositorio prácticamente nulo, se trata de un prototipo didáctico, no de un control de seguridad listo para producción. Su relevancia es limitada pero ilustrativa: muestra cómo un transformer minúsculo puede alcanzar precisiones cercanas al 96-97% en una tarea de clasificación de tráfico web con un coste computacional mínimo. Es útil como referencia para experimentos de detección de ataques web en entornos con recursos restringidos o como base para comparaciones con modelos de mayor tamaño.

El modelo se publicó en diciembre de 2026 bajo licencia Apache 2.0, sin descargas ni interacciones registradas en Hugging Face, y con la advertencia explícita del autor de que no debe usarse como mecanismo de seguridad en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) con cabeza de clasificación binaria |
| Parámetros totales | 4.386.178 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor nominal; la inferencia recomendada usa `max_length=96` con truncamiento |
| Tipos de cuantización | No disponible (el modelo es tan pequeño que la cuantización no es necesaria) |
| Idiomas soportados | No disponible (el tokenizador base es `uncased` en inglés, pero la tarea es clasificación de peticiones web) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/bert_uncased_L-2_H-128_A-2`, un BERT reducido a 2 capas de encoder, 128 dimensiones ocultas y 2 cabezas de atención. Sobre esta base se añadió una cabeza de clasificación de dos clases y se actualizaron todos los pesos durante el fine-tuning. El entrenamiento se realizó sobre 6.000 filas balanceadas del dataset `YangYang-Research/web-attack-detection`, con semilla 5160 y retención de la época 2 según la configuración de sufijo. No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales.

La innovación técnica es mínima por diseño: se trata de un fine-tuning estándar de clasificación de texto. El autor indica que la implementación, las ejecuciones de entrenamiento y la documentación contaron con asistencia de ChatGPT/Codex. La validación alcanzó un 97,33% de accuracy sobre 1.200 filas, y un conjunto de desarrollo-test separado dio un 95,88% sobre 1.600 filas. El benchmark de calificación oculto no estaba disponible.

## Capacidades

- Clasificación binaria de peticiones web: distingue entre tráfico benigno (etiqueta 0) y payload malicioso (etiqueta 1).
- Inferencia en CPU: el tamaño reducido del modelo permite ejecutarlo sin GPU.
- Procesamiento de texto con truncamiento: la pipeline debe invocarse con `truncation=True` y `max_length=96`, conservando el tokenizador guardado para preservar el borde seleccionado de una petición larga.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- No dispone de modo thinking, visión ni audio.
- Salidas con scores no calibrados: las probabilidades no deben interpretarse como confianza calibrada.

## Casos de uso

- Filtrado preliminar de tráfico web en entornos de laboratorio: el modelo puede clasificar peticiones HTTP como benignas o sospechosas antes de pasarlas a un WAF o a un analista, aprovechando su bajo coste y su ejecución en CPU.
- Docencia y experimentación en seguridad: sirve como ejemplo práctico de fine-tuning de un transformer minúsculo para clasificación de ataques web, útil en asignaturas de machine learning aplicado a ciberseguridad.
- Prototipado rápido de detectores de payloads: al necesitar solo CPU y un repositorio de tamaño despreciable, permite iterar sobre datasets propios de peticiones web sin infraestructura GPU.
- Generación de etiquetas auxiliares en pipelines de datos: puede preetiquetar grandes volúmenes de peticiones web para su posterior revisión humana, reduciendo el esfuerzo de anotación.
- Pruebas de integración con Transformers y Text Embeddings Inference: el tag `text-embeddings-inference` y `endpoints_compatible` permiten desplegarlo en servicios de inferencia ligeros para validar arquitecturas de despliegue.
- Comparación de arquitecturas compactas: como baseline para medir cuánto rendimiento se pierde al reducir un BERT a 2 capas y 128 dimensiones frente a modelos mayores en tareas de clasificación de tráfico.
- Análisis de logs HTTP en entornos con recursos limitados: dispositivos edge o contenedores sin GPU pueden ejecutar el modelo para marcar peticiones anómalas en tiempo casi real.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Validación (1.200 filas) | Accuracy | 97,33% |
| Desarrollo-test (1.600 filas) | Accuracy | 95,88% |
| Benchmark de calificación oculto | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo cabe en memoria RAM convencional (menos de 100 MB en fp32).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, etc.) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos edge.
- Opciones de despliegue: pipeline de `transformers` en CPU, Text Embeddings Inference (por el tag `text-embeddings-inference`), y despliegue compatible con endpoints. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpartaMars/hw3-web-detector | 4,39 M | No disponible (inferencia a 96 tokens) | Clasificación binaria de peticiones web | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 | ~4,4 M | 512 tokens (BERT estándar) | Modelo base sin fine-tuning | Apache 2.0 | Hugging Face |
| Modelos BERT-base de clasificación de texto | ~110 M | 512 tokens | Clasificación genérica | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas específicas de detección de ataques web en la información proporcionada.

## Limitaciones y advertencias

- Prototipo didáctico: el autor advierte explícitamente que no debe usarse como control de seguridad en producción.
- Scores no calibrados: las probabilidades de salida no reflejan confianza calibrada y pueden variar con nuevas mezclas de tráfico.
- Generalización limitada: el entrenamiento se realizó sobre 6.000 filas de un único dataset; sistemas y tráfico nuevos pueden comportarse de forma diferente.
- Contexto truncado: la inferencia recomendada usa `max_length=96`, por lo que peticiones largas pierden información; es necesario conservar el tokenizador guardado para preservar el borde seleccionado.
- Idiomas no declarados: no hay información sobre soporte multilingüe; el tokenizador base es `uncased` en inglés.
- Riesgo de alucinación: no aplica directamente a una tarea de clasificación, pero sí existe riesgo de falsos positivos y falsos negativos en la detección.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja su uso como control de seguridad; cualquier uso en producción es responsabilidad del implementador.
- Sin benchmark de calificación oculto: el rendimiento real en conjuntos no vistos no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/SpartaMars/hw3-web-detector
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Dataset: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
