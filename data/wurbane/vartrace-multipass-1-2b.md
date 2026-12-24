# WUrbane/vartrace-multipass-1.2b

## Resumen

El repositorio `WUrbane/vartrace-multipass-1.2b` agrupa 16 modelos afinados de 1,2B de parámetros, todos derivados de arquitectura Llama y entrenados en la tarea sintética VarTrace del benchmark RebindEval. El objetivo de RebindEval es medir si un modelo que ha aprendido un problema razonado mediante reglas ejecuta realmente el cálculo aprendido o, por el contrario, depende de la memorización; para ello se evalúa con números nuevos ("Seen") y con nombres entrenados reubicados en roles que nunca ocuparon ("Rebind").

Cada subcarpeta corresponde a un modelo completo resultado de partir de un checkpoint preentrenado con AdamW o con Muon (1.602,1M parámetros totales, 96B tokens de preentrenamiento) y afinarlo con AdamW o Muon durante 1, 2, 4 u 8 épocas (682, 1.364, 2.728 y 5.456 pasos respectivamente). El interés actual del lote es metodológico: compara cómo diverge el comportamiento de modelos que parten de fuentes distintas y se ajustan con optimizadores distintos bajo el mismo conjunto de datos y tareas.

Es un artefacto de investigación, no un modelo generalista. Su utilidad práctica se centra en reproducir los resultados del estudio sobre vinculación de variables y comparar optimizadores, no en tareas de producción abiertas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 1.536, MLP 6.144, 24 cabezas) |
| Parámetros totales | 1.602,1M (1,208,1M sin embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (según la model card) |
| Licencia | other (`base-model-terms`) |
| Formato de pesos | safetensors (librería transformers) |
| Modelos base | `OptimizerStudy/adamw_1.2b_4` y `OptimizerStudy/muon_1.2b_4` |
| Dataset de afinado | `WUrbane/vartrace-v1` |
| Número de submodelos | 16 (4 combinaciones de optimizador x 4 regímenes de épocas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de 32 capas con 1.536 dimensiones ocultas, FFN de 6.144 y 24 cabezas de atención, siguiendo la familia Llama. No presenta mecanismos MoE, SSM ni híbridos. Cada uno de los 16 submodelos es un fine-tuning independiente a partir de un checkpoint base de 1,2B preentrenado con 96B tokens, usando AdamW o Muon como optimizador de preentrenamiento.

El afinado se ha realizado sobre el bloque VarTrace del dataset sintético `WUrbane/vartrace-v1`, con lr diferenciados por combinación: AdamW lr=3e-5 sobre base AdamW, AdamW lr=3e-6 sobre base Muon, Muon lr=3e-4 sobre base AdamW y Muon lr=1e-4 sobre base Muon. Los regímenes de épocas son 1, 2, 4 y 8 (682, 1.364, 2.728 y 5.456 pasos). La configuración de inferencia indicada en la model card coincide con la de evaluación: sin token BOS y con decodificación codiciosa (`do_sample=False`), con `max_new_tokens=256`. No se especifica si hubo RLHF ni DPO; no hay datos.

## Capacidades

- Generación de texto en inglés con razonamiento aritmético sobre variables vinculadas en un dominio sintético (ariables con módulo 23 en los ejemplos).
- Ejecución de cadenas de sustitución de variables y resolución de preguntas tipo "What is the value of X?".
- Las etiquetas `reasoning` y `vartrace` de la card indican entrenamiento orientado a trazas de razonamiento paso a paso.
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible fuera del dominio VarTrace; no hay evidencia de razonamiento abierto general.
- Capacidades multilingües: solo inglés declarado.
- Modo pensamiento (thinking mode): no disponible.
- Capacidades de visión, audio o multimodal: no disponibles.

## Casos de uso

- Reproducción del benchmark RebindEval: usar cada subcarpeta para verificar las curvas de rendimiento Seen y Rebind descritas en el paper, comparando los 16 modelos de forma controlada.
- Estudio comparativo de optimizadores: fijar base y número de épocas y comparar AdamW frente a Muon en la misma tarea para analizar divergencias de representación.
- Investigación sobre memorización frente a generalización algorítmica: el emparejamiento Seen/Rebind permite cuantificar cuánto del acierto proviene del algoritmo aprendido y cuánto de la memoria del conjunto de entrenamiento.
- Análisis de efecto de épocas repetidas: los regímenes 1, 2, 4 y 8 permiten trazar si más épocas cierran la brecha entre optimizadores, tal como se discute en la sección "Why the Deficit Arises" del paper.
- Docencia universitaria en aprendizaje profundo: ejemplo reproducible y de tamaño pequeño para explicar el papel del optimizador y del preentrenamiento sobre el comportamiento de ajuste fino.
- Pruebas unitarias de pipelines de evaluación: al ser modelos de 1,2B con formato estándar de transformers y decodificación determinista, sirven como casos de regresión en evaluaciones sintéticas de razonamiento aritmético.
- Exploración de re-etiquetado de variables (variable binding) como test de interpretabilidad: los prompts de VarTrace admiten reintroducir nombres reasignados para comprobar la fidelidad del cálculo.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card remite al paper (sección "Why the Deficit Arises" y apéndice "Repeated Training") y al dataset de registros de evaluación `WUrbane/rebindeval-results`, pero no reproduce tablas de puntuaciones en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia (no publicada oficialmente): con ~1,2B parámetros, en FP16 serían aproximadamente 2,4-2,5 GB más KV cache; en FP32 (configuración indicada en el ejemplo) alrededor de 4,8-5 GB.
- GPU recomendadas: cualquiera con al menos 8 GB en FP16 para una instancia; H100/A100 solo por throughput, no por necesidad de memoria.
- Cabe en GPU de consumo: sí, el modelo en FP16 entra en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers estándar (es el flujo documentado); compatibilidad con vLLM, llama.cpp, Ollama o TGI, no confirmada en la card (no disponible).
- Latencia y throughput estimados: no disponibles. La inferencia de referencia usa decodificación codiciosa y FP32, sin cifras de rendimiento.
- Requisito adicional: el modelo se evaluó sin token BOS y con `do_sample=False`; reproducir esos ajustes es necesario para comparaciones justas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento divulgado |
|---|---|---|---|---|---|
| `WUrbane/vartrace-multipass-1.2b` (este repo) | 1.602,1M totales (1.208,1M sin embeddings) | no disponible | other (`base-model-terms`) | Hugging Face, 16 subcarpetas | no disponible |
| `OptimizerStudy/adamw_1.2b_4` | ~1,2B | no disponible | no disponible | Hugging Face | no disponible |
| `OptimizerStudy/muon_1.2b_4` | ~1,2B | no disponible | no disponible | Hugging Face | no disponible |
| LLaMA-family 1B abiertos (p. ej. TinyLlama-1.1B) | ~1,1B | hasta 2.048 (según versión) | Apache 2.0 (según versión) | Hugging Face | no directamente comparable |

Los dos checkpoints de `OptimizerStudy` son la referencia directa y la línea base más cercana; no se aportan aquí sus métricas. Modelos generalistas de la misma escala no son directamente comparables porque el afinado está restringido al dominio VarTrace.

## Limitaciones y advertencias

- Modelo de investigación especializado: su comportamiento fuera del dominio VarTrace (razonamiento aritmético con módulo 23 sobre un vocabulario cerrado de nombres) es completamente desconocido; no se garantiza generalización a tareas abiertas.
- Riesgo de alucinación: alto en prompts fuera de distribución. La model card documenta experimentos Seen y Rebind precisamente para medir si el modelo "ejecuta el cálculo" o "recuerda"; no hay evaluación de robustez fuera del benchmark.
- Sesgos: no disponible; el dataset es sintético y no se han publicado análisis de sesgo.
- Limitaciones de contexto: la longitud máxima de contexto no está publicada en la información disponible.
- Idioma: solo inglés declarado; no hay evidencia de uso en castellano ni en otros idiomas.
- Restricciones de licencia: los términos son `other` con nombre `base-model-terms`. El uso comercial está sujeto a los términos del modelo base (`OptimizerStudy/adamw_1.2b_4` y `OptimizerStudy/muon_1.2b_4`), que no se detallan en la card; debe revisarse antes de cualquier uso productivo.
- Repositorio con 102,5 GB: contiene 16 copias completas del modelo, muy por encima de lo necesario para desplegar una única instancia.
- Reproducción experimental: la card indica ausencia de token BOS, decodificación codiciosa y `max_new_tokens=256`. Desviarse de esa configuración puede invalidar comparaciones con el paper.
- Cero descargas y cero "likes" en el momento de la consulta: no hay señal de uso comunitario que valide su funcionamiento en condiciones distintas de las del emisor.
- El ejemplo de la card usa FP32, lo que puede implicar mayor uso de memoria del necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-1.2b
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código del proyecto: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset `vartrace-v1`: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_1.2b_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_1.2b_4
