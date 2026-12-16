# Ronin48LLC/Lamarck-Qwen3.8-27B-Heretic-abliterated-v3

## Resumen

Lamarck-Qwen3.8-27B-Heretic-abliterated-v3 es un adaptador LoRA (PEFT) publicado por Ronin48LLC sobre el modelo base 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored, una variante "abliterated" y sin censura de la familia Qwen3.8 de 27.000 millones de parametros. El adaptador se genero en una ejecucion de prueba ("V3 smoke run") sobre tres GPU V100 con la base cuantizada en 4 bits NF4 y computo en fp16, y corresponde al checkpoint-600 de la ejecucion full-smoke.

El adaptador tiene rango 32 y alpha 64, no modifica los pesos del modelo base y esta etiquetado como entrenamiento de continuacion (continued-pretraining) con LoRA/QLoRA. Es especifico de la base Heretic: no debe cargarse sobre la variante Huihui ni sobre el Qwen/Qwen3.8-27B original. Su relevancia es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, orientado a experimentos de ajuste sobre modelos sin censura, no a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.8 de 27B; rango 32, alpha 64 |
| Parametros totales | No disponible para el adaptador; el modelo base es de 27.000 millones de parametros |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado con base en 4-bit NF4 y computo fp16; no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, 933.959.152 bytes); libreria peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 montado sobre un transformer Qwen3.8 de 27B en su variante Heretic-Abliterated-Uncensored. El entrenamiento se realizo como continued-pretraining con QLoRA: la base se cargo en 4 bits NF4 con computo en fp16, repartida en tres GPU V100. El adaptador publicado es el checkpoint-600 de la ejecucion full-smoke y no altera los pesos originales del modelo base.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor advierte explicitamente que este adaptador no es el mismo experimento que la version v2, que se entreno sobre la base abliterated de Huihui y publico el checkpoint-1000.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3.8 de 27B.
- Razonamiento y resolucion de problemas, evaluado con un conjunto de sondas de razonamiento novedoso (novel reasoning, juez hy4).
- Conocimiento en ciberseguridad y seguridad informatica, medido con CyberMetric y subconjuntos de MMLU de seguridad.
- Razonamiento matematico y aritmetico, evaluado con GSM8K y subconjuntos de MATH.
- Capacidad de seguir instrucciones y responder en dominios tecnicos, heredada del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el juez hy4 se ejecuto con "thinking disabled", lo que sugiere que la base podria disponer de un modo de razonamiento, aunque no se documenta.

## Casos de uso

- Investigacion sobre alineacion y censura: el adaptador permite estudiar como el continued-pretraining sobre una base abliterated afecta al comportamiento del modelo en dominios sensibles, comparando con la base sin adaptar.
- Evaluacion de seguridad ofensiva y defensiva en ciberseguridad: con resultados de 0.882 en CyberMetric y 0.770 en MMLU computer security, puede usarse como banco de pruebas para analisis de vulnerabilidades y formacion en seguridad, siempre con verificacion humana.
- Experimentos de razonamiento matematico: los resultados en GSM8K (0.2904) y MATH (0.152) permiten usarlo como linea base para estudiar el efecto del ajuste LoRA en tareas aritmeticas.
- Analisis de razonamiento novedoso: el conjunto de sondas independientes del profesor (novel reasoning, 0.422) sirve para medir generalizacion fuera de distribucion en tareas de razonamiento.
- Estudio de memorizacion frente a generalizacion: el autor senala que algunos conjuntos publicos de seguridad solapan con el corpus de entrenamiento, por lo que el adaptador es util para investigar memorizacion en modelos ajustados.
- Prototipado de asistentes tecnicos sin censura en entornos controlados: para generar documentacion tecnica o analisis de seguridad en un sandbox, con revision obligatoria de las salidas.
- Reproduccion de experimentos de QLoRA en hardware limitado: el entrenamiento se hizo en tres V100 con base en 4 bits NF4, lo que documenta una receta replicable para ajustar modelos de 27B con recursos moderados.

## Benchmarks y rendimiento

Resultados medidos con la suite de evaluacion congelada, repartida en tres V100. El fichero completo es benchmark_summary.json.

| Benchmark | Resultado | n |
|---|---:|---:|
| Novel reasoning, juez hy4 | 0.422 | 500 |
| CyberMetric | 0.882 | 500 |
| MMLU computer security | 0.770 | 100 |
| MMLU security studies | 0.3796 | 245 |
| Time holdout, post | 0.5629 | 169 |
| Time holdout, pre | 0.4454 | 180 |
| GSM8K | 0.2904 | 1319 |
| MATH subset500 | 0.152 | 500 |
| MATH clean428 | 0.1378 | 428 |

SecQA-v2 (n=100) se excluyo de las afirmaciones puntuadas por estar confundido por memorizacion. El autor advierte de que no se incluyo una ejecucion sin adaptador de esta misma base Heretic, por lo que los resultados son mediciones absolutas del adaptador mas la base, no una mejora medida respecto a la base sin adaptar. Algunos conjuntos publicos de seguridad fuera de distribucion solapan con el corpus de entrenamiento y deben leerse como medidas de distribucion interna o memorizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 27B en fp16 requiere aproximadamente 54 GB solo para pesos, y en 4 bits NF4 alrededor de 14-16 GB mas el overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en tres V100; para inferencia del modelo base de 27B se necesitan GPU de 80 GB (A100, H100) en fp16 o configuraciones multi-GPU.
- Cabe en GPU consumer: en cuantizacion 4 bits puede caber en una RTX 4090 (24 GB) con contexto reducido; el adaptador en si ocupa menos de 1 GB y se suma a la base.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre la base), vLLM y llama.cpp/Ollama si se fusiona el adaptador con la base y se convierte a GGUF; no se documentan configuraciones especificas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lamarck-Qwen3.8-27B-Heretic-abliterated-v3 | Adaptador LoRA sobre base 27B | No disponible | GSM8K 0.2904, MATH 0.152, CyberMetric 0.882 | No disponible | Hugging Face, 0 descargas |
| Lamarck-Qwen3.8-27B-abliterated-v2 | Adaptador LoRA sobre base Huihui 27B | No disponible | No disponible | No disponible | Hugging Face |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored | 27B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Hugging Face (modelo original) |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada. El adaptador v3 es especifico de la base Heretic y no es intercambiable con v2 ni con el Qwen3.8-27B original.

## Limitaciones y advertencias

- Es un adaptador de investigacion: el autor indica explicitamente que se verifiquen las salidas y que no hay garantia de idoneidad para ningun proposito concreto.
- Especificidad de base: debe cargarse sobre 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored; cargarlo sobre la variante Huihui o sobre Qwen/Qwen3.8-27B produce resultados invalidos.
- Sin medicion de mejora: no hay ejecucion sin adaptador de la misma base Heretic, por lo que no se puede afirmar que el adaptador mejore a la base.
- Contaminacion y memorizacion: algunos conjuntos publicos de seguridad solapan con el corpus de entrenamiento; SecQA-v2 se excluyo por estar confundido por memorizacion.
- Rendimiento matematico bajo: GSM8K 0.2904 y MATH 0.152, muy por debajo de lo esperable en un modelo de 27B, lo que desaconseja su uso en tareas aritmeticas sin verificacion.
- Modelo base "abliterated" y "uncensored": la remocion de mecanismos de rechazo incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros y supervision en cualquier uso real.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; el modelo base y el adaptador carecen de licencia documentada en la informacion proporcionada.
- Idiomas no disponibles: no se documenta el soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de este tipo.
- Cero descargas y cero likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-Heretic-abliterated-v3
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored
- Version v2 del adaptador: https://huggingface.co/Ronin48LLC/Lamarck-Qwen3.8-27B-abliterated-v2
- Modelo original de la familia: https://huggingface.co/Qwen/Qwen3.8-27B
