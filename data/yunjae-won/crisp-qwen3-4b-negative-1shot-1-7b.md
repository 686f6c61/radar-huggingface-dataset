# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-1.7B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-1.7B es un ajuste fino por destilación de conocimiento de Qwen/Qwen3-4B, publicado por el usuario yunjae-won el 22 de diciembre de 2026. El modelo aplica la técnica "Negative-1Shot (1.7B)" descrita en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491), en el que se propone una destilación contrastiva que compara las salidas de un profesor fuerte (Qwen3-14B) con las de una política de referencia más débil y negativamente sesgada (Qwen3-1.7B) para mejorar el razonamiento matemático del estudiante.

El modelo resuelve un problema concreto: mejorar la precisión en matemáticas competitivas de un modelo de 4.000 millones de parámetros sin recurrir a un profesor de mayor tamaño como única señal de recompensa. Es relevante porque demuestra que una política de referencia deliberadamente peor, guiada por un ejemplo resuelto con un enfoque inválido, puede servir como señal negativa fiable en la destilación contrastiva, alcanzando una Accuracy@12 media del 41,18 % en el paso 50.

La arquitectura es la de Qwen3-4B (transformer denso, 4.022.468.096 parámetros según los metadatos del Hub). El repositorio ocupa 40,2 GB, lo que sugiere que almacena varios checkpoints (etiquetas step-10 a step-50) además de los pesos principales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se mencionan versiones cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.000 millones de parámetros, y se ajusta mediante destilación contrastiva con la pérdida descrita por Won et al. (2026). La recompensa compara la política numeradora, Qwen3-14B bajo el prompt matemático estándar, con la política denominadora, Qwen3-1.7B bajo un prompt de referencia negativamente sesgado que incluye un ejemplo resuelto que comienza con un planteamiento inválido. Además, se aplica una penalización KL inversa (coeficiente β = 1) que regulariza al estudiante hacia su política inicial.

Los datos de entrenamiento provienen del split de matemáticas de OpenThoughts (dataset yunjae-won/openthoughts_math_30k_opsd_split). El entrenamiento se realizó durante 50 pasos, con checkpoints etiquetados cada 10 pasos (step-10 a step-50); la rama principal apunta a step-50. La evaluación se hizo desactivando el modo thinking, muestreando 12 completions por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un límite de 16.384 tokens nuevos.

## Capacidades

- Generación de texto conversacional en el estilo de Qwen3.
- Razonamiento matemático orientado a problemas de competición (AMC23, AIME24, AIME25, HMMT25), que es el foco del ajuste.
- Respuesta con reasoning interno desactivable: la configuración de evaluación desactiva el modo thinking, aunque el modelo base Qwen3-4B soporta etiquetas think.
- Capacidad conversacional multi-turno heredada del modelo base.
- Generación de código y matemáticas generales propio de la familia Qwen3.
- Soporte de tool calling y function calling: no documentado en la model card; se asume herencia del modelo base, pero no está verificado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de competición: uso principal del ajuste; el modelo está optimizado para problemas tipo AMC y AIME con muestreo de múltiples candidatos (Accuracy@12), por lo que encaja en pipelines de best-of-N sobre problemas de matemáticas avanzadas.
- Tutoría matemática automatizada: el modelo puede generar explicaciones paso a paso en problemas de secundaria y bachillerato, aprovechando la herencia conversacional de Qwen3-4B.
- Generación de soluciones en entornos educativos: integración en plataformas de aprendizaje que requieran resolver ejercicios con muestreo múltiple y selección por consenso.
- Investigación en destilación contrastiva: el repositorio con checkpoints cada 10 pasos (step-10 a step-50) permite estudiar la evolución de la precisión durante el entrenamiento y reproducir experimentos del artículo.
- Evaluación de técnicas de RLHF/destilación: útil como línea base para comparar métodos de destilación con profesores débiles frente a profesores fuertes.
- Sustituto ligero de modelos matemáticos de mayor tamaño: con 4.000 millones de parámetros y cuantización a 4 bits, puede desplegarse en GPU de consumo para tareas de razonamiento matemático moderado.
- Generación de conjuntos de datos sintéticos matemáticos: el modelo puede producir soluciones razonadas que sirvan como material de entrenamiento para modelos más pequeños.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Accuracy@12 media (step-50) | 41,18 % | Media sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre |

Resultados por benchmark individual: no disponibles en la información proporcionada.

Condiciones de evaluación: thinking desactivado, 12 completions por problema, temperatura 1,0, top-p 1,0, sin top-k, límite de 16.384 tokens nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.022 millones de parámetros, aproximadamente 8 GB en FP16/BF16; unos 4-5 GB en cuantización de 4 bits (no hay versiones cuantizadas oficiales publicadas).
- GPU recomendadas para FP16: RTX 3090/4090 (24 GB) con holgura amplia; A10G, L4 o A100 para despliegues en producción con lotes mayores.
- GPU de consumo: cabe en GPUs de 8 GB en cuantización de 4 bits (RTX 3060, RTX 4060) y en 12-16 GB sin cuantizar (RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: transformers (librería indicada en el Hub), text-generation-inference (tag en el Hub) y endpoints compatibles; vLLM, llama.cpp y Ollama son compatibles con modelos Qwen3-4B en safetensors/GGUF, aunque no se mencionan directamente en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-1.7B | 4.022 M | No disponible | Accuracy@12 media 41,18 % | No disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 M | 32.768 tokens (según documentación de Qwen3, no confirmado en la model card) | No disponible | Apache 2.0 (según documentación de Qwen3, no confirmado) | Hugging Face |
| Qwen/Qwen3-1.7B (política de referencia negativa) | 1.700 M aprox. | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3-14B (profesor) | 14.000 M aprox. | No disponible | No disponible | No disponible | Hugging Face |

Nota: los datos de contexto y licencia de Qwen3-4B no aparecen en la información proporcionada y se indican como no disponibles en la ficha; la comparativa se limita a lo observable en la model card del modelo evaluado.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, lo que impide confirmar si el uso comercial está permitido. Se debe consultar la licencia del modelo base Qwen3-4B antes de cualquier despliegue en producción.
- Sesgos conocidos: no documentados en la model card; al estar ajustado sobre un dataset matemático, no se ha evaluado su comportamiento fuera del dominio.
- Riesgo de alucinación: como todo modelo generativo, puede producir razonamientos matemáticos plausibles pero incorrectos; el ajuste contrastivo con un profesor débil puede reforzar sesgos del profesor en casos límite.
- Evaluación sesgada al modo sin thinking: los resultados de Accuracy@12 se obtuvieron desactivando el modo thinking, por lo que el rendimiento con thinking activado no está documentado.
- Limitación de idioma: no se especifican los idiomas soportados; se asume herencia del modelo base, pero no está verificado.
- Tamaño del repositorio: 40,2 GB para un modelo de 4.000 millones de parámetros sugiere múltiples copias de pesos (checkpoints step-10 a step-50); conviene descargar solo el checkpoint deseado para reducir el espacio en disco.
- Contexto no disponible: no se especifica la longitud de contexto máxima en la model card; debe consultarse la del modelo base Qwen3-4B antes de usarlo en tareas de contexto largo.
- Sin datos de tool calling: no se confirma soporte de llamadas a herramientas en la documentación.
- Descargas limitadas (92) y 0 likes: el modelo es muy reciente (creado el 22 de diciembre de 2026), por lo que no hay retroalimentación de la comunidad ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-1.7B
- Artículo: https://arxiv.org/abs/2612.15491
- Colección de modelos CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Checkpoints: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-1.7B/tree/step-50
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
