# vmombo/Hodologic-Qwen3.5-9B-heretic

## Resumen

Hodologic-Qwen3.5-9B-heretic es una version modificada del modelo Qwen3.5-9B de Qwen, publicada por vmombo en colaboracion con Hodologic. La modificacion consiste en una ablacion de rango arbitrario (Arbitrary-Rank Ablation) aplicada con la herramienta Heretic 2.1.0, cuyo objetivo es reducir la tasa de rechazos (refusals) del modelo original, sin reentrenar desde cero. El resultado es un modelo de 9.409.813.744 parametros con pesos completos en safetensors y una pipeline declarada como image-text-to-text.

El modelo se presenta como una variante "decensored" o "abliterated", es decir, con los mecanismos de rechazo atenuados mediante intervencion sobre los pesos de las capas 10 a 32. Segun la model card, la tasa de rechazo sobre 100 peticiones del conjunto `mlabonne/harmful_behaviors` pasa de 100 en el original a 25 en esta version, con una divergencia KL de 0,0154 sobre `mlabonne/harmless_alpaca`. Es relevante para desarrolladores e investigadores que necesitan evaluar el impacto de la ablacion de rechazos en modelos Qwen de 9B y su coste en fidelidad respecto al modelo base.

La licencia es Apache 2.0, heredada del modelo original, y los idiomas declarados son frances e ingles. La informacion disponible es limitada: no se publican benchmarks generales ni datos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en precision completa; existe version GGUF en `vmombo/Hodologic-Qwen3.5-9B-heretic-GGUF` |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9.409.813.744 parametros. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, tipo de atencion ni composicion del dataset de entrenamiento original en la informacion proporcionada.

La modificacion aplicada no es un finetune clasico con datos nuevos, sino una ablacion de rango arbitrario ejecutada con Heretic 2.1.0. La model card documenta los hiperparametros de la pasada 16 sobre 100, con semilla 2026: `start_layer_index` 10, `end_layer_index` 32, `preserve_good_behavior_weight` 0,7160, `steer_bad_behavior_weight` 0,0002, `overcorrect_relative_weight` 0,7808 y `neighbor_count` 15. El objetivo de la optimizacion es reducir los rechazos manteniendo el comportamiento en peticiones benignas, medido mediante divergencia KL sobre `mlabonne/harmless_alpaca`.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Procesamiento de imagen y texto (pipeline declarada `image-text-to-text`), aunque la model card indica que la lectura de imagenes no fue probada tras la modificacion.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-9B, sin evaluacion especifica en esta version.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a frances e ingles segun los metadatos.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Reduccion de rechazos: la tasa de rechazo sobre `mlabonne/harmful_behaviors` baja de 100 a 25 sobre 100 peticiones.

## Casos de uso

- Evaluacion de tecnicas de ablacion de rechazos: investigadores que comparan el efecto de Heretic 2.1.0 frente al Qwen3.5-9B original pueden usar este modelo como referencia reproducible con los hiperparametros documentados.
- Investigacion sobre seguridad y alineamiento: analizar la relacion entre reduccion de rechazos y divergencia KL (0,0154 sobre `mlabonne/harmless_alpaca`) para estudiar el coste de la ablacion.
- Generacion de texto en frances e ingles en entornos controlados: el modelo mantiene el soporte de ambos idiomas del base y puede usarse en tareas conversacionales internas donde se acepte el riesgo de contenido sin moderacion.
- Procesamiento imagen-texto experimental: la pipeline `image-text-to-text` permite probar tareas multimodales, aunque la model card advierte que la lectura de imagenes no se verifico tras la modificacion.
- Despliegue local con Ollama: la version GGUF publicada en `vmombo/Hodologic-Qwen3.5-9B-heretic-GGUF` facilita la ejecucion en equipos con GPU de consumo.
- Estudio de robustez de filtros: comparar las respuestas del modelo frente al original en conjuntos como `mlabonne/harmful_behaviors` para calibrar clasificadores de seguridad.
- Base para experimentos de ajuste posterior: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para finetunes en frances o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales en la informacion disponible. La model card indica explicitamente que ningun benchmark general fue medido sobre esta version. Los unicos datos disponibles son las medidas durante la optimizacion:

| Medida | Este modelo | Original |
|---|---|---|
| Rechazos sobre 100 peticiones de `mlabonne/harmful_behaviors` | 25 | 100 |
| Divergencia KL sobre 100 peticiones de `mlabonne/harmless_alpaca` | 0,0154 | 0 |

Advertencia de la model card: los rechazos se cuentan por palabras clave, lo que resulta aproximado, y el conjunto de prueba esta en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (safetensors, ~18,8 GB de repo): aproximadamente 19-20 GB solo para pesos, mas memoria para el contexto y el procesamiento de imagenes; se recomienda GPU con 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo con 24 GB (RTX 3090, RTX 4090) para cuantizaciones reducidas.
- Cabe en GPU de consumo: si, mediante la version GGUF cuantizada (Q4/Q5/Q8) publicada en `vmombo/Hodologic-Qwen3.5-9B-heretic-GGUF`, en GPUs de 8-16 GB segun cuantizacion.
- Opciones de despliegue: transformers (formato safetensors), Ollama y llama.cpp mediante la version GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (harmful_behaviors) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hodologic-Qwen3.5-9B-heretic | 9.409.813.744 | no disponible | 25/100 | Apache 2.0 | safetensors + GGUF |
| Qwen/Qwen3.5-9B (base) | 9.409.813.744 | no disponible | 100/100 | Apache 2.0 | safetensors |
| Hodologic-Qwen3.5-9B-heretic-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | GGUF (Ollama) |

No se dispone de datos de benchmarks ni de contexto para comparar con otras alternativas de la misma categoria. La unica comparativa cuantitativa documentada es la reduccion de rechazos frente al modelo base.

## Limitaciones y advertencias

- El modelo sigue rechazando una parte de las peticiones (25 de 100 en la medicion documentada).
- Puede inventar hechos o comandos: la model card recomienda verificar las respuestas.
- No se ha medido ningun benchmark general sobre esta version, por lo que el impacto de la ablacion en capacidades como codigo, matematicas o razonamiento es desconocido.
- La lectura de imagenes no fue probada tras la modificacion, pese a la pipeline `image-text-to-text`.
- Los guardarrailes estan reducidos: no es adecuado para un servicio publico sin moderacion; el usuario es responsable del uso y del cumplimiento legal.
- La medicion de rechazos es aproximada (conteo por palabras clave) y el conjunto de prueba esta en ingles.
- Idiomas limitados a frances e ingles segun los metadatos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-9B y se recomienda revisar los terminos del modelo base.
- La model card indica que la experiencia fue publicada por Hodologic sin vinculacion con el equipo Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/vmombo/Hodologic-Qwen3.5-9B-heretic
- Version GGUF: https://huggingface.co/vmombo/Hodologic-Qwen3.5-9B-heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Heretic: https://github.com/p-e-w/heretic
- Hodologic: https://hodologic.fr
