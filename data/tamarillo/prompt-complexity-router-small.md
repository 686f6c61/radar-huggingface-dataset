# Tamarillo/prompt-complexity-router-small

## Resumen

Tamarillo/prompt-complexity-router-small es un clasificador de complejidad de prompts y enrutamiento de coste de LLM desarrollado por Tamarillo, publicado bajo licencia Apache-2.0. Está pensado como sustituto directo de una línea de `routellm/bert_gpt4_augmented` (`BERTRouter` de `lm-sys/RouteLLM`) y como alternativa de puntuación de complejidad a `nvidia/prompt-task-and-complexity-classifier`. El modelo recibe un prompt y devuelve una puntuación de complejidad y una probabilidad de que la consulta requiera un modelo de frontera (strong) frente a uno rápido (weak), lo que permite enrutar dinámicamente peticiones entre modelos caros y baratos.

La versión v3 está destilada con un ensamble de dos profesores y se basa en el backbone `jhu-clsp/mmBERT-small` (arquitectura ModernBERT multilingüe) con 140,6 millones de parámetros. Se entrenó con contexto de 2.048 tokens (RoPE nativo de 8.192) y soporta 16 idiomas, incluidos español, inglés, chino, francés, alemán, ruso, japonés, coreano, portugués, italiano, árabe, turco, neerlandés, tailandés e hindi. Incluye artefactos ONNX con paridad declarada del 100 % para ejecución en CPU y navegador vía transformers.js.

Su relevancia actual radica en la optimización de costes en pipelines agénticos: en lugar de enviar todas las peticiones a un modelo de frontera, el router decide por prompt cuál usar. En la model card se reporta una media OOD de 0,897 en tres suites públicas, con 0,968 de AUC en la suite multilingüe OOD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; RoPE nativo de 8.192 |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente el backbone multilingüe `jhu-clsp/mmBERT-small`. La cabeza es de clasificación de secuencias con tres clases: etiqueta 0 = se necesita modelo strong, etiqueta 1 = empate/moderado, etiqueta 2 = basta modelo weak. La puntuación compatible con RouteLLM se calcula como `1 - (softmax[1] + softmax[2]) == softmax[0]`, y la puntuación continua de complejidad como `softmax[0] + 0.5 * softmax[1]`. El checkpoint fija `tokenizer.model_max_length` a 2.048, lo que amplía a 4× la ventana de contexto respecto a la configuración estándar de `BERTRouter` sin modificar el código de `lm-sys/RouteLLM`.

El entrenamiento v3 emplea destilación con un ensamble de dos profesores sobre el corpus abierto `Tamarillo/prompt-routing-complexity-2026` (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD estrictamente disjuntos generados con Phi-4-mini-instruct, repartidos en 8 idiomas y 5 estratos ortogonales a la longitud). Se complementa con datasets públicos como `lmarena-ai/arena-human-preference-140k`, `lmarena-ai/arena-human-preference-55k`, `routellm/gpt4_judge_battles`, `withmartian/routerbench`, `qwedsacf/competition_math`, `google-research-datasets/mbpp` y `FiscalNote/billsum`. No se detalla en la información disponible si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento. La model card cita el paper arXiv:2605.18859.

## Capacidades

- Clasificación de complejidad de prompts en tres clases (strong / tie / weak) y puntuación continua en [0, 1].
- Enrutamiento de coste compatible con `lm-sys/RouteLLM` (`BERTRouter`) como reemplazo directo sin cambios de código.
- Soporte multilingüe en 16 idiomas, con AUC de 0,968 en la suite multilingüe OOD reportada.
- Evaluación robusta frente a variaciones de longitud (suite Length-Inverted OOD: AUC 0.861).
- Generalización a prompts agénticos de 2026 (TwinRouterBench-2026: AUC 0.863, TPR@5%FPR 0.283).
- Inferencia en CPU y navegador mediante ONNX Gather-INT8 con paridad declarada del 100 % (3/3).
- Compatible con `transformers` (`AutoModelForSequenceClassification`), `text-embeddings-inference` y `transformers.js`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso propio; solo puntúa prompts.

## Casos de uso

- Enrutamiento dinámico de peticiones en producción: sustituir `BERTRouter` de RouteLLM para decidir entre un modelo de frontera y uno económico por prompt, reduciendo coste sin cambiar el código existente.
- Optimización de costes en pipelines agénticos: evaluar cada subconsulta de un agente antes de despacharla a un LLM caro, usando el umbral de calibración (~0,29) para mantener el presupuesto de modelo strong.
- Observabilidad de agentes: registrar la distribución de complejidad de las peticiones para detectar cambios de patrón en el tráfico o picos de consultas que requieren modelos de frontera.
- Gateways de LLM multi-proveedor: integrar el clasificador como paso previo de un gateway que decida proveedor y modelo según la puntuación de complejidad.
- Inferencia en el borde o en navegador: desplegar el ONNX Gather-INT8 (255,9 MB, ~27 ms en CPU a 64 tokens) para clasificar prompts localmente sin enviar datos a un servidor.
- Filtrado previo de tráfico en aplicaciones de chat: descartar o redirigir consultas triviales a un modelo pequeño antes de invocar un modelo grande, con coste de clasificación despreciable.
- Evaluación comparativa de routers: usar la suite OOD pública y el corpus `prompt-routing-complexity-2026` para comparar políticas de enrutamiento propias frente a baselines.

## Benchmarks y rendimiento

Datos reportados en la model card (v3 small frente a v2 small y baselines externos):

| Metrica | v3 small (este) | v2 small | routellm (278M) | nvidia (184M) |
|---|---|---|---|---|
| Media OOD 3 suites | 0.897 | 0.895 | +17.9 pp por debajo | +14.2 pp por debajo |
| TwinRouterBench-2026 AUC | 0.863 | 0.858 | no disponible | no disponible |
| TwinRouterBench-2026 TPR@5%FPR | 0.283 | 0.233 | no disponible | no disponible |
| Length-Inverted OOD AUC | 0.861 | 0.855 | no disponible | no disponible |
| Length-Inverted OOD F1 | 0.850 | 0.844 | no disponible | no disponible |
| Length-Inverted OOD T5 | 0.738 | 0.728 | no disponible | no disponible |
| AutoBench-2026 AUC | 0.542 | 0.529 | no disponible | no disponible |
| Arena-140K Non-EN AUC | 0.936 | 0.935 | no disponible | no disponible |
| Arena-140K Non-EN ρ | 0.718 | 0.710 | no disponible | no disponible |

Rendimiento de inferencia reportado: 25,8 ms en A100 a 64 tokens; 27,29 ms en CPU con Gather-INT8 a 64 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 280 MB para los 140,6 M de parámetros, más overhead de activaciones; no se publica cifra exacta.
- GPU recomendadas: A100 (25,8 ms a 64 tokens según la model card); cualquier GPU consumer moderna puede ejecutarlo dado su tamaño.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) con holgura; también en CPU.
- Opciones de despliegue: `transformers` (`AutoModelForSequenceClassification`), ONNX Runtime (Gather-INT8), `transformers.js` en navegador, `text-embeddings-inference`. Compatible con `lm-sys/RouteLLM` como `BERTRouter`.
- Latencia: 25,8 ms en A100 a 64 tokens; 27,29 ms en CPU con Gather-INT8 a 64 tokens.
- Nota de dependencias: requiere `transformers>=4.48,<5`; en PyTorch 2.4.x + CUDA con lotes >512 tokens con padding, usar `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | TwinRouter-2026 AUC / T5 | Length-Inv OOD AUC / T5 | Multilingual OOD AUC | Media OOD-3 | Licencia |
|---|---|---|---|---|---|---|---|---|
| prompt-complexity-router-tiny-en (v2) | jhu-clsp/ettin-encoder-32m | 32,0 M | EN | 0.863 / 0.000 | 0.873 / 0.742 | 0.667 | 0.801 | Apache-2.0 |
| prompt-complexity-router-small (v3, este) | jhu-clsp/mmBERT-small | 140,6 M | Multi | 0.863 / 0.283 | 0.861 / 0.738 | 0.968 | 0.897 | Apache-2.0 |
| prompt-complexity-router-base (v2) | jhu-clsp/mmBERT-base | 307,5 M | Multi | 0.914 / 0.365 | 0.874 / 0.768 | 0.980 | 0.923 | Apache-2.0 |
| routellm/bert_gpt4_augmented | BERT | 278 M | no disponible | no disponible | no disponible | no disponible | ~0.718 (inferido de +17.9 pp) | no disponible |
| nvidia/prompt-task-and-complexity-classifier | no disponible | 184 M | no disponible | no disponible | no disponible | no disponible | ~0.755 (inferido de +14.2 pp) | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo clasifica prompts; no produce respuestas ni ejecuta tareas.
- El umbral de calibración (~0,29) está ajustado a una referencia de presupuesto del 50 % de modelo strong; en producción debe recalibrarse según el coste real de los modelos enrutados.
- Los resultados OOD se reportan sobre suites propias y públicas concretas; el rendimiento en dominios muy distintos (código especializado, prompts muy largos más allá de 2.048 tokens) no está garantizado.
- La ventana efectiva de entrenamiento es de 2.048 tokens; aunque el RoPE nativo llegue a 8.192, no hay evidencia de rendimiento más allá de 2.048.
- Riesgo de sesgo por los datasets de origen (Arena, RouteLLM, RouterBench): pueden sobrerrepresentar ciertos estilos de prompt y dominios.
- Dependencia de versiones: `transformers>=4.48,<5`; conflicto potencial con versiones antiguas de `routellm`.
- En PyTorch 2.4.x + CUDA con lotes >512 tokens con padding, se recomienda `attn_implementation="eager"`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados.
- No se han publicado análisis detallados de calibración por idioma ni de robustez frente a prompts adversarios.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Corpus de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Modelo tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Modelo base: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Paper citado: arXiv:2605.18859
- Modelo comparable NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
