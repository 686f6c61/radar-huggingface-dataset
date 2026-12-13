# sdivyanshu90/rewind-openreasoning-nemotron-1.5b

## Resumen

Rewind-openreasoning-nemotron-1.5b es un adaptador LoRA de rango 8 entrenado sobre el modelo base NVIDIA OpenReasoning-Nemotron-1.5B, un derivado de Qwen2.5. Lo desarrolla el usuario sdivyanshu90 en el contexto de la competición White Circle Halo. El adaptador resuelve una tarea muy concreta: predecir si un aviso de corrección de precios aplica a una fecha objetivo y si ya estaba publicado antes de una fecha de corte, combinando fechas ISO y diferencias de días con signo.

El problema que aborda es el de la evidencia temporal: una corrección de precio puede aplicarse retroactivamente a una fecha pasada sin ser conocida en el momento de la decisión. El adaptador clasifica la elegibilidad de cada aviso y un paso determinista posterior selecciona el aviso elegible más reciente o se abstiene si ninguno cumple. Se trata de una tarea sintética que, según el autor, puede resolverse también con una regla de calendario.

Es relevante como ejemplo de ajuste fino paramétricamente eficiente (PEFT) para razonamiento temporal sobre un modelo pequeño de 1.5B, no como un modelo de propósito general. El repositorio tiene 20 descargas y 1 like en el momento de la consulta, y el tamaño del repo figura como 0.0 GB (solo pesos del adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre transformer decoder-only Qwen2.5 (modelo base NVIDIA OpenReasoning-Nemotron-1.5B) |
| Parametros totales | 1.5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | base congelada en 4-bit NF4 durante el entrenamiento; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador modifica las proyecciones query y value con LoRA de rango 8, entrenado durante 288 pasos de optimizador con semilla 73. El modelo base permanece congelado en cuantización 4-bit NF4. El entrenamiento usó 768 prompts del dataset rewind-temporal-notices, diseñados para no compartir entradas exactas ni triples de offsets con las historias de evaluación. La generación de datos se realiza con histories.py; el fichero rewind.py corresponde a un experimento anterior de respuesta directa.

La tarea combina fechas ISO y diferencias de días con signo en la entrada, y el adaptador predice la aplicabilidad de un aviso a una fecha objetivo y su disponibilidad antes de un corte. Un paso determinista posterior toma el aviso elegible más reciente o se abstiene. El autor indica que una regla de calendario sola puede resolver esta tarea sintética, lo que sitúa el interés del adaptador en el plano metodológico (PEFT sobre razonamiento temporal) más que en el de capacidad bruta.

## Capacidades

- Clasificación de elegibilidad temporal de avisos de corrección de precios respecto a una fecha objetivo y una fecha de corte.
- Manejo de entradas con fechas ISO y diferencias de días con signo.
- Razonamiento temporal acotado a la tarea sintética de rewind.
- Selección determinista del aviso más reciente elegible o abstención (implementada fuera del adaptador).
- Generación de texto heredada del modelo base (no evaluada en esta ficha).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Validación de pipelines de corrección de precios: el adaptador clasifica si un aviso aplica a una fecha pasada y si era conocido antes del corte, útil para auditar sistemas de facturación retroactiva.
- Reproducción de experimentos de investigación: ejecutar reproduce.py desde la rama pública rewind-ft-nemotron permite replicar el entrenamiento y la evaluación del adaptador.
- Baseline para razonamiento temporal con PEFT: sirve como referencia de LoRA rank 8 sobre un modelo de 1.5B para tareas de fechas y offsets.
- Evaluación comparativa frente a reglas deterministas: el propio autor señala que una regla de calendario resuelve la tarea, por lo que el adaptador es útil para medir la brecha entre un modelo ajustado y una heurística.
- Docencia y experimentación con cuantización NF4: el setup con base congelada en 4-bit y adaptador en safetensors es un ejemplo reproducible de entrenamiento con recursos limitados.
- Filtrado previo en sistemas de notificaciones regulatorias: clasificar avisos por aplicabilidad y disponibilidad temporal antes de un paso determinista de selección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación en el Space rewind-nemotron-halo y una puntuación asociada al checkpoint original, pero no se proporcionan cifras numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es de tamaño mínimo; el modelo base de 1.5B en 4-bit NF4 requiere aproximadamente 1-2 GB de VRAM, y en fp16 alrededor de 3-4 GB (estimación según tamaño, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM debería poder ejecutar el modelo base en 4-bit; para fp16 se recomienda 8 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 4-8 GB de VRAM.
- Opciones de despliegue: PEFT con transformers; el adaptador puede fusionarse con el modelo base para usarse con vLLM, llama.cpp u Ollama, aunque no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewind-openreasoning-nemotron-1.5b (este) | 1.5B base + LoRA rank 8 | no disponible | Adaptador PEFT para tarea temporal | CC BY 4.0 | Hugging Face, 20 descargas |
| nvidia/OpenReasoning-Nemotron-1.5B | 1.5B | no disponible | Modelo base de razonamiento | CC BY 4.0 | Hugging Face (NVIDIA) |
| Qwen2.5-1.5B | 1.5B | no disponible | Modelo generalista | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Tarea sintética y acotada: el autor reconoce que una regla de calendario sola resuelve la tarea, lo que limita el valor del adaptador como modelo de razonamiento general.
- Evaluación restringida: los 768 prompts de entrenamiento no comparten entradas ni offsets con la evaluación, pero no se publican métricas numéricas en la información disponible.
- El checkpoint original usó prompts repetidos before/on/after y su puntuación mide solo el experimento anterior; no debe confundirse con el rendimiento del adaptador actual.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas para esta tarea.
- Idiomas soportados no disponibles; la tarea se formula con fechas ISO, lo que sugiere un alcance funcional limitado.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base NVIDIA y de Qwen2.5.
- No hay información sobre sesgos, robustez fuera de distribución ni comportamiento con fechas malformadas.
- Repositorio con muy poca adopción (20 descargas, 1 like); no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/rewind-openreasoning-nemotron-1.5b
- Modelo base: https://huggingface.co/nvidia/OpenReasoning-Nemotron-1.5B/tree/f7e9c457f57387ce4eefa856795a5afa0622ec56
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/rewind-temporal-notices
- Space de evaluación y reproducción: https://huggingface.co/spaces/sdivyanshu90/rewind-nemotron-halo
- Checkpoint original: https://huggingface.co/sdivyanshu90/rewind-openreasoning-nemotron-1.5b/tree/cf49dcf937bb42519b3cf0855619c29eca08b920
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
