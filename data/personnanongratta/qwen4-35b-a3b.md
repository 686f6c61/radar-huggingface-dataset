# personnanongratta/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario personnanongratta en Hugging Face, que reproduce la arquitectura de la familia Qwen4 de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio ocupa 113,7 GB y los pesos en safetensors suman 56.823.261.843 parametros.

La relevancia del modelo reside en su arquitectura hibrida: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas profesionales sostenidas, con un pipeline declarado de image-text-to-text que anade un codificador visual.

No obstante, la ficha debe leerse con cautela: el repositorio no presenta descargas ni valoraciones, no declara idiomas soportados y no incluye resultados de benchmarks en formato textual (solo una imagen externa alojada en un CDN de Alibaba). La model card referencia servicios y productos de Qwen que no pueden verificarse desde los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE y embeddings n-gram |
| Parametros totales | 35B en el LM + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 en safetensors) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un diseno causal con codificador visual. El tronco consta de 40 capas organizadas en un patron repetido de 10 bloques: tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, cada una acompanada de su capa MoE. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de consulta, 1 compartida de clave, dimension 128) con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048 y el vocabulario de salida es 248320 (con padding). Se anaden embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de computo ni memoria de acelerador, y un modulo MTP de una capa entrenado con multiples pasos para acelerar la generacion. El bloque de residual con compuerta tiene 4 ramas y rango de cuello de botella 256.

La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La actualizacion del 7 de diciembre de 2026 afecta solo al modulo MTP (velocidad de generacion), sin cambios en los pesos principales.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con modos de esfuerzo de razonamiento diferenciados segun la model card.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con soporte para tareas de graficos y documentos visuales.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas multi-paso y ejecucion sostenida de tareas profesionales.
- Soporte de tool calling y function calling implicito en el diseno para agentes.
- Ventana de contexto de 1.048.576 tokens, adecuada para repositorios completos o historiales largos.
- Modulo MTP para decodificacion especulativa y generacion mas rapida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo sobre repositorios completos: la ventana de 1M tokens permite cargar un arbol de proyecto entero y razonar sobre dependencias sin troceado, mientras los 3B activos mantienen el coste por token bajo.
- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz, con soporte de imagenes para comparar capturas de pantalla con el resultado esperado.
- Automatizacion de flujos de trabajo profesionales: tareas de knowledge work de varios pasos (informes, analisis de documentos, extraccion estructurada) aprovechando el modo agente y el contexto largo.
- Atencion al cliente multi-turno: conversaciones extensas con historial completo dentro de la ventana, sin perdida de contexto entre sesiones.
- Analisis de documentacion tecnica y graficos: el codificador visual permite interpretar diagramas, tablas e imagenes junto al texto asociado.
- Modelado 3D y prototipado de videojuegos: generacion de scripts y assets descritos en texto, con iteracion sobre capturas del resultado.
- Procesamiento por lotes de alta concurrencia: al activar solo 3B parametros por token, el coste de inferencia es bajo en comparacion con modelos densos de 35B, lo que lo hace apto para servir muchas peticiones en vLLM o SGLang.

## Benchmarks y rendimiento

La model card incluye una imagen externa con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados de benchmarks verificables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los pesos en safetensors ocupan 113,7 GB en precision original; en cuantizacion de 8 bits rondaria los 57 GB y en 4 bits unos 28-30 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, se requeririan aceleradores con al menos 80 GB (A100, H100) para pesos sin cuantizar, o configuraciones multi-GPU.
- Viabilidad en GPU de consumo: no confirmada. Con cuantizacion agresiva podria caber en RTX 4090 (24 GB) o RTX 5090, pero el autor no lo documenta.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput: no disponibles. La arquitectura con atencion lineal y MTP sugiere mejoras en secuencias largas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-Max | no disponible | no disponible | no disponible | Referenciado en blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referenciado en model card |
| Alternativas densas de ~30-35B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La informacion proporcionada solo menciona Qwen4-Max y Qwen3.8-Flash-Next como referencias de la familia, sin especificaciones detalladas.

## Limitaciones y advertencias

- El repositorio no registra descargas ni valoraciones, lo que impide validar la calidad o integridad de los pesos publicados.
- No se declaran idiomas soportados; el rendimiento en castellano no esta documentado.
- No hay resultados de benchmarks en formato verificable; la unica referencia es una imagen externa sin cifras textuales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de evaluaciones publicas.
- Sesgos conocidos: no documentados por el autor.
- La licencia apache-2.0 permite uso comercial, pero el autor no aclara la procedencia de los datos de entrenamiento ni posibles restricciones adicionales.
- El modelo se presenta como reproduccion de la arquitectura Qwen4; la relacion con Alibaba y la validez de las referencias a Qwen Cloud no pueden confirmarse desde los datos disponibles.
- La ventana de 1M tokens puede degradar la calidad en los extremos del contexto si no se gestiona adecuadamente el presupuesto de atencion dispersa (2048 tokens).
- El modulo MTP se actualizo el 7 de diciembre de 2026; versiones anteriores pueden presentar velocidades de generacion distintas.

## Enlaces

- Hugging Face: https://huggingface.co/personnanongratta/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
