# Tamarillo/prompt-complexity-router-small

## Resumen

Tamarillo/prompt-complexity-router-small es un clasificador de complejidad de prompts de 140,6 millones de parámetros, desarrollado por Tamarillo y publicado bajo licencia Apache-2.0. Su función no es generar texto, sino puntuar cada prompt de entrada para decidir si debe enviarse a un modelo grande (frontier) o a uno pequeño (fast), actuando como router dentro de arquitecturas de enrutamiento tipo RouteLLM. Resuelve el problema del coste de inferencia: en lugar de mandar todas las peticiones al modelo más caro, el clasificador estima la dificultad de la consulta y la deriva al modelo adecuado.

El modelo parte del backbone encoder jhu-clsp/mmBERT-small (arquitectura ModernBERT multilingüe) y se presenta como sustituto directo de routellm/bert_gpt4_augmented, con una única línea de código en lm-sys/RouteLLM. Está entrenado con 2.048 tokens de longitud (RoPE nativo de 8.192) y cubre 15 idiomas, lo que lo hace útil en despliegues multilingües donde el enrutamiento debe funcionar más allá del inglés.

La versión v2 se ha destilado en línea y reporta una media ROC-AUC OOD de 0.914 en dos suites públicas, con 0.855 en la suite de longitud invertida y 0.973 en la multilingüe según los datos de la model card. Su tamaño reducido (2,0× menor que routellm y 24 % menor que nvidia/prompt-task-and-complexity-classifier) permite ejecutarlo en CPU con latencias de 25,90 ms por prompt de 64 tokens en su variante ONNX Gather-INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, backbone jhu-clsp/mmBERT-small); clasificación de secuencias de 3 clases |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB), FP16, FP32; variante q8 para Transformers.js |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder basado en ModernBERT (variante mmBERT-small de JHU CLSP), adaptado a clasificación de secuencias con tres etiquetas: 0 = se necesita modelo fuerte, 1 = empate o complejidad moderada, 2 = basta un modelo débil. La puntuación exacta de RouteLLM se obtiene como `1 - (softmax[1] + softmax[2])`, equivalente a `softmax[0]`, y se ofrece además una puntuación de complejidad continua en [0, 1] calculada como `softmax[0] + 0.5 * softmax[1]`. El tokenizador fija `model_max_length` a 2.048, lo que amplía cuatro veces el contexto de enrutamiento respecto al checkpoint original de RouteLLM dentro de un `BERTRouter` sin modificar.

El entrenamiento combina destilación en línea con un corpus propio (Tamarillo/prompt-routing-complexity-2026, con 3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD de Phi-4-mini-instruct, repartidos en 8 idiomas y 5 estratos ortogonales a la longitud) y datos auxiliares de preferencias y tareas: lmarena-ai/arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. La model card declara explícitamente que no requiere `trust_remote_code` y que es compatible con `transformers>=4.48,<5`.

## Capacidades

- Clasificación de complejidad de prompts en tres niveles (fuerte, empate, débil) y puntuación continua de complejidad en [0, 1].
- Enrutamiento coste-calidad: selección entre modelo frontier y modelo rápido según umbral configurable (por defecto 0,28 para la puntuación RouteLLM).
- Sustituto directo de `BERTRouter` de lm-sys/RouteLLM con una sola línea de código.
- Alternativa a nvidia/prompt-task-and-complexity-classifier como `AutoModelForSequenceClassification`.
- Multilingüe en 15 idiomas, con rendimiento OOD multilingüe reportado de 0.973 ROC-AUC.
- Robustez frente a la longitud del prompt (suite de longitud invertida con 0.855 ROC-AUC).
- Ejecución en CPU y en navegador mediante ONNX Runtime y Transformers.js (variante q8).
- No genera texto, no hace tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de costes en producción: cada petición de usuario pasa por el clasificador y, si la puntuación supera el umbral, se deriva a un modelo grande; en caso contrario, a uno pequeño. El ahorro se mide directamente en tokens de inferencia evitados.
- Atención al cliente multilingüe: con 15 idiomas cubiertos y contexto de 2.048 tokens, permite enrutar conversaciones multi-turno en español, alemán o japonés sin depender de un clasificador solo en inglés.
- Observabilidad de agentes: etiquetar cada paso de un agente con su complejidad estimada para detectar qué subtareas consumen modelos caros y optimizar el grafo de llamadas.
- Puerta de calidad en pipelines RAG: decidir si una consulta recuperada requiere un modelo de razonamiento o basta uno rápido, reduciendo latencia en consultas simples.
- Despliegue en el navegador: la variante ONNX q8 (255,9 MB) permite clasificar prompts localmente en una aplicación web con Transformers.js, sin enviar el texto a un servidor.
- Filtrado previo en sistemas de evaluación: clasificar lotes de prompts de benchmarks o datasets para estratificar por dificultad antes de comparar modelos.
- Enrutamiento en edge o entornos sin GPU: con 25,90 ms por prompt de 64 tokens en CPU (INT8), es viable en servidores modestos o contenedores sin acelerador.

## Benchmarks y rendimiento

Datos reportados en la model card (v2):

| Metrica | Valor |
|---|---|
| Public OOD 2-Suite Mean ROC-AUC | 0.914 |
| Length-Inverted OOD ROC-AUC | 0.855 |
| Length-Inverted OOD TPR@5%FPR | 0.728 |
| Multilingual OOD ROC-AUC | 0.973 |
| Multilingual OOD TPR@5%FPR | 0.875 |
| Latencia A100 @ 64 tokens | 26,5 ms |
| Latencia CPU @ 64 tokens (Gather-INT8) | 25,90 ms |
| Paridad INT8 | 100,0 % |

Comparativa dentro de la familia v2 según la model card:

| Modelo | Backbone | Parametros | Idiomas | Public OOD-2 Mean | A100 @ 64 tok | CPU @ 64 tok |
|---|---|---|---|---|---|---|
| prompt-complexity-router-tiny-en | ettin-encoder-32m | 32,0M | Inglés | 0.770 | 12,6 ms | 8,73 ms (INT8) |
| prompt-complexity-router-small | mmBERT-small | 140,6M | Multilingüe | 0.914 | 26,5 ms | 25,90 ms (INT8) |
| prompt-complexity-router-base | mmBERT-base | 307,5M | Multilingüe | 0.927 | 26,4 ms | 53,04 ms (FP32) |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP16 (140,6M parámetros); aproximadamente 256 MB en ONNX Gather-INT8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; se han medido latencias en A100 (26,5 ms por prompt de 64 tokens). Funciona en RTX 4090, RTX 3090 y GPUs de gama media sin problema.
- Cabe en cualquier GPU consumer e incluso en CPU: la variante INT8 corre a 25,90 ms por prompt de 64 tokens en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU y edge), Transformers.js (navegador), Text Embeddings Inference (etiqueta del repo), endpoints compatibles, e integración con lm-sys/RouteLLM mediante `BERTRouter`.
- Nota de dependencias: ModernBERT/mmBERT requiere `transformers>=4.48,<5`; con PyTorch 2.4.x y CUDA, para lotes con padding de más de 512 tokens conviene cargar con `attn_implementation="eager"`.
- Throughput: no se han publicado cifras de throughput agregado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-small | 140,6M | 2.048 (8.192 nativo) | 15 | Apache-2.0 | Router de complejidad, drop-in RouteLLM |
| routellm/bert_gpt4_augmented | 278,1M | No disponible | Inglés principalmente | No disponible en la información | Router BERT de referencia de RouteLLM |
| nvidia/prompt-task-and-complexity-classifier | 183,9M | No disponible | Inglés | No disponible en la información | Clasificador de tarea y complejidad |
| Tamarillo/prompt-complexity-router-base | 307,5M | 2.048 (8.192 nativo) | 15 | Apache-2.0 | Variante mayor de la misma familia, 0.927 OOD-2 |

Según la model card, el modelo supera a routellm en 14,3 puntos porcentuales de ROC-AUC media OOD y a nvidia en 18,4 puntos, con menor número de parámetros en ambos casos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo emite probabilidades de clase.
- El umbral de enrutamiento (0,28 por defecto) es una recomendación de la model card y debe recalibrarse según el par de modelos y el presupuesto de coste de cada despliegue.
- Los resultados reportados son de la model card del autor y no han sido verificados de forma independiente en la información disponible.
- Riesgo de deriva si el dominio de prompts difiere del corpus de entrenamiento (prompts de Qwen3-8B y Phi-4-mini-instruct); conviene validar con datos propios.
- Aunque cubre 15 idiomas, el rendimiento en idiomas no representados en el entrenamiento no está garantizado.
- Posibles sesgos heredados de los datasets de preferencias (lmarena) y de los jueces utilizados en la destilación.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias de los modelos base y datasets auxiliares en un despliegue en producción.
- Conflicto de dependencias conocido: `routellm` puede fijar una versión de `transformers` incompatible con ModernBERT; hay que instalar `routellm` primero y actualizar `transformers` después.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Variante base: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Dataset lmarena-ai/arena-human-preference-140k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Dataset lmarena-ai/arena-human-preference-55k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-55k
- Dataset routellm/gpt4_judge_battles: https://huggingface.co/datasets/routellm/gpt4_judge_battles
- Dataset qwedsacf/competition_math: https://huggingface.co/datasets/qwedsacf/competition_math
- Dataset google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset FiscalNote/billsum: https://huggingface.co/datasets/FiscalNote/billsum
