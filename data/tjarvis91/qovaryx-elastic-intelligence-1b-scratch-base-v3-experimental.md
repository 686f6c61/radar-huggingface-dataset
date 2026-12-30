# tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental

## Resumen

Qovaryx Elastic Intelligence 1B Scratch Base v3 Experimental es una arquitectura de investigación publicada por el usuario tjarvis91 (JE Horizon) en Hugging Face. Se trata de un modelo decoder-only de 1.000.457.166 parámetros con diseño modular: un foundation de razonamiento de 603 millones de parámetros, dos especialistas de tamaño desigual (269,5 M y 125,3 M), cinco conectores de rango bajo con compuerta y un router candidato. El modelo define nueve modos de ejecución que seleccionan subconjuntos fijos de componentes y aristas.

El aspecto crítico es que **los pesos son de inicialización aleatoria y el modelo no está entrenado**. La propia model card indica que no genera texto útil, que nadie ha entrenado esta arquitectura y que no se hace ninguna afirmación sobre calidad, velocidad o eficiencia. Es, por tanto, una plantilla de arquitectura vacía para investigación, no un modelo utilizable en producción. Su relevancia es exclusivamente metodológica: documenta un diseño de "anchura elástica" (participación selectiva de componentes) y "profundidad elástica" (profundidad de conexión) reproducible bit a bit desde la semilla 20261211.

La ventana de contexto posicional es de 4.096 posiciones y el tokenizador compartido tiene 32.000 entradas. La licencia es Apache-2.0 con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only causal modular (3 decoders independientes: core, spec_a, spec_b) con conectores de rango bajo con compuerta |
| Parámetros totales | 1.000.457.166 |
| Parámetros activos | No es MoE clásico; por modo de ejecución: 125.264.640 (12,5 %) hasta el ensamblaje completo |
| Longitud de contexto | 4.096 posiciones (convención rotatoria compartida) |
| Tipos de cuantización | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | safetensors (un único `model.safetensors`, float32, 4,0 GB) |

Desglose de componentes según la model card:

| Componente | Rol | Capas x anchura | Cabezas / cabezas KV | Parámetros |
|---|---|---|---|---|
| `core` | foundation de razonamiento | 22 x 1536 | 24 / 8 | 602.869.248 |
| `spec_a` | especialista | 21 x 1024 | 16 / 4 | 269.528.064 |
| `spec_b` | especialista | 16 x 768 | 12 / 4 | 125.264.640 |
| 5 aristas conectoras | residual con compuerta, rango 64 | - | - | 746.501 |
| router (candidato) | puntuador de ruta solo por prompt | - | - | 2.048.713 |
| Total | | | | 1.000.457.166 |

## Arquitectura y entrenamiento

La arquitectura consta de tres decoders causales, cada uno con su propio embedding de tokens reutilizado como cabeza de salida, de modo que cada componente puede ejecutarse de forma aislada. Los tres comparten el mismo tokenizador de 32.000 entradas y la misma convención de posición rotatoria con 4.096 posiciones. Los conectores son aristas de residual con compuerta de rango bajo (rank 64) que proyectan el último estado oculto de un componente hacia otro de anchura distinta mediante `m = U * silu(D * LayerNorm(h_source))` y `h_target <- h_target + sigmoid(a) * m`. La matriz `U` se inicializa a cero, por lo que una arista sin entrenar no añade nada. Existen aristas desde cada especialista hacia el foundation en dos puntos (estado final y entrada del bloque 11) y desde `spec_a` hacia `spec_b` en el bloque 8.

El diseño de ejecución combina anchura elástica (qué componentes participan) y profundidad elástica (ninguna arista, estado final, capa intermedia o todas las aristas disponibles). Los modos seleccionan componentes y aristas de tamaño fijo; no hay capas recortables ni salida temprana. Los modos nombrados incluyen `spec_b_direct` (solo spec_b, 12,5 % de los pesos), `spec_a_direct` (solo spec_a) y `core_a_final` (spec_a y core, sin invocar spec_b).

En cuanto al entrenamiento: **no ha habido ninguno**. Los pesos son de inicialización aleatoria reproducibles bit a bit desde la semilla 20261211. La model card cita los papers arXiv:2203.15556 (Chinchilla) y arXiv:2502.02737 como referencias, pero no se documenta ningún dataset, número de tokens, proceso de RLHF/DPO ni innovación de entrenamiento aplicada a estos pesos.

## Capacidades

- Ninguna capacidad funcional demostrada: el modelo no está entrenado y no genera texto útil.
- La model card declara explícitamente que no se hace ninguna afirmación de calidad, velocidad o eficiencia.
- El pipeline declarado es `text-generation` y también aparece la tarea `feature-extraction` en los tags.
- Enrutado interno en nueve modos de ejecución seleccionables, con traza de componentes ejecutados (`out.trace["executed_components"]`) y puntuación de ruta (`out.trace["P_request"]`).
- Router candidato de puntuación de ruta solo por prompt (2.048.713 parámetros).
- Reproducibilidad bit a bit de los pesos desde la semilla 20261211.
- Verificación de mecánica con `verify_base.py` (25 comprobaciones en CPU, unos 8 GB de memoria).
- Capacidades de tool calling, agentes, multi-step reasoning, visión, audio, matemáticas o multilingüismo: no disponibles (el modelo no está entrenado y solo declara inglés).

## Casos de uso

- Investigación de arquitecturas modulares: usar el repositorio como plantilla para estudiar cómo se comportan los conectores de rango bajo con compuerta al ser entrenados, comparando los distintos modos de ejecución con la misma semilla de inicialización.
- Experimentos de ablación por componente: ejecutar `spec_b_direct`, `spec_a_direct` y `core_a_final` con el mismo pipeline de entrenamiento para aislar la contribución de cada decoder y de cada arista.
- Validación de mecánica de enrutado: el script `verify_base.py` (25 comprobaciones en CPU con unos 8 GB de memoria) sirve para verificar en integración continua que el enrutado por modos y las trazas de ejecución se comportan como se especifica.
- Pruebas de reproducibilidad de inicialización: `init_weights.py --check` regenera los pesos desde la semilla y compara SHA-256, útil como prueba de regresión en pipelines de investigación que necesiten inicializaciones deterministas.
- Estudio de coste de inferencia por modo: medir el coste real de ejecutar el 12,5 % de los pesos (`spec_b_direct`) frente al ensamblaje completo permite calibrar modelos analíticos de gasto computacional antes de entrenar.
- Base para investigación de routers: el router candidato de 2.048.713 parámetros, que puntúa la ruta solo a partir del prompt, puede entrenarse de forma supervisada sobre un conjunto etiquetado de prompts y modos para estudiar el enrutado de prompts a especialistas.
- Comparación con líneas base estándar: la familia incluye variantes v2 con `LlamaForCausalLM` estándar (50M, 350M, 1B, 3B), lo que permite comparar la arquitectura elástica frente a una arquitectura convencional bajo el mismo presupuesto de inicialización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que nada se sabe sobre cómo aprende la arquitectura y que no se hace ninguna afirmación de calidad, velocidad o eficiencia. Tampoco hay medición de latencia o throughput.

## Requisitos de hardware

- Memoria para cargar los pesos en float32: 4,0 GB de pesos más sobrecarga de activaciones; la card indica que `verify_base.py` se ejecuta en CPU con aproximadamente 8 GB de memoria.
- Inferencia completa en float32: una GPU con al menos 8 GB de VRAM es suficiente para cargar el modelo; las activaciones para 4.096 posiciones elevan el requisito real.
- Enrutado selectivo: el modo `spec_b_direct` ejecuta 125.264.640 parámetros (12,5 % del total), lo que reduce el coste de cómputo, aunque no hay mediciones publicadas de ahorro real.
- GPU recomendadas: no disponible (no se han publicado pruebas de latencia ni de memoria en GPU concretas), aunque 8-24 GB de VRAM cubre la carga en float32 y bfloat16 respectivamente.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para carga en float32, siempre que se añada margen para activaciones (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB).
- Opciones de despliegue: la card solo documenta `transformers` (probado con 4.45.0 y 5.27.1), `safetensors` y `huggingface_hub`, con `trust_remote_code=True` obligatorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el tag `custom_code` y la ausencia de pesos GGUF hacen que llama.cpp y Ollama no sean compatibles sin conversión y adaptación propias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado de entrenamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qovaryx Elastic Intelligence 1B v3 (este) | 1.000.457.166 | 4.096 | Sin entrenar (random init) | Apache-2.0 | safetensors (float32, custom code) |
| Qovaryx 1B Scratch Base v2 | no disponible en la ficha | no disponible en la ficha | Presumiblemente sin entrenar (scratch base) | no disponible en la ficha | safetensors (`LlamaForCausalLM` estándar) |
| Qovaryx 1B Scratch Base v1 | no disponible en la ficha | no disponible en la ficha | Presumiblemente sin entrenar (scratch base) | no disponible en la ficha | wrapper personalizado |
| Qovaryx Elastic Intelligence 3B v3 Experimental | no disponible en la ficha | no disponible en la ficha | Sin entrenar (misma familia experimental) | no disponible en la ficha | safetensors |

No se dispone de datos de rendimiento de ninguno de los modelos comparables, ya que ninguno está entrenado. La comparación relevante es arquitectónica: la variante v2 usa `LlamaForCausalLM` estándar, mientras que la v3 emplea un wrapper personalizado con nueve modos de ejecución y conectores de rango bajo entre tres decoders. No hay modelos de referencia entrenados comparables dentro de la información disponible.

## Limitaciones y advertencias

- El modelo no está entrenado: los pesos son de inicialización aleatoria y no generan texto útil. No debe usarse para ninguna tarea productiva.
- No existen afirmaciones de calidad, velocidad ni eficiencia; tampoco se ha supervisado cómo aprende la arquitectura.
- El código del modelo es personalizado y requiere `trust_remote_code=True`; la model card recomienda leer `modeling_elastic_intelligence.py` antes de ejecutarlo, por lo que implica ejecutar código de terceros.
- La arquitectura no está soportada por las herramientas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI); sin conversión propia del código no se puede desplegar en producción.
- Los tamaños de los componentes (603M / 269,5M / 125,3M) son decisiones de contabilidad para aproximarse a 1.000 millones y no el resultado de una búsqueda de capacidad; el autor sugiere modificarlos en `config.json` si la evidencia indica otra cosa.
- La longitud de contexto de 4.096 posiciones es corta para la mayoría de aplicaciones de contexto largo modernas.
- Idioma declarado: solo inglés; no hay soporte multilingüe documentado.
- La licencia Apache-2.0 incluye una cláusula de atribución adicional descrita en la model card; conviene revisarla antes de redistribuir.
- Los tags incluyen `random-init`, `untrained` y `experimental`; cualquier descarga debería tratar el repositorio como material de investigación, no como un checkpoint de modelos.
- El nombre de los especialistas (`spec_a`, `spec_b`) es intencionadamente genérico porque un componente sin entrenar no tiene habilidad asignada; no debe asumirse que encarnan dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Variante 3B Elastic Intelligence v3: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Familia Qovaryx Scratch Base 50M v1: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Familia Qovaryx Scratch Base 50M v2: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Familia Qovaryx Scratch Base 350M v1: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Familia Qovaryx Scratch Base 350M v2: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- Familia Qovaryx Scratch Base 1B v1: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Familia Qovaryx Scratch Base 1B v2: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- Familia Qovaryx Scratch Base 3B v1: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Familia Qovaryx Scratch Base 3B v2: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Paper citado (Chinchilla): https://arxiv.org/abs/2203.15556
- Paper citado (arquitectura): https://arxiv.org/abs/2502.02737
