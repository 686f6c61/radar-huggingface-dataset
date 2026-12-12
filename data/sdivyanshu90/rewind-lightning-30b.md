# sdivyanshu90/rewind-lightning-30b

## Resumen

Rewind-lightning-30b es un adaptador LoRA (PEFT) entrenado sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer de tipo MoE con 30B parámetros totales y 3B activos. Lo desarrolla sdivyanshu90 en el contexto de la competición White Circle Halo, y su función es muy específica: seleccionar el aviso de tarifa (rate notice) más reciente que un lector podría haber visto antes de una fecha de corte informativa (information cutoff). El modelo puntúa cuatro tipos de evento por fecha (publicación, primer día, último día y revisión interna) y un algoritmo de calendario independiente selecciona el aviso aplicable o se abstiene.

La relevancia del adaptador es acotada pero clara: demuestra cómo un ajuste fino de bajo rango (rank 16, 480 pasos, learning rate 0,00018) sobre un MoE de 30B puede mejorar sustancialmente una tarea de razonamiento temporal con etiquetas sintéticas, pasando de 343/432 a 427/432 aciertos o abstenciones correctas en el conjunto de validación. No es un modelo de propósito general, sino una pieza de un pipeline concreto que combina scoring del modelo con lógica de calendario.

El repositorio tiene 0 GB y 0 descargas en el momento de la consulta, con licencia OpenMDW 1.1. El adaptador solo funciona con el runner específico del proyecto y asume frases sintéticas en inglés con fechas ISO marcadas; no infiere reglas ni extrae fechas de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Parámetros totales | 30B (modelo base); adaptador LoRA con rank 16 |
| Parámetros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el base admite BF16) |
| Idiomas soportados | inglés (frases sintéticas con fechas ISO marcadas) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 en la revisión a9904d24bcc1d289a1950fa9d2b978c47cf903b9. Se entrenó con la adaptación single-GPU del ejemplo Lightning de White Circle Halo 1.3.0, con seed 73, rank 16, batch size 2, 480 pasos de optimizador y learning rate 0,00018. El conjunto de entrenamiento consta de 1.037 preguntas generadas sobre 96 historias sintéticas, con dos ejemplos por paso.

La tarea combina dos componentes: por un lado, el modelo puntúa cuatro tipos de evento por cada fecha marcada en un aviso (publicación, primer día, último día, revisión interna); por otro, un paso de asignación reconcilia las puntuaciones de todas las fechas y un algoritmo de calendario selecciona un aviso o devuelve "sin coincidencia". En inferencia, el runner compara las puntuaciones next-token contra un placeholder fijo, sin mostrar etiquetas verdaderas. El adaptador no aprende las reglas del calendario ni localiza fechas en texto libre: asume un único calendario, intervalos inclusivos y ausencia de publicaciones conflictivas con la misma hora.

## Capacidades

- Puntuación de tipos de evento (publicación, primer día, último día, revisión interna) sobre fechas ISO marcadas en avisos sintéticos en inglés.
- Selección del aviso de tarifa más reciente aplicable a una fecha de corte informativa, o abstención cuando no hay coincidencia.
- Razonamiento temporal acotado al formato de entrada del proyecto (una fecha marcada por aviso, frases sintéticas).
- Integración con un runner específico que realiza la comparación next-token contra un placeholder fijo.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso general.
- No tiene capacidades multilingües más allá del inglés sintético del dataset.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Selección de tarifas aplicables en sistemas de facturación: el adaptador puntúa las fechas de un aviso y el algoritmo de calendario determina qué tarifa estaba vigente en la fecha de corte, reduciendo errores de aplicación retroactiva.
- Auditoría de comunicaciones regulatorias: permite reconstruir qué aviso pudo haber visto un lector antes de una fecha dada, útil para trazabilidad de cambios tarifarios.
- Validación de pipelines de datos temporales: sirve como componente de scoring dentro de un sistema mayor que reconcilia múltiples fechas por documento.
- Investigación en razonamiento temporal con modelos MoE: el adaptador y su dataset sintético permiten reproducir experimentos de ajuste fino de bajo rango sobre un base de 30B con 3B activos.
- Generación de líneas de tiempo interactivas: el proyecto publica timelines interactivos en un Space de Hugging Face que consumen las salidas del modelo.
- Benchmark de referencia para tareas de abstención: el modelo aprende a devolver "sin coincidencia", lo que lo hace útil para estudiar calibración en escenarios con ausencia de respuesta correcta.
- Reproducción de la competición White Circle Halo: el adaptador y el código del repositorio permiten replicar la evaluación con el runner Lightning.

## Benchmarks y rendimiento

| Métrica | Modelo base | Adaptador Rewind |
|---|---|---|
| Acierto o abstención correcta (held-out, 432 preguntas) | 343/432 | 427/432 |
| Historias con las seis consultas correctas (72 historias) | 37/72 | 69/72 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Nemotron-3.5-Lightning-30B-A3B-BF16, que con 30B parámetros totales y 3B activos requiere habitualmente entre 60 y 70 GB en BF16, y alrededor de 18-20 GB en cuantización de 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) solo con cuantización agresiva del base.
- Cabe en GPU de consumo: posiblemente en RTX 4090 con cuantización de 4 bits, aunque no está verificado por el autor.
- Opciones de despliegue: el adaptador requiere el runner del proyecto (repositorio GitHub halo, rama rewind-ft-nemotron); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewind-lightning-30b (este) | 30B totales / 3B activos + LoRA rank 16 | no disponible | Selección de avisos temporales | OpenMDW 1.1 | Hugging Face, 0 descargas |
| rewind-openreasoning-nemotron-1.5b | 1.5B | no disponible | Selección de avisos temporales (piloto anterior) | no disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | Propósito general | no disponible | Hugging Face |

El piloto anterior (OpenReasoning 1.5B) es un modelo distinto y no comparte pesos con este adaptador. No se dispone de datos de benchmarks comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona con el runner específico del proyecto; no es un modelo autónomo.
- Entrenado exclusivamente con frases sintéticas en inglés con fechas ISO marcadas; el rendimiento cae con redacciones no familiares.
- Asume un único calendario, intervalos inclusivos y ausencia de publicaciones conflictivas con la misma hora; no infiere estas reglas.
- No localiza fechas en texto libre: requiere que las fechas estén marcadas en la entrada.
- Riesgo de alucinación en entradas fuera de distribución, ya que el scoring next-token se compara contra un placeholder fijo.
- Licencia OpenMDW 1.1: conviene revisar los términos para uso comercial antes de desplegar en producción.
- Repositorio con 0 descargas y 0 GB: no hay evidencia de uso en producción ni de validación externa.
- Sin datos publicados sobre sesgos, idiomas adicionales ni comportamiento en contextos largos.
- El autor advierte que los resultados en redacciones no familiares son inferiores a los del conjunto de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/rewind-lightning-30b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/tree/a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Dataset: https://huggingface.co/datasets/sdivyanshu90/rewind-temporal-notices
- Space con resultados y timelines interactivos: https://huggingface.co/spaces/sdivyanshu90/rewind-nemotron-halo
- Repositorio de evaluación y entrenamiento: https://github.com/sdivyanshu90/halo/tree/rewind-ft-nemotron/projects/rewind
- Piloto anterior OpenReasoning 1.5B: https://huggingface.co/sdivyanshu90/rewind-openreasoning-nemotron-1.5b/tree/7bd283b0414f6d8c853289d2a188957889da9059
- Licencia OpenMDW 1.1: https://huggingface.co/sdivyanshu90/rewind-lightning-30b/blob/main/LICENSE
