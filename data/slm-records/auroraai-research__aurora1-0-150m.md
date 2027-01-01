# SLM-Records/AuroraAI-Research__Aurora1.0-150M

## Resumen

Aurora1.0-150M es un modelo de lenguaje de tipo decoder-only de 149,3 millones de parámetros, publicado por SLM-Records bajo el identificador SLM-Records/AuroraAI-Research__Aurora1.0-150M. Está diseñado para generación de texto en inglés y se distribuye con licencia Apache 2.0 en formato safetensors con código de arquitectura personalizado (`custom_code`).

El modelo emplea una arquitectura transformer relativamente convencional en cuanto a bloques (30 capas idénticas, hidden size 640), pero con decisiones de diseño modernas para su escala: atención GQA con ratio 2:1, RoPE, QK-Norm, SwiGLU y embeddings factorizados y atados con rango 384. Su ventana de contexto es de 1.024 tokens, propia de un modelo pequeño orientado a experimentación y a cargas muy ligeras.

Es relevante como ejemplo de entrenamiento reproducible de un SLM (small language model) desde cero: el autor documenta 7.000 millones de tokens de preentrenamiento sobre `HuggingFaceTB/smollm-corpus`, optimizadores Muon y AdamW, y 11 horas de cómputo en una RTX Pro 6000. El modelo tiene 0 descargas y 0 likes en el momento de la consulta y no cuenta con benchmarks comparativos frente a modelos de su categoría más allá de los publicados en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (código personalizado, `custom_code`), atención GQA 2:1, RoPE (θ=10000), QK-Norm, SwiGLU |
| Parametros totales | 149.268.352 (≈150M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (no documentados en la información proporcionada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código de arquitectura `custom_code`) |

Otros datos técnicos documentados en la model card:

| Parametro | Valor |
|---|---|
| Numero de capas | 30 capas Transformer identicas |
| Hidden size | 640 |
| Intermediate size | 1.728 |
| Cabezas de atencion | 10 query heads y 5 key/value heads |
| Dimension por cabeza | 64 |
| Vocabulario | 32.768 tokens |
| Embeddings | Factorizados y atados, rango 384 |
| Dataset de entrenamiento | `HuggingFaceTB/smollm-corpus` |
| Tokens de preentrenamiento | 7.000 millones |
| Optimizadores | Muon y AdamW |
| Computo de entrenamiento | 11 horas en RTX Pro 6000 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

Aurora1.0-150M es un transformer decoder-only de 30 capas idénticas con hidden size 640 y capa feed-forward de tamaño intermedio 1.728 con activación SwiGLU. La atención utiliza Grouped-Query Attention con 10 cabezas de query y 5 de key/value (ratio 2:1), dimensión por cabeza de 64 y codificación posicional rotatoria RoPE con θ=10000. Incorpora QK-Norm tras las proyecciones de query y key, una técnica habitual para estabilizar el entrenamiento en modelos pequeños. Los embeddings están factorizados (rango 384) y atados con la matriz de salida, lo que reduce el número de parámetros dedicados al vocabulario de 32.768 tokens.

El entrenamiento se ha realizado sobre 7.000 millones de tokens del corpus `HuggingFaceTB/smollm-corpus`, empleando una combinación de Muon y AdamW como optimizadores, con un coste computacional documentado de 11 horas en una RTX Pro 6000. La model card no detalla composición exacta del dataset, mezcla de datos, número de épocas, ni si hubo fases de ajuste fino con instrucciones, RLHF o DPO; tampoco documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés, con ventana de contexto limitada a 1.024 tokens.
- Capacidad básica de razonamiento y respuesta a preguntas, con resultados modestos en benchmarks (ver sección de rendimiento).
- Aritmética simple y tareas de sentido común en nivel propio de un modelo de 150M de parámetros.
- No hay documentación de soporte de tool calling ni function calling.
- No hay documentación de capacidades de agente ni de razonamiento multi-paso estructurado.
- Multilingüe limitado: la model card declara únicamente inglés (`language: en`).
- No se documentan capacidades especiales como modo de razonamiento con etiquetas think, visión, audio o búsqueda web.
- Capacidad de ejecución local muy ligera: el repositorio ocupa 0,3 GB, lo que permite cargarlo en entornos de bajos recursos.

## Casos de uso

- Autocompletado de texto en inglés en aplicaciones de escritorio: el modelo puede completar frases cortas y párrafos breves gracias a sus 1.024 tokens de contexto y su reducido tamaño de 0,3 GB, adecuado para ejecutarse en CPU o en GPU de gama baja.
- Prototipado de pipelines de generación de texto con código personalizado: al distribuirse con `custom_code`, resulta útil como base para experimentar con arquitecturas GQA+RoPE+QK-Norm en docencia o investigación de SLMs.
- Evaluación y benchmarking de infraestructura de inferencia: un modelo de 150M permite probar vLLM, llama.cpp o frameworks propios con baja latencia y con requisitos mínimos de GPU.
- Generación de texto en entornos con restricciones de memoria: el peso del repositorio (0,3 GB) y el número de parámetros permiten desplegarlo en Raspberry Pi o portátiles sin GPU dedicada, siempre que la aplicación tolere la calidad propia de un modelo de 150M.
- Filtrado o clasificación ligera de texto en inglés mediante generación condicionada (por ejemplo, producir etiquetas cortas o resúmenes mínimos) en ventanas de contexto muy pequeñas.
- Base para ajuste fino (fine-tuning) supervisado en tareas específicas de inglés con pocos recursos: el tamaño del modelo facilita iteraciones rápidas de entrenamiento en una GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot, según la notación `none`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| PIQA | acc / acc_norm | 0,6273 / 0,6224 |
| HellaSwag | acc / acc_norm | 0,2922 / 0,3220 |
| ARC Easy | acc / acc_norm | 0,4987 / 0,4491 |
| ARC Challenge | acc / acc_norm | 0,2099 / 0,2500 |
| Arithmark 3.0 | acc / acc_norm | 0,3390 / 0,3390 |
| OpenSLM-Leaderboard Index | índice agregado | 15,09 |

La model card afirma que el modelo "iguala o supera ligeramente a GPT-2 Small en la mayoría de benchmarks". No se han publicado resultados comparativos adicionales frente a otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32/BF16: aproximadamente 0,6 GB de pesos (149,3M parámetros) más overhead de activación y KV-cache, muy bajo dado el contexto de 1.024 tokens.
- VRAM estimada con cuantización de 8 bits (si se aplica): en torno a 0,15-0,3 GB de pesos; con 4 bits, por debajo de 0,1 GB. No obstante, la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna, incluida RTX 3060/4090, A100, H100. El modelo está pensado para ejecutarse en tarjetas de consumo e incluso en CPU.
- Cabe ampliamente en GPU de consumo: desde GTX 1060 6 GB o inferiores; también en CPU con `custom_code` cargado desde PyTorch.
- Opciones de despliegue: el autor proporciona un script `inference.py` con argumentos `--Prompt`, `--temperature` y `--max_new_tokens`. No se documenta compatibilidad con vLLM, TGI, Ollama o llama.cpp; al ser `custom_code` en safetensors, la conversión a GGUF requeriría trabajo adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aurora1.0-150M | ≈150M | 1.024 | Apache 2.0 | Hugging Face, `custom_code` | 7B tokens de entrenamiento; índice OpenSLM 15,09; 0 descargas |
| GPT-2 Small | 124M | 1.024 | MIT | Muy extendido | Referencia histórica citada por la model card; amplia tooling y cuantizaciones oficiales |
| SmolLM-135M (HuggingFaceTB) | ≈135M | 2.048 | Apache 2.0 | Hugging Face, transformers oficial | Entrenado sobre corpus más amplio; no disponible el dato de tokens exactos en esta ficha |

Las comparativas anteriores deben tomarse con cautela: no se dispone de resultados normalizados del modelo frente a SmolLM-135M ni frente a GPT-2 Small más allá de la afirmación cualitativa de la model card.

## Limitaciones y advertencias

- Tamaño reducido (≈150M parámetros): capacidad limitada para razonamiento complejo, matemáticas y coherencia en textos largos. Los resultados en ARC Challenge (0,21-0,25) y HellaSwag (0,29-0,32) reflejan rendimiento propio de un modelo muy pequeño.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés: no hay soporte multilingüe documentado, lo que limita su uso en contextos en castellano sin un ajuste específico.
- Riesgo alto de alucinación, esperable en modelos de esta escala entrenados con 7.000 millones de tokens.
- Sesgos del corpus `HuggingFaceTB/smollm-corpus`: posible reproducción de sesgos propios de datos web en inglés, no evaluados en la model card.
- Uso de `custom_code`: la carga requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del repositorio; conviene auditar antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero no existe garantía del autor sobre calidad, seguridad ni idoneidad para producción.
- Repositorio sin descargas ni validación de la comunidad en el momento de la consulta: recomienda precaución en entornos productivos.
- No hay documentación sobre cuantizaciones oficiales ni sobre compatibilidad con runtimes estándar (vLLM, llama.cpp), lo que aumenta el coste de integración.
- No se han documentado fases de alineación (RLHF/DPO); el modelo no está preparado para instrucciones ni para uso como asistente conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/AuroraAI-Research__Aurora1.0-150M
- Repositorio referenciado en la model card (autor original): https://huggingface.co/AuroraAI-Research/Aurora1.0-150M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Imagen referenciada en la model card: https://huggingface.co/AuroraAI-Research/Aurora1.0-150M/resolve/main/IMG_20260911_161705.png
- OpenSLM-Leaderboard (referenciado en la model card; enlace no disponible)
- Script de inferencia (`inference.py`): incluido en el repositorio, enlace directo no disponible en la información proporcionada
