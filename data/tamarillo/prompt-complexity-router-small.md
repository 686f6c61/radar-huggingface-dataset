# Tamarillo/prompt-complexity-router-small

## Resumen

Tamarillo/prompt-complexity-router-small es un clasificador de texto encoder-only de 140,6 millones de parámetros diseñado para enrutar peticiones entre modelos de lenguaje grandes (LLM) y pequeños según la complejidad del prompt. Lo desarrolla el usuario Tamarillo y se publica bajo licencia Apache-2.0. Su función es estimar, con una sola pasada de inferencia, si un prompt requiere un modelo de frontera o si basta con uno rápido y barato, lo que permite reducir costes en pipelines de agentes sin degradar la calidad percibida.

El modelo se construye sobre el backbone jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT, y se entrena como clasificador de tres clases compatible con el `BERTRouter` de lm-sys/RouteLLM: la clase 0 indica que hace falta el modelo fuerte, la 1 representa empate y la 2 que basta el modelo débil. Es un drop-in replacement directo de `routellm/bert_gpt4_augmented` (278,1 M de parámetros), con la mitad de tamaño y una ventana de 2.048 tokens que cuadruplica el contexto típico de enrutado.

Esta versión v2 incorpora destilación online y cobertura multilingüe en más de 15 idiomas, con un rendimiento OOD medio declarado de 0,914 ROC-AUC en dos suites públicas, frente a 0,877 de la v1. Su relevancia actual radica en que el enrutado por complejidad se ha convertido en una palanca de costes estándar en despliegues de agentes, y este modelo ofrece esa funcionalidad con un encoder pequeño, sin `trust_remote_code` y con exportación ONNX lista para CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT/mmBERT), clasificación de secuencias con 3 clases |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (ONNX), q8 (transformers.js/WASM) |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |
| Tamano del repo | 3,4 GB |
| Descargas | 257 |
| Fecha de creacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (variante mmBERT-small) con cabeza de clasificación de tres etiquetas. ModernBERT sustituye la atención tradicional por atención con RoPE y alternancia de capas locales y globales, lo que permite contextos nativos de 8.192 tokens aunque el checkpoint se entrene con 2.048. La salida softmax se interpreta de dos maneras: la probabilidad de la clase 0 reproduce exactamente la puntuación `1 - (p[1] + p[2])` del `BERTRouter` de RouteLLM, y una puntuación continua de complejidad se calcula como `p[0] + 0.5 * p[1]` en el rango [0, 1].

El entrenamiento combina un corpus propio, Tamarillo/prompt-routing-complexity-2026 (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD estrictamente disjuntos generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales de longitud), con datasets auxiliares: preferencias humanas de lmarena (140k y 55k), batallas juez GPT-4 de routellm, competition_math, mbpp y billsum. La v2 aplica destilación online, lo que explica la mejora de 0,877 a 0,914 en ROC-AUC OOD medio respecto a la v1. No se detalla en la información disponible el número total de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de complejidad de prompts en tres niveles (fuerte, empate, débil) con una pasada de encoder.
- Puntuación continua de complejidad en [0, 1] para umbrales ajustables por coste.
- Enrutado multilingüe en 16 idiomas, con OOD multilingüe de 0,973 ROC-AUC.
- Invariancia a longitud: OOD con inversión de longitud de 0,855 ROC-AUC, útil para prompts largos que no son intrínsecamente complejos.
- Compatibilidad drop-in con `BERTRouter` de lm-sys/RouteLLM sin modificar el código del router.
- Alternativa a nvidia/prompt-task-and-complexity-classifier como `AutoModelForSequenceClassification` estándar.
- Exportación ONNX con paridad del 100 % en Gather-INT8 y ejecución en navegador vía transformers.js.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de costes en producción: cada petición de usuario se clasifica antes de llamar al LLM; si la puntuación de complejidad supera 0,28 se envía al modelo de frontera y, si no, al modelo rápido, reduciendo el gasto en consultas triviales.
- Sustitución directa de RouteLLM: al ser compatible con `BERTRouter`, se puede cambiar el checkpoint sin tocar el pipeline existente y ganar contexto de 2.048 tokens para conversaciones multi-turno.
- Observabilidad de agentes: registrar la distribución de complejidad de las peticiones permite detectar desviaciones de tráfico y ajustar umbrales o presupuestos por caso de uso.
- Despliegue en el borde o en navegador: con ONNX INT8 (255,9 MB) o q8 en transformers.js, el clasificador corre localmente en el cliente y evita enviar prompts a un servicio externo.
- Filtrado previo en pipelines RAG: descartar consultas simples antes de activar recuperación o modelos grandes, reservando el coste para preguntas que lo justifican.
- Enrutado multilingüe en atención al cliente: con cobertura en 16 idiomas y OOD multilingüe de 0,973, se puede aplicar la misma política de umbral en mercados con idiomas distintos.
- Evaluación de calidad de prompts: usar la puntuación continua para auditar si los prompts internos son excesivamente complejos y simplificarlos antes de enviarlos al modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (ROC-AUC y TPR@5%FPR):

| Metrica | prompt-complexity-router-small | prompt-complexity-router-base | prompt-complexity-router-tiny-en |
|---|---|---|---|
| Parametros | 140,6 M | 307,5 M | 32,0 M |
| Idiomas | Multilingue | Multilingue | Ingles |
| Length-Inv OOD (AUC / T5) | 0,855 / 0,728 | 0,874 / 0,768 | 0,873 / 0,742 |
| Multilingual OOD (AUC / T5) | 0,973 / 0,875 | 0,980 / 0,905 | 0,667 / 0,080 |
| Public OOD-2 Mean | 0,914 | 0,927 | 0,770 |
| Latencia A100 @ 64 tok | 26,5 ms | 26,4 ms | 12,6 ms |
| Latencia CPU @ 64 tok | 25,90 ms (INT8) | 53,04 ms (FP32) | 8,73 ms (INT8) |
| ONNX Gather-INT8 | 255,9 MB | 611,4 MB | 67,2 MB |

Comparación declarada frente a alternativas: +14,3 pp de ROC-AUC OOD medio sobre routellm/bert_gpt4_augmented y +18,4 pp sobre nvidia/prompt-task-and-complexity-classifier. No se han publicado resultados de benchmarks en la información disponible para tareas distintas del enrutado (MMLU, HumanEval, GSM8K), ya que el modelo no genera texto.

## Requisitos de hardware

- VRAM para FP32: aproximadamente 0,6 GB de pesos más activaciones; cabe en cualquier GPU consumer.
- VRAM para FP16: aproximadamente 0,3 GB; ejecutable en GPUs integradas y en CPU sin problema.
- ONNX Gather-INT8: 255,9 MB, apto para CPU, navegador y dispositivos de borde.
- GPUs recomendadas: A100 para lotes grandes con latencia de 26,5 ms a 64 tokens; RTX 4090, RTX 3090 o incluso GTX 1650 sobran para inferencia en tiempo real.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU con latencia de 25,90 ms a 64 tokens (INT8).
- Opciones de despliegue: transformers (>=4.48,<5), ONNX Runtime, transformers.js, Text Embeddings Inference, vLLM no aplica (no es generativo).
- Throughput: no disponible más allá de las latencias puntuales declaradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento OOD |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-small | 140,6 M | 2.048 (8.192 nativo) | 16 | Apache-2.0 | 0,914 ROC-AUC medio |
| routellm/bert_gpt4_augmented | 278,1 M | 512 | Ingles | no disponible en la informacion | 0,771 ROC-AUC medio (implícito, -14,3 pp) |
| nvidia/prompt-task-and-complexity-classifier | 183,9 M | no disponible | Ingles | no disponible en la informacion | 0,730 ROC-AUC medio (implícito, -18,4 pp) |
| Tamarillo/prompt-complexity-router-base | 307,5 M | 2.048 (8.192 nativo) | 16 | Apache-2.0 | 0,927 ROC-AUC medio |

## Limitaciones y advertencias

- Es un clasificador, no un generador: no responde preguntas ni ejecuta herramientas; su única salida es una distribución de tres clases.
- El umbral recomendado de 0,28 para separar FRONTIER de FAST es una heurística del autor y debe recalibrarse con datos propios de cada despliegue.
- El entrenamiento se apoya en prompts sintéticos generados por Qwen3-8B y Phi-4-mini-instruct; puede heredar sesgos de esos generadores y de los datasets de preferencias de LMArena.
- La cobertura de 16 idiomas no incluye todos los idiomas; para lenguas fuera de la lista el rendimiento no está garantizado.
- La ventana de entrenamiento es de 2.048 tokens; aunque el modelo soporte 8.192 nativos, no hay evidencia de calidad más allá de 2.048.
- Requiere transformers >=4.48 y <5 por la arquitectura ModernBERT; puede entrar en conflicto con versiones antiguas fijadas por routellm.
- En PyTorch 2.4.x con CUDA y lotes con padding de más de 512 tokens conviene usar `attn_implementation="eager"`.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía ni soporte; verificar la procedencia de los datasets auxiliares antes de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Dataset de enrutado: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- RouteLLM: https://github.com/lm-sys/RouteLLM
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Variante base: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Alternativa de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
