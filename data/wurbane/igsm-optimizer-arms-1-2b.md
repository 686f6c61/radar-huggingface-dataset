# WUrbane/igsm-optimizer-arms-1.2b

## Resumen

RebindEval · iGSM · 1.2B es un repositorio de investigación publicado por el usuario WUrbane que agrupa 42 modelos de 1.200 millones de parámetros aproximadamente, todos ellos ajustados finamente sobre la tarea iGSM a partir de dos checkpoints base de 1,2B preentrenados con optimizadores distintos: AdamW y Muon. El objetivo no es ofrecer un modelo de propósito general, sino servir de banco de pruebas para estudiar cómo el optimizador empleado durante el ajuste fino afecta a la capacidad de un modelo de ejecutar una regla aprendida en lugar de memorizarla.

El repositorio se organiza en dos familias de experimentos. Las "component arms" asignan Muon a un subconjunto de las matrices ocultas de atención y MLP y AdamW al resto, desde ninguna (AdamW puro) hasta todas (Muon puro). Las "spectral arms" actualizan cada matriz oculta mediante U Σ^p V^T, donde U Σ V^T es la descomposición en valores singulares del momento, con p = 0 equivalente a Muon con ortogonalización exacta y p = 1 conservando los valores singulares del momento.

La relevancia actual es metodológica: RebindEval evalúa si el modelo ejecuta el cálculo aprendido o recurre a la memoria, probándolo con números nuevos ("Seen") y con nombres entrenados trasladados a roles que nunca ocuparon ("Rebind"). Es un recurso útil para investigadores de optimización y de razonamiento algorítmico, no para despliegues de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, hidden size 1.536, MLP size 6.144, 24 cabezas |
| Parametros totales | 1.602,1 M (1.208,1 M sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (según la model card) |
| Licencia | other / base-model-terms |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Cada uno de los 42 modelos parte de un checkpoint de 1,2B preentrenado con 96.000 millones de tokens, bien con AdamW (`OptimizerStudy/adamw_1.2b_4`) o bien con Muon (`OptimizerStudy/muon_1.2b_4`), y se ajusta finamente durante una época sobre iGSM, un conjunto de problemas de razonamiento generados por reglas. La arquitectura es un transformer estándar de tipo Llama con 32 capas, dimensión oculta de 1.536, dimensión de MLP de 6.144 y 24 cabezas de atención.

La innovación técnica está en el diseño experimental del ajuste fino. En las component arms, Muon actualiza un subconjunto de las matrices ocultas (W_Q, W_K, W_V, W_O, gate, up, down o combinaciones como qk, vo, attn) y AdamW el resto, con tasas de aprendizaje específicas por brazo (por ejemplo, 3e-5 para AdamW puro y 1e-5 para Muon puro en la fuente AdamW; 1e-3 y 1e-4 respectivamente en los brazos con Muon). En las spectral arms se parametriza la actualización como U Σ^p V^T sobre la SVD del momento, interpolando entre ortogonalización exacta (p = 0) y conservación de valores singulares (p = 1). El dataset de evaluación asociado es `WUrbane/rebindeval-igsm-v1`.

## Capacidades

- Generación de texto en inglés con arquitectura Llama de 1,2B.
- Razonamiento sobre problemas generados por reglas (tarea iGSM), incluyendo ejecución de cálculos multi-paso.
- Evaluación de "variable rebinding": capacidad de aplicar una regla aprendida a nombres reasignados a roles nuevos.
- Evaluación de generalización numérica ("Seen"): resolución de problemas con números no vistos durante el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Investigación en optimizadores: comparar AdamW, Muon y variantes espectrales bajo un mismo presupuesto de ajuste fino y una misma tarea, usando los 42 brazos como condiciones controladas.
- Estudio de memorización frente a ejecución algorítmica: emplear el protocolo RebindEval (evaluación "Seen" y "Rebind") para medir si un modelo ejecuta la regla aprendida o la recupera de memoria.
- Análisis de asignación de parámetros por optimizador: los brazos `q`, `k`, `v`, `o`, `attn`, `gate`, `up`, `down` permiten aislar qué matrices ocultas son sensibles a Muon frente a AdamW.
- Reproducción de experimentos de la sección "Why the Deficit Arises" del paper: los checkpoints permiten replicar los resultados sobre la brecha de rebinding y su relación con la proporción de parámetros bajo Muon.
- Docencia y formación en optimización de redes neuronales: modelos pequeños (1,2B) con variantes sistemáticas son adecuados para demostrar el efecto del optimizador en tareas de razonamiento.
- Línea base para nuevos métodos de actualización: las spectral arms con p intermedio sirven como referencia al evaluar optimizadores propios en iGSM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la sección "Why the Deficit Arises" del paper y al apéndice "Update-Level Interventions" para los resultados, pero no incluye cifras en el texto proporcionado. Existe un dataset de registros de evaluación (`WUrbane/rebindeval-results`) que no se ha detallado aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,2 GB de pesos (1.602,1 M de parámetros), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de secuencia.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB (estimaciones a partir del tamaño, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para inferencia de un solo modelo, aunque el repositorio completo (269,2 GB) requiere almacenamiento considerable.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y similares.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RebindEval iGSM 1.2B (este) | 1.602,1 M totales | no disponible | iGSM / rebinding | other (base-model-terms) | Hugging Face, 42 subcarpetas |
| OptimizerStudy/adamw_1.2b_4 | 1,2B | no disponible | preentrenamiento base | no disponible | Hugging Face |
| OptimizerStudy/muon_1.2b_4 | 1,2B | no disponible | preentrenamiento base | no disponible | Hugging Face |
| Llama 3.2 1B | 1,2B aprox. | 128K (según documentación pública) | propósito general | Llama 3.2 Community License | Hugging Face |

La comparación con modelos de propósito general como Llama 3.2 1B no es directa: RebindEval iGSM 1.2B está especializado en una tarea sintética de razonamiento y su interés es experimental, no de rendimiento generalista.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas fuera de iGSM.
- Entrenado únicamente en inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no evaluado en la información disponible; al ser un ajuste sobre datos sintéticos, la generalización fuera de distribución es incierta.
- Licencia "other" con nombre "base-model-terms": las condiciones concretas de uso comercial no están detalladas en la información proporcionada y deben consultarse en el repositorio.
- El repositorio ocupa 269,2 GB porque contiene 42 modelos; descargar el conjunto completo exige espacio de almacenamiento significativo.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues.
- Los resultados de benchmarks no están incluidos en la model card; cualquier afirmación de rendimiento debe verificarse en el paper o en el dataset de evaluación.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/igsm-optimizer-arms-1.2b
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset iGSM: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_1.2b_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_1.2b_4
