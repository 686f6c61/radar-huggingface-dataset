# sraivante/LMLM_11M

## Resumen

LMLM_11M es un modelo de lenguaje denso de 11 millones de parámetros entrenado desde cero por el autor independiente sraivante. Se trata de un GPT de arquitectura transformer clásica (8 capas, anchura 256, 4 cabezas de atención, feed-forward de 1152) con RoPE y RMSNorm, implementado en PyTorch puro sin depender de la librería `transformers`. Forma parte de una familia de modelos pequeños del mismo autor, junto con LMLM_97M_1 y LMLM_97M_2, y sirve como punto de comparación a pequeña escala para estudiar el efecto del tamaño en el entrenamiento.

El modelo se entrenó sobre el mismo corpus en inglés de 8.020 millones de tokens que LMLM_97M_1 (combinación de FineWeb-Edu, TinyStories, SODA y Wikipedia), con el mismo entrenador y tokenizador que LMLM_97M_2. La única variable que cambia respecto a la familia de 97M es el tamaño: 8 capas de anchura 256 frente a 12 capas de anchura 768. El entrenamiento completo se realizó en una única GPU NVIDIA L4 en 9,5 horas, lo que lo convierte en un caso de estudio reproducible y de bajo coste.

Es relevante ahora porque documenta con rigor el régimen de "sobreentrenamiento" extremo (unos 730 tokens por parámetro, muy por encima de los ~20 tokens por parámetro considerados óptimos en cuanto a cómputo) y porque publica resultados medidos con un scorer propio sobre los 10.042 ítems de validación de HellaSwag. No es un modelo destinado a producción: es una herramienta de investigación y aprendizaje sobre escalado, con capacidades limitadas y sin ajuste conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GPT), con RoPE y RMSNorm |
| Parametros totales | 11.014.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32, 44 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, código propio; no usa `transformers`) |

Detalles adicionales de arquitectura: 8 capas, anchura 256, 4 cabezas de atención, feed-forward de 1152, tokenizador byte-level BPE con vocabulario de 16.384. Los embeddings están atados (tied) y suponen 4.194.304 parámetros, el 38% del total.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de tipo GPT con atención multi-cabeza estándar, codificación posicional rotatoria (RoPE) y normalización RMSNorm. La implementación es en PyTorch puro con código propio incluido en el repositorio; no depende de `transformers`, lo que facilita inspeccionar cada componente. La configuración es idéntica a la de la familia LMLM_97M salvo por la profundidad y la anchura: 8 capas de 256 en lugar de 12 de 768.

El entrenamiento se realizó sobre 8.020 millones de tokens en una sola pasada, con la misma mezcla de datos que LMLM_97M_1: FineWeb-Edu (89,5% del corpus), TinyStories (6,8%), SODA y Wikipedia. Se ejecutó en una única NVIDIA L4 durante 9,5 horas. No se menciona RLHF ni DPO; es un modelo base sin ajuste de instrucciones ni de chat. La relación de tokens por parámetro (~730) sitúa al modelo muy por encima del régimen compute-optimal, y la pérdida de validación seguía bajando al final del entrenamiento (de 2,542 a 2,529 en la última época), aunque de forma lenta: según el autor, más texto aportaría poco y más parámetros aportarían mucho más.

## Capacidades

- Generación de texto en inglés: continuación de texto coherente a nivel de frases simples y relatos cortos.
- Razonamiento básico de sentido común: capacidad limitada, ligeramente por encima del azar en HellaSwag.
- Escritura de historias simples: influido por la presencia de TinyStories en el corpus, produce relatos cortos fluidos.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: solo inglés.
- Sin visión, audio ni modo de razonamiento (thinking).
- Sin ajuste conversacional: es un modelo base, no responde a instrucciones.

## Casos de uso

- Investigación sobre escalado: punto de medida a 11M parámetros para comparar curvas de pérdida y rendimiento frente a modelos de 97M entrenados con el mismo corpus, tokenizador y entrenador.
- Reproducción de experimentos de entrenamiento: el coste de 9,5 horas en una L4 permite repetir el entrenamiento completo y validar cambios en el pipeline con bajo presupuesto.
- Docencia y aprendizaje: código PyTorch propio y sin dependencia de `transformers`, ideal para estudiar la implementación de RoPE, RMSNorm y atención desde cero.
- Generación de texto creativo muy simple: relatos cortos y continuaciones de texto en inglés donde la coherencia local importa más que la factualidad.
- Pruebas de infraestructura de inferencia: modelo de 44 MB en fp32 que sirve para validar pipelines de despliegue, tokenización y evaluación antes de escalar a modelos mayores.
- Evaluación comparativa de tokenizadores: al compartir tokenizador con la familia LMLM_97M, permite aislar el efecto del tamaño del modelo en métricas como HellaSwag.
- Generación de datos sintéticos a pequeña escala para tareas de formato o plantillas en inglés, siempre con revisión humana por el riesgo de errores factuales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con su propio scorer `hellaswag_eval.py` sobre los 10.042 ítems de validación de HellaSwag:

| Modelo | Parámetros | Texto de entrenamiento | acc | acc_norm |
|---|---|---|---|---|
| Azar | - | - | 25,00% | 25,00% |
| LMLM_11M (este modelo) | 11,0M | 8,02B tokens, una pasada | 26,55% | 26,06% |
| LMLM_97M_1 base | 97,6M | 8,23B tokens, una pasada (mismo corpus) | 29,32% | 31,46% |
| LMLM_97M_2 | 97,5M | fase 1 + 14,2B posiciones, 9 dominios | 29,97% | 31,94% |

Desglose por origen de la pregunta:

| Modelo | ActivityNet (3.243 ítems) acc_norm | WikiHow (6.799 ítems) acc_norm |
|---|---|---|
| Azar | 25,00% | 25,00% |
| LMLM_11M | 32,35% | 23,06% |
| LMLM_97M_1 base | 35,00% | 29,77% |
| LMLM_97M_2 | 35,34% | 30,31% |

Pérdida de validación global: 2,529; precisión de siguiente token: 49,1% (conjunto de validación de 5 dominios). El error estándar de una puntuación HellaSwag es de aproximadamente 0,44 puntos.

Números publicados por otros modelos pequeños (citados de la card de LMLM_97M_1, con scorers distintos, por lo que son orientativos):

| Modelo | Parámetros | Texto de entrenamiento | HellaSwag (acc_norm) |
|---|---|---|---|
| GPT-2 small | 124M | ~10B tokens | ~29-30% |
| Pythia-160M | 160M | 300B tokens | ~30% |
| MobileLLM-125M | 125M | 1T tokens | ~39% |
| SmolLM2-135M | 135M | ~2T tokens | ~42-43% |

## Requisitos de hardware

- VRAM para inferencia: mínima. Los pesos en fp32 ocupan 44 MB; la inferencia cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el propio entrenamiento se hizo en una NVIDIA L4.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU para uso interactivo.
- Opciones de despliegue: el modelo no usa `transformers`, por lo que requiere el código propio incluido en el repositorio. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI; la conversión a GGUF no está documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag (acc_norm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_11M | 11,0M | 1.024 | 26,06% (scorer propio) | Apache 2.0 | Hugging Face |
| LMLM_97M_1 base | 97,6M | 1.024 | 31,46% (scorer propio) | No disponible | Hugging Face |
| GPT-2 small | 124M | 1.024 | ~29-30% (scorer distinto) | MIT (según publicación original) | Hugging Face |
| SmolLM2-135M | 135M | 8.192 (según su card) | ~42-43% (scorer distinto) | Apache 2.0 | Hugging Face |

La comparación más limpia es con LMLM_97M_1 base: mismo corpus, mismo tokenizador y misma cantidad de texto, con 5,4 puntos de diferencia en acc_norm (unas 12 veces el error estándar). Frente a GPT-2 small y SmolLM2-135M, las cifras no son directamente comparables porque los scorers difieren y el volumen de entrenamiento es mucho mayor en esos modelos.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para chat ni instrucciones: no sigue órdenes ni mantiene conversaciones.
- Solo inglés; no hay soporte multilingüe.
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Alto riesgo de alucinación factual: el propio autor indica que "escribe historias simples fluidas pero se equivoca en los hechos".
- Rendimiento en HellaSwag apenas por encima del azar (+1,1 puntos), y por debajo del azar en los ítems de WikiHow (23,06% frente a 25%).
- Sesgos: no documentados en la información disponible; al entrenarse sobre FineWeb-Edu, TinyStories, SODA y Wikipedia, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero las capacidades reales del modelo hacen inviable su uso en producción más allá de experimentación.
- La dependencia de código propio (sin `transformers`) complica la integración en ecosistemas estándar y la conversión a otros formatos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11M
- Modelo relacionado LMLM_97M_1: https://huggingface.co/sraivante/LMLM_97M_1
- Modelo relacionado LMLM_97M_2: https://huggingface.co/sraivante/LMLM_97M_2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Benchmark HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
