# silvermete0r/qwen3-0.6b-prompt-safeguard-decision-model

## Resumen

El repositorio `silvermete0r/qwen3-0.6b-prompt-safeguard-decision-model` agrupa una familia de nueve clasificadores de seguridad de prompts de profundidad reducida (desde `L28`, el backbone original sin podar, hasta `L1`, un único bloque transformer). Cada checkpoint deriva de `Qwen/Qwen3-0.6B`, con backbone transformer de dimensión oculta 1024 y 28 bloques en su versión completa, y se ha entrenado sobre `nvidia/Nemotron-Safety-Guard-Dataset-v3`.

El modelo resuelve dos tareas de forma conjunta: clasificación binaria de seguridad del prompt (riesgo `safe` frente a `unsafe`, con umbrales calibrados en validación) y etiquetado multi-etiqueta de taxonomía de daño en 23 categorías. La cabeza multi-tarea añade solo 0,79 millones de parámetros (unos 1,5 MB en BF16) sobre el backbone podado, de modo que el coste dominante es el transformer.

Su relevancia ahora es de tipo práctico: demuestra que es posible aplicar poda estructural de profundidad agresiva —hasta un 71,16 % de reducción de parámetros en `L1` y hasta 22,7× más throughput por lotes según la model card— manteniendo generalización aceptable para tareas de guardrail y moderación de contenido en producción. Se publica bajo licencia Apache 2.0, sin restricciones de uso comercial declaradas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de `Qwen/Qwen3-0.6B` con poda de profundidad estructural, más cabeza de clasificación multi-tarea (`MaskedAttentionPooling` + tronco compartido + doble cabeza) |
| Parametros totales | De 596,85M (`L28`, sin podar) a 172,11M (`L1`), en nueve variantes (`L28`, `L24`, `L20`, `L16`, `L12`, `L8`, `L4`, `L2`, `L1`) |
| Parametros activos | No aplica (no es MoE); la cabeza de clasificación añade 0,79M parámetros (aproximadamente 1,5 MB en BF16) |
| Longitud de contexto | No disponible de forma explícita; el código de pooling usa `attention_mask` sobre secuencias de prompt y la model card menciona 2048-d en la representación dual |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors BF16 y `custom_heads.pt`) |
| Idiomas soportados | en, zh, es, fr, de, ja, ko, ar, pt, ru, it, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`backbone/model.safetensors`) y PyTorch (`custom_heads.pt`) |

## Arquitectura y entrenamiento

El backbone es un `Qwen3Model` de Qwen3-0.6B (dimensión oculta 1024, 28 bloques) sobre el que se aplican dos estrategias de poda de profundidad según la profundidad objetivo. Para `L24` y `L20` se emplea poda por influencia de bloque (Block Influence, BI), que retiene el 99,30 % y el 99,32 % del Macro-F1 del modelo completo `L28` y preserva bloques tardíos de alta importancia como la capa 27. Para `L28`, `L16`, `L12`, `L8`, `L4`, `L2` y `L1` se emplea truncado superior descendente (Top-Down, TD), eliminando bloques desde el final. El repositorio están también `layer_importance_scores.json`, con el perfil de saliencia BI para `L0..L27`.

La cabeza de clasificación `Qwen3PromptGuard` concatena los estados ocultos del último token, normalizados con `RMSNorm`, con un pooling de atención enmascarada aprendido sobre todos los tokens del prompt, produciendo una representación de 2048 dimensiones. Sobre ella aplica un tronco compartido `Linear(2048 -> 384) -> GELU -> Dropout(0.15) -> LayerNorm(384)` que alimenta dos cabezas lineales: una binaria `Linear(384 -> 1)` para el riesgo global y otra `Linear(384 -> 23)` para la taxonomía multi-etiqueta. Los umbrales de decisión se calibran en validación (`tau_risk_opt_f1`, `tau_risk_fpr10`, `tau_risk_fpr05` y umbrales por categoría en `tau_categories`), lo que sugiere optimización orientada a F1 y a tasas de falsos positivos concretas (10 % y 5 %).

El entrenamiento se realiza sobre `nvidia/Nemotron-Safety-Guard-Dataset-v3`. No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO; tampoco se describen innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria de seguridad de prompts: etiqueta `safe` o `unsafe` con umbral calibrado (`tau_risk_opt_f1`).
- Etiquetado multi-etiqueta de daño en 23 categorías dentro de la taxonomía de NVIDIA Nemotron Safety Guard.
- Detección de prompts de riesgo para guardrails de entrada en pipelines de LLM.
- Cobertura multilingüe declarada en 12 idiomas: inglés, chino, español, francés, alemán, japonés, coreano, árabe, portugués, ruso, italiano e hindi.
- Familia con opciones de profundidad intercambiables para equilibrar calidad y coste de inferencia (`L28` a `L1`).
- Ajuste fino de umbrales de decisión para controlar falsos positivos a nivel de riesgo binario y por categoría.
- No se declaran capacidades de generación de texto, razonamiento abierto, código, matemáticas, visión ni tool calling: el pipeline publicado es `text-classification`.

## Casos de uso

- Filtrado de entrada en aplicaciones de chat: como clasificador previo al LLM principal, evaluar cada prompt del usuario y bloquear o redirigir los marcados como `unsafe` antes de enviarlos al modelo generativo, reduciendo el coste de inferencia al evitar el procesamiento completo de peticiones maliciosas.
- Moderación de contenido en plataformas UGC: usar la cabeza de 23 categorías para etiquetar automáticamente mensajes y alimentar colas de revisión humana priorizadas por categoría de daño.
- Guardarraíl en agentes autonomos: comprobar prompts intermedios antes de cada llamada a herramientas para evitar inyecciones de prompt o instrucciones prohibidas dentro de cadenas de razonamiento multi-paso.
- Despliegue en el borde para `L1` o `L2`: con 172,11M y 187,84M parámetros respectivamente, estos checkpoints pueden ejecutarse en GPUs de consumidor o incluso en CPU con latencias reducidas para moderación local sin conexión.
- Cumplimiento normativo en entornos regulados: los umbrales `tau_risk_fpr05` y `tau_risk_fpr10` permiten configurar un punto de operación con tasa de falsos positivos controlada, útil para auditorías de sistemas de IA.
- Investigación en técnicas de poda: el repositorio incluye el perfil de saliencia BI y nueve puntos de profundidad con métricas, lo que permite reproducir curvas de Pareto entre tamaño, latencia y Macro-F1.
- Clasificación global multilingüe: dado el soporte declarado de 12 idiomas, puede actuar como filtro común en plataformas con contenido en inglés, chino, español, árabe y otros idiomas sin desplegar modelos específicos por lengua.

## Benchmarks y rendimiento

| Modelo | Profundidad | Parametros | Reduccion | Metrica reportada |
|---|---|---|---|---|
| `L28` | 28 bloques (sin podar) | 596,85M | 0 % | Referencia (Macro-F1 base) |
| `L24` | 24 bloques (BI) | 533,93M | -10,54 % | 99,30 % del Macro-F1 de `L28` |
| `L20` | 20 bloques (BI) | 471,00M | -21,09 % | 99,32 % del Macro-F1 de `L28` |
| `L12` | 12 bloques (TD) | 345,15M | -42,17 % | No disponible de forma numerica; descrito como "Pareto sweet spot" |
| `L8` | 8 bloques (TD) | 282,23M | -52,71 % | No disponible |
| `L4` | 4 bloques (TD) | 219,30M | -63,26 % | No disponible |
| `L2` | 2 bloques (TD) | 187,84M | -68,53 % | No disponible |
| `L1` | 1 bloque (bloque 0) | 172,11M | -71,16 % | No disponible |

El repositorio declara metricas de F1, precision y recall. No se han publicado valores absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible; solo se reportan porcentajes relativos de retención de Macro-F1 para `L24` y `L20`, y el dato de hasta 22,7× de throughput por lotes para las variantes TD frente al modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en el repositorio. Como referencia de cálculo, `L28` en BF16 requiere aproximadamente 1,2 GB de pesos y `L1` aproximadamente 344 MB; con activaciones y contexto el requisito real será superior.
- GPU recomendadas: no se documentan. Por tamaño, las variantes `L8`–`L1` son aptas para GPUs de consumidor (por ejemplo RTX 3060/4060 en BF16 con margen amplio) y las variantes `L28`–`L20` caben sin problemas en RTX 4090, A10, L4 o A100/H100 si se despliegan en lotes grandes.
- Cabe en GPU de consumidor: sí, especialmente `L8`, `L4`, `L2` y `L1`; también en CPU con cuantización, aunque no se distribuyen pesos cuantizados.
- Opciones de despliegue: el código de ejemplo usa `transformers` junto con `accelerate` y `huggingface_hub`; el checkpoint requiere cargar un `custom_heads.pt` y el código Python de `Qwen3PromptGuard` que figura en la model card. No se han publicado artefactos GGUF ni soporte directo para llama.cpp, Ollama, vLLM o TGI. La etiqueta `endpoints_compatible` está presente, por lo que el backbone safetensors es compatible con la infraestructura de endpoints.
- Latencia y throughput: la model card declara hasta 22,7× más throughput por lotes para las variantes podadas por truncado TD frente a `L28`, sin cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B Prompt Safeguard (`L28`) | 596,85M | No disponible | Clasificacion de seguridad + taxonomia de 23 categorias, 12 idiomas | Apache 2.0 | Hugging Face |
| Qwen3-0.6B Prompt Safeguard (`L12`) | 345,15M | No disponible | Igual, con poda TD | Apache 2.0 | Hugging Face |
| Qwen3-0.6B Prompt Safeguard (`L1`) | 172,11M | No disponible | Igual, minima profundidad | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-0.6B` (base) | 596,85M | No disponible | Modelo generativo generalista, no especializado en seguridad | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento cuantitativos de esta familia frente a otros clasificadores de seguridad (por ejemplo, Llama Prompt Guard u otros modelos de contenido), por lo que la comparativa se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del backbone Qwen3-0.6B y del dataset `nvidia/Nemotron-Safety-Guard-Dataset-v3`; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: aunque el pipeline es `text-classification`, la salida se basa en umbrales calibrados y puede producir falsos positivos o falsos negativos en dominios distintos al de entrenamiento. La model card recalca la generalización OOD como punto a vigilar.
- La variante `L1` (un único bloque transformer) utiliza solo el bloque 0, lo que puede degradar el rendimiento en prompts largos o complejos; la documentación no cuantifica esa caída.
- No se publican métricas absolutas de precisión, recall ni F1 en la información disponible: cualquier evaluación de producción requiere medir el modelo sobre el corpus propio antes de confiar en los umbrales calibrados.
- Aunque se declaran 12 idiomas, la calidad en idiomas con menor representación en el dataset (por ejemplo, hindi o árabe) no está verificada de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del conjunto de datos `nvidia/Nemotron-Safety-Guard-Dataset-v3` para uso derivado.
- El modelo no genera texto ni tiene capacidades de tool calling o agentes por si mismo; cualquier comportamiento agentico debe implementarse en el sistema anfitrión usando las etiquetas como señal.
- La integración requiere ejecutar código Python personalizado (`custom_heads.pt` y la clase `Qwen3PromptGuard`), lo que añade superficie de mantenimiento respecto a un checkpoint estándar solo de `transformers`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/silvermete0r/qwen3-0.6b-prompt-safeguard-decision-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
- Articulo arXiv 2505.09388: https://arxiv.org/abs/2505.09388
- Articulo arXiv 2508.01710: https://arxiv.org/abs/2508.01710
- Articulo arXiv 2310.17389: https://arxiv.org/abs/2310.17389
- Articulo arXiv 2504.04377: https://arxiv.org/abs/2504.04377
