# Tamarillo/prompt-complexity-router-base

## Resumen

Tamarillo/prompt-complexity-router-base es un clasificador de complejidad de prompts de 307,5 millones de parámetros, desarrollado por Tamarillo sobre el backbone multilingüe jhu-clsp/mmBERT-base. Su función no es generar texto, sino puntuar cada prompt entrante en una escala de complejidad para decidir si debe enrutarse a un modelo frontera (caro) o a un modelo rápido (barato), un patrón conocido como LLM routing o RouteLLM.

La relevancia del modelo radica en que se ofrece como sustituto directo (drop-in replacement) de routellm/bert_gpt4_augmented, el router BERT de referencia de lm-sys/RouteLLM, manteniendo la misma interfaz de clasificación en tres clases (necesita modelo fuerte, empate, suficiente modelo débil) pero ampliando la ventana de contexto a 2.048 tokens (con RoPE nativo hasta 8.192) y añadiendo soporte para 15 idiomas. Está entrenado con un corpus propio de 3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de evaluación OOD generados con Phi-4-mini-instruct, distribuidos en ocho idiomas y cinco estratos ortogonales de longitud.

Se distribuye bajo licencia Apache-2.0, sin necesidad de trust_remote_code, con pesos en safetensors y exportaciones ONNX (FP32, FP16 y Gather-INT8), lo que facilita su despliegue en entornos de producción con requisitos de coste y latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; RoPE nativo hasta 8.192 |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exportaciones ONNX) |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th (15 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (concretamente la variante multilingüe mmBERT-base de jhu-clsp) adaptado como cabeza de clasificación de secuencias con tres clases. La salida se interpreta como probabilidades softmax sobre las etiquetas "necesita modelo fuerte" (0), "empate/moderado" (1) y "suficiente modelo débil" (2), de modo que la puntuación P(STRONG) coincide exactamente con la métrica que usa BERTRouter de RouteLLM (1 - (p[1] + p[2])). Adicionalmente se define una puntuación continua de complejidad S = p[0] + 0,5·p[1] en el rango [0, 1], y se recomienda un umbral de 0,29 para separar la ruta FRONTIER de la ruta FAST.

El entrenamiento se realizó sobre el dataset Tamarillo/prompt-routing-complexity-2026, compuesto por 3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test out-of-distribution generados con Phi-4-mini-instruct, estrictamente disjuntos, repartidos en ocho idiomas y cinco estratos ortogonales de longitud para evitar que el clasificador aprenda atajos basados en la longitud del prompt. El autor declara además el uso de datasets auxiliares como lmarena-ai/arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un clasificador y no en un modelo generativo.

## Capacidades

- Clasificación de complejidad de prompts en tres clases (fuerte, empate, débil) con salida softmax directamente interpretable.
- Puntuación continua de complejidad en [0, 1] para umbralización configurable.
- Enrutamiento de coste (RouteLLM): sustituye a BERTRouter sin cambios de código en lm-sys/RouteLLM.
- Soporte multilingüe en 15 idiomas (inglés, chino, español, francés, alemán, ruso, polaco, japonés, coreano, portugués, italiano, árabe, turco, neerlandés y tailandés).
- Robustez a variaciones de longitud del prompt (evaluación específica Length-Inverted OOD).
- Ejecución sin trust_remote_code, con AutoModelForSequenceClassification estándar.
- Exportaciones ONNX listas para producción (FP32, FP16, Gather-INT8) con paridad declarada del 100 % respecto al modelo PyTorch.
- Integración con text-embeddings-inference y endpoints compatibles del Hub.
- No dispone de generación de texto, tool calling, visión, audio ni modo de razonamiento extendido: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de coste en producción: cada petición de usuario pasa primero por el router, que devuelve P(STRONG); si supera 0,29 se envía a un modelo frontera y en caso contrario a un modelo pequeño, reduciendo el gasto en API sin degradar la calidad percibida.
- Sustitución directa de BERTRouter en lm-sys/RouteLLM: al mantener la misma firma de tres clases y respetar tokenizer.model_max_length = 2048, se puede reemplazar el checkpoint sin tocar el código del enrutador y ganar 4× de contexto para routing multi-turno.
- Observabilidad de agentes: clasificar en tiempo real cada paso intermedio de un agente para detectar cuándo una subtarea requiere escalado a un modelo mayor y registrar esa decisión en trazas de auditoría.
- Control de guardarraíles y presupuesto: integrar el router en una pasarela LLM para aplicar cuotas por nivel de modelo, degradando automáticamente a modelos rápidos cuando el presupuesto restante es bajo.
- Filtrado previo en pipelines de evaluación: puntuar grandes lotes de prompts antes de lanzar benchmarks caros, descartando los triviales y reservando los modelos frontera para los casos de alta complejidad.
- Enrutamiento multilingüe: al cubrir 15 idiomas, permite aplicar la misma política de routing a tráfico en español, chino, árabe o tailandés sin entrenar clasificadores separados por idioma.
- Análisis de carga de trabajo: agregar las puntuaciones de complejidad por cliente o por caso de uso para dimensionar qué proporción del tráfico justifica un modelo frontera y cuál puede servirse con modelos pequeños.
- Despliegue en el borde o navegador: las exportaciones ONNX INT8 (611,4 MB) y FP16 (587,0 MB) permiten ejecutar el router en CPU o en WASM, como demuestra la demo oficial en el navegador.

## Benchmarks y rendimiento

Resultados declarados por el autor en las dos suites OOD públicas (Length-Inverted OOD, n = 1.200; Multilingual OOD, n = 400):

| Metrica | Valor |
|---|---|
| Length-Inverted OOD ROC-AUC | 0,874 |
| Length-Inverted OOD TPR@5%FPR | 0,768 |
| Multilingual OOD ROC-AUC | 0,980 |
| Multilingual OOD TPR@5%FPR | 0,905 |
| Media OOD-2 (2 suites) | 0,927 |
| Latencia A100 @ 64 tokens | 26,4 ms |
| Latencia CPU @ 64 tokens (FP32) | 53,04 ms |
| Tamano ONNX FP16 | 587,0 MB |
| Tamano ONNX Gather-INT8 | 611,4 MB |

Comparación con la familia y con los routers de referencia:

| Modelo | Backbone | Parametros | Idiomas | Length-Inv OOD AUC | Multilingual OOD AUC | Media OOD-2 |
|---|---|---|---|---|---|---|
| prompt-complexity-router-tiny-en | ettin-encoder-32m | 32,0M | Ingles | 0,873 | 0,667 | 0,770 |
| prompt-complexity-router-small | mmBERT-small | 140,6M | Multilingue | 0,855 | 0,973 | 0,914 |
| prompt-complexity-router-base | mmBERT-base | 307,5M | Multilingue | 0,874 | 0,980 | 0,927 |
| routellm/bert_gpt4_augmented | BERT | no disponible | Ingles | no disponible | no disponible | 0,771 (segun autor) |
| nvidia/prompt-task-and-complexity-classifier | no disponible | no disponible | no disponible | no disponible | no disponible | 0,730 (segun autor) |

El autor indica que la media OOD-2 de 0,927 supone +3,6 pp respecto a la versión v1 (0,891), +15,6 pp sobre routellm y +19,7 pp sobre el clasificador de NVIDIA. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo coherente con la naturaleza de clasificador del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB (307,5M parámetros × 4 bytes) más overhead de activaciones, lo que permite ejecutar en cualquier GPU consumer con 4 GB o más.
- VRAM estimada en FP16: aproximadamente 615 MB, cabe en GPUs consumer de gama baja (GTX 1650, RTX 3050) y en iGPUs con memoria compartida suficiente.
- VRAM estimada en ONNX Gather-INT8: 611,4 MB de artefacto, ejecutable en CPU.
- GPU recomendadas: A100 o H100 para servir el router a gran escala con latencias de 26,4 ms por batch de 64 tokens; RTX 4090, RTX 3090 o L4 para despliegues de tamaño medio; cualquier GPU con más de 2 GB para desarrollo.
- CPU: el modelo corre en CPU en 53,04 ms (FP32) para 64 tokens, apto para pasarelas de routing de baja concurrencia.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP32, FP16, INT8), text-embeddings-inference, endpoints compatibles del Hub, integración con lm-sys/RouteLLM y con el SDK tamarillo-guardrails.
- Latencia y throughput: 26,4 ms en A100 y 53,04 ms en CPU para lotes de 64 tokens; el modelo tiny-en alcanza 8,73 ms en CPU con INT8, lo que da una referencia de escalado.
- Nota de compatibilidad: se requiere transformers >= 4.48 y < 5; en PyTorch 2.4.x con CUDA y lotes con padding superior a 512 tokens conviene cargar con attn_implementation="eager".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-base | 307,5M | 2.048 (RoPE 8.192) | 15 | Apache-2.0 | Clasificador de complejidad, drop-in de RouteLLM |
| routellm/bert_gpt4_augmented | no disponible | 512 | Ingles | Apache-2.0 (segun RouteLLM) | Router BERT de referencia en RouteLLM |
| nvidia/prompt-task-and-complexity-classifier | no disponible | no disponible | no disponible | no disponible | Clasificador de tarea y complejidad |
| Tamarillo/prompt-complexity-router-small | 140,6M | 2.048 | Multilingue | Apache-2.0 | Version reducida, misma familia |
| Tamarillo/prompt-complexity-router-tiny-en | 32,0M | 2.048 | Ingles | Apache-2.0 | Version minima para CPU y navegador |

Frente a routellm/bert_gpt4_augmented, la principal ventaja es el contexto 4× mayor (2.048 frente a 512 tokens), el soporte multilingüe y una mejora declarada de +15,6 pp en la media OOD-2. Frente al clasificador de NVIDIA, la ventaja es la compatibilidad directa con la interfaz de RouteLLM y una mejora declarada de +19,7 pp. Frente a las versiones small y tiny-en de la propia familia, base ofrece la mejor precisión multilingüe (0,980 AUC) a costa de 2,2× más parámetros que small y 9,6× más que tiny-en.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce respuestas, no soporta tool calling ni razonamiento multi-paso por sí mismo; solo puntúa prompts.
- El umbral recomendado de 0,29 para separar FRONTIER de FAST está calibrado sobre las suites OOD del autor; en dominios muy distintos puede requerir reajuste.
- Los resultados de benchmarks son autoinformados por el autor y se basan en conjuntos OOD generados sintéticamente con Qwen3-8B y Phi-4-mini-instruct, no en tráfico real de producción.
- La evaluación multilingüe cubre 15 idiomas, pero la información disponible no detalla el rendimiento por idioma individual; el tailandés, el neerlandés o el turco podrían tener coberturas desiguales.
- Riesgo de sesgo heredado del backbone mmBERT-base y de los datasets de preferencia de LMArena, que sobrerrepresentan ciertos estilos de prompt.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la clasificación: un prompt mal puntuado puede enviarse al modelo equivocado y degradar la calidad o el coste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (LMArena, RouteLLM, MBPP, Billsum, competition_math) por si imponen condiciones adicionales sobre datos derivados.
- Dependencia de versiones: transformers >= 4.48 y < 5 es obligatorio para las arquitecturas ModernBERT/mmBERT; routellm puede fijar versiones antiguas y provocar conflictos de dependencias.
- En PyTorch 2.4.x con CUDA y lotes con padding superior a 512 tokens es necesario usar attn_implementation="eager" para evitar problemas de atención.
- El modelo se actualizó por última vez en diciembre de 2026 y tiene 178 descargas y 0 likes en el Hub, lo que indica una adopción todavía muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Suite de guardarraíles de agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de routing: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Variante small: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
