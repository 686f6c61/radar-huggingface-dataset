# RachelYANG/hw3-web-attack-detection

## Resumen

hw3-web-attack-detection es un modelo de clasificación de texto en inglés desarrollado por RachelYANG como experimento académico para el curso ISOM5160. Se trata de un fine-tuning del modelo prajjwal1/bert-tiny, una variante reducida de BERT con solo 4,4 millones de parámetros, entrenado para distinguir entre tráfico benigno (etiqueta 0) y payloads de ataque web (etiqueta 1). El modelo forma parte de un ejercicio docente y está pensado para ejecutarse en CPU.

El modelo resuelve una tarea binaria de detección de ataques web a partir de texto, con una ventana de entrada máxima de 192 tokens. Se entrenó sobre el dataset YangYang-Research/web-attack-detection con particiones equilibradas y disjuntas a nivel de texto exacto: 10.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test de desarrollo no tocado durante el ajuste. Alcanza una precisión del 96,15 % en validación y del 96,05 % en el conjunto de desarrollo.

Su relevancia es limitada y de carácter didáctico: el propio autor lo describe como un prototipo de enseñanza y no como un control de seguridad de producción. No hay benchmarks públicos, descargas ni validación independiente, y el modelo no debe confundirse con un sistema de detección de intrusiones listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (bert-tiny, encoder transformer) |
| Parametros totales | 4.386.178 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (entrada máxima) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de prajjwal1/bert-tiny, un encoder transformer de tipo BERT con una arquitectura muy reducida (hidden size 128, 2 capas y 2 cabezas de atención en la versión base), lo que da lugar a 4,4 millones de parámetros. Sobre esa base se añade una cabeza de clasificación binaria para la tarea text-classification. La entrada se trunca a 192 tokens, por lo que los registros más largos pierden información.

El entrenamiento se realizó en CPU con el run seleccionado "tiny_lr1e4" (tasa de aprendizaje 1e-4). El dataset empleado es YangYang-Research/web-attack-detection, con particiones equilibradas y disjuntas a nivel de texto exacto: 10.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test de desarrollo. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales. El autor indica que la implementación y la documentación de evidencias contaron con asistencia de herramientas GenAI (ChatGPT/Codex). No se especifica el número total de tokens de entrenamiento ni la composición detallada del corpus.

## Capacidades

- Clasificación binaria de texto: distingue entre tráfico benigno (etiqueta 0) y payload de ataque web (etiqueta 1).
- Procesamiento de entradas de hasta 192 tokens, con truncación de las más largas.
- Inferencia en CPU gracias a su tamaño reducido (4,4 millones de parámetros).
- Funciona exclusivamente en inglés.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Filtrado preliminar de payloads en un WAF experimental: el modelo puede clasificar cadenas de petición HTTP cortas como benignas o sospechosas antes de pasarlas a un motor de reglas más costoso, aprovechando su baja latencia en CPU.
- Docencia y prácticas de seguridad: sirve como ejemplo reproducible de fine-tuning de un transformer pequeño para una tarea de clasificación binaria en un curso universitario.
- Prototipado rápido de pipelines de clasificación de logs: al caber en CPU, permite montar un clasificador de prueba en entornos sin GPU para validar el flujo de datos antes de invertir en modelos mayores.
- Generación de etiquetas auxiliares en un corpus de seguridad: puede usarse para preetiquetar muestras y acelerar la revisión manual, siempre con verificación humana posterior.
- Experimentos de destilación o comparación de arquitecturas: su tamaño lo convierte en una línea base ligera frente a la que medir modelos BERT mayores en la misma tarea.
- Análisis de tráfico en entornos con recursos limitados: dispositivos edge o contenedores sin acelerador donde un modelo de 4,4 millones de parámetros es viable y uno de cientos de millones no lo sería.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son las métricas de precisión sobre sus propias particiones:

| Metrica | Valor |
|---|---|
| Precisión en validación | 96,15 % |
| Precisión en test de desarrollo | 96,05 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en la mayoría de entornos CPU.
- Opciones de despliegue: transformers (PyTorch) con pesos safetensors; compatible con pipelines de Hugging Face, ONNX Runtime y servicios de inferencia ligeros. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw3-web-attack-detection | 4,4 M | 192 tokens | Clasificación binaria de ataques web | MIT | Hugging Face |
| prajjwal1/bert-tiny (base) | 4,4 M | 512 tokens | Modelo base sin fine-tuning para esta tarea | Apache 2.0 | Hugging Face |
| BERT-base (referencia genérica) | 110 M | 512 tokens | Clasificación de texto general | Apache 2.0 | Hugging Face |

No se dispone de comparaciones de rendimiento con otros modelos de detección de ataques web en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo califica como prototipo docente y no como control de seguridad de producción.
- No es el benchmark oculto del TA (asistente de enseñanza); las métricas reportadas corresponden a particiones propias del dataset.
- Las etiquetas del dataset y los atajos de la fuente pueden limitar la generalización a tráfico real.
- Las entradas de más de 192 tokens se truncan, lo que puede perder información relevante en payloads largos.
- Solo soporta inglés.
- Riesgo de sesgo heredado del dataset de entrenamiento y de la fuente de los datos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- No hay validación independiente ni descargas que permitan evaluar su robustez.
- La licencia MIT permite uso comercial, pero el autor desaconseja explícitamente su uso como control de seguridad.
- Parte de la implementación y documentación se realizó con asistencia de herramientas GenAI, según indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RachelYANG/hw3-web-attack-detection
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Dataset: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
