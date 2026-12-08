# winnie120/isom5160-homework3-distilroberta

## Resumen

El modelo `winnie120/isom5160-homework3-distilroberta` es un clasificador de texto binario obtenido mediante fine-tuning de DistilRoBERTa sobre peticiones HTTP, con el objetivo de distinguir tráfico benigno (etiqueta 0) de cargas maliciosas o payloads de ataque web (etiqueta 1). Lo desarrolla el usuario winnie120 en el contexto de la asignatura ISOM5160 (Homework 3), por lo que se trata de un prototipo docente y no de un modelo pensado para producción.

Parte de `distilbert/distilroberta-base`, un transformer encoder de 82,1 millones de parámetros, y se ha ajustado sobre 60.000 ejemplos equilibrados del dataset `YangYang-Research/web-attack-detection`, con un límite de entrada de 384 tokens. El autor reporta un 99,775 % de acierto sobre 4.000 ejemplos de validación en la época 2 (3.991 correctos, 5 falsos positivos y 4 falsos negativos).

Su relevancia es limitada y acotada al ámbito académico: sirve como ejemplo de pipeline de clasificación de seguridad web con un modelo pequeño, desplegable en CPU y con licencia Apache 2.0, pero carece de evaluación independiente, de documentación multilingüe y de cualquier garantía de robustez frente a ataques reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilada, DistilRoBERTa) |
| Parametros totales | 82.119.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens (límite de entrada declarado) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo base; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no se declara lista de idiomas; hereda el entrenamiento mayoritariamente en inglés de RoBERTa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer tipo RoBERTa en su variante destilada, con 6 capas, 12 cabezas de atención y dimensión oculta de 768, sobre la que se añade una cabeza de clasificación de una sola etiqueta (clasificación binaria). El modelo base es `distilbert/distilroberta-base`, y el fine-tuning se realizó sobre el dataset `YangYang-Research/web-attack-detection`, con 60.000 ejemplos equilibrados entre tráfico benigno y payloads maliciosos, según indica la model card.

La model card menciona que la época 2 alcanzó 3.991 aciertos sobre 4.000 ejemplos de validación (99,775 %), con 5 falsos positivos y 4 falsos negativos, e incluye el commit de código de entrenamiento `e6e48f45ec96afbdfee13a5743b4799287c27b55`. No se documentan detalles sobre el preprocesado, la tokenización de peticiones HTTP, el uso de RLHF/DPO (no aplicable en un clasificador) ni técnicas de aumento de datos. Tampoco se especifica el número total de tokens de entrenamiento ni la composición exacta del corpus más allá de la referencia al dataset.

## Capacidades

- Clasificación binaria de texto: distingue entre petición benigna (etiqueta 0) y payload malicioso (etiqueta 1).
- Procesamiento de entradas de hasta 384 tokens, adecuado para peticiones HTTP, cabeceras y cuerpos de tamaño moderado.
- Inferencia ligera en CPU o GPU de gama baja gracias a sus 82 millones de parámetros.
- No soporta tool calling ni function calling: es un modelo de clasificación, no generativo.
- No soporta razonamiento multi-paso ni comportamiento agente.
- Capacidades multilingües no documentadas; el modelo base está entrenado principalmente en inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Filtrado previo de peticiones en un WAF experimental: el modelo puede puntuar cada petición HTTP y marcar como sospechosas aquellas con probabilidad alta de payload, actuando como capa adicional de detección en un entorno de laboratorio.
- Detección de inyección SQL o XSS en formularios web: al clasificar el cuerpo de la petición, puede señalar entradas que se desvían del patrón benigno aprendido, útil para pruebas de concepto en asignaturas de seguridad.
- Etiquetado de datasets de tráfico web: sirve para preanotar logs de acceso y reducir el trabajo manual antes de una revisión humana, dado su bajo coste de inferencia.
- Docencia y experimentación: ejemplo reproducible de fine-tuning de DistilRoBERTa para clasificación de seguridad, con código y commit documentados.
- Prototipado rápido en CPU: al caber en cualquier portátil, permite validar ideas de detección antes de invertir en modelos mayores.
- Análisis de logs en pipelines batch: puede procesar grandes volúmenes de peticiones en lotes con throughput alto en una sola GPU consumer o incluso en CPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Conjunto |
|---|---|---|
| Exactitud en validación (época 2) | 99,775 % | 4.000 ejemplos del dataset del autor |
| Falsos positivos | 5 | 4.000 ejemplos |
| Falsos negativos | 4 | 4.000 ejemplos |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Los únicos datos proceden de la validación interna del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (82 M de parámetros ocupan ~328 MB) y en torno a 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque está sobredimensionada para ellas.
- Cabe holgadamente en GPU consumer e incluso en CPU: un portátil convencional puede ejecutar inferencia en milisegundos por muestra.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, ONNX Runtime, TorchScript, o servidores ligeros como FastAPI con el modelo cargado. No se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera latencia de pocos milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| winnie120/isom5160-homework3-distilroberta | 82,1 M | 384 tokens | Clasificación binaria web | Apache 2.0 | Hugging Face (0 descargas) |
| distilbert/distilroberta-base | 82,1 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| ProsusAI/finbert | ~110 M | 512 tokens | Clasificación financiera | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face |

La comparación con modelos de la misma categoría (encoders pequeños para clasificación) muestra que este modelo es más pequeño que RoBERTa-base y que FinBERT, pero su contexto es inferior (384 frente a 512 tokens) y su evaluación es mucho más limitada. No se dispone de comparaciones con otros clasificadores de tráfico web en la información proporcionada.

## Limitaciones y advertencias

- Modelo docente: la propia model card lo describe como "teaching prototype", sin garantías de robustez en producción.
- Evaluación limitada: los resultados provienen únicamente de la validación interna del autor (4.000 ejemplos); no hay test independiente ni validación cruzada.
- Riesgo de sobreajuste al dataset: 60.000 ejemplos equilibrados de un único corpus pueden no representar la distribución real de tráfico web, lo que favorece falsos positivos y negativos en dominios distintos.
- Sesgos desconocidos: no se documenta análisis de sesgos ni de idiomas; el modelo base está entrenado mayoritariamente en inglés y puede degradarse con peticiones en otros idiomas o con codificaciones no vistas.
- Riesgo de alucinación no aplicable (es un clasificador), pero sí de clasificaciones erróneas con alta confianza.
- Límite de contexto de 384 tokens: peticiones largas se truncan, lo que puede ocultar payloads al final del cuerpo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción de seguridad requiere validación adicional.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de revisión por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/winnie120/isom5160-homework3-distilroberta
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Dataset: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
- Repositorio de código de entrenamiento: no disponible como enlace directo (solo se cita el commit `e6e48f45ec96afbdfee13a5743b4799287c27b55`)
- Paper de DistilRoBERTa: no disponible en la información proporcionada
- Demo: no disponible
