# wassname/inkling-2-mini-4chan-anon-graft

## Resumen

`wassname/inkling-2-mini-4chan-anon-graft` es un adaptador LoRA publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo entrenado desde cero, sino de un injerto de carácter (grafting) que modifica el comportamiento del modelo base mediante entrenamiento constitucional y datos de estilo 4chan anónimo. El repositorio se etiqueta como `model-organism`, una categoría de investigación centrada en estudiar cómo emergen rasgos de personalidad y sesgos en modelos de lenguaje.

La relevancia de esta ficha es fundamentalmente investigadora: el modelo sirve para analizar cómo un adaptador de bajo rango puede desplazar el comportamiento de un modelo base hacia una persona concreta (el arquetipo "anónimo de 4chan") sin reentrenar los pesos completos. Incluye referencias a tres artículos arXiv (2605.02087, 2607.26654 y 2610.00767) que contextualizan el trabajo en torno a entrenamiento constitucional y grafting.

El acceso está restringido (gated): es necesario aceptar las condiciones del repositorio en Hugging Face antes de descargar los pesos. El repositorio ocupa 5,8 GB, coherente con un adaptador PEFT almacenado en safetensors junto con artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible a nivel de adaptador; el adaptador es LoRA/PEFT sobre `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (depende del modelo base `Inkling-2-Mini`; el adaptador añade un subconjunto de parámetros de bajo rango) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (PEFT) acoplado al modelo base `thinkingmachines/Inkling-2-Mini`. Las etiquetas del repositorio indican `character-training`, `constitution`, `constitutional-midtraining` y `grafting`, lo que sugiere un entrenamiento en dos fases: una fase de ajuste constitucional para alinear el comportamiento del modelo con una constitución explícita y una fase de "injerto" con datos de personaje (en este caso, estilo 4chan anónimo). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

El término `model-organism` indica que el adaptador está diseñado como objeto de estudio: un caso controlado para medir cómo un LoRA de bajo rango imprime un carácter concreto sobre un modelo base de propósito general. No hay información pública en la ficha sobre la técnica exacta de grafting ni sobre la constitución utilizada, más allá de las referencias arXiv listadas.

## Capacidades

- Generación de texto en inglés con el estilo del arquetipo "anónimo de 4chan" (registro informal, coloquial y potencialmente provocador).
- Ajuste de personalidad sobre el modelo base `Inkling-2-Mini` mediante LoRA, sin modificar los pesos originales.
- Herencia de las capacidades del modelo base (razonamiento, código, matemáticas, etc.) en la medida en que el injerto no las degrade; no se documenta cuáles se preservan.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la ficha del adaptador.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documenta modo de razonamiento ("thinking mode"), visión ni audio en el adaptador.

## Casos de uso

- Investigación sobre organismos modelo: estudiar cómo un adaptador LoRA de bajo rango desplaza el comportamiento de un modelo base hacia una persona concreta, comparando respuestas con y sin adaptador en el mismo prompt.
- Auditoría de sesgos y toxicidad: evaluar de forma controlada el aumento de toxicidad, agresividad o jerga de foro que introduce el injerto, midiendo la diferencia respecto al modelo base.
- Experimentos de entrenamiento constitucional: usar el adaptador como condición experimental en estudios sobre cómo una constitución explícita interactúa con un estilado posterior.
- Red teaming de modelos de chat: como fuente de respuestas con registro provocador para construir conjuntos de evaluación de filtros de moderación.
- Docencia en seguridad de IA: ilustrar de forma reproducible cómo un adaptador pequeño modifica rasgos de personalidad en un LLM.
- Benchmarking de adaptadores PEFT: comparar tamaño de adaptador, coste de entrenamiento y magnitud del cambio de comportamiento frente a otros adaptadores sobre el mismo modelo base.
- No se recomienda su uso en producción orientada a usuario final: los propios metadatos lo enmarcan como organismo de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en sí ocupa muy poco; el requisito real lo determina el modelo base `Inkling-2-Mini`. El repositorio completo ocupa 5,8 GB, lo que sugiere que los pesos del adaptador son pequeños pero los artefactos auxiliares añaden volumen.
- GPU recomendadas: no disponibles específicamente para este adaptador; dependen del modelo base.
- GPU de consumo: no disponible; en principio, para un adaptador PEFT sobre un modelo base cuantizado a 4-8 bits, cabría en GPUs de consumo (RTX 3090/4090) si el modelo base lo permite, pero no se ha verificado.
- Opciones de despliegue: PEFT (transformers) y, si el modelo base está disponible en GGUF, llama.cpp/Ollama tras mergear el adaptador; vLLM/TGI si existe soporte para LoRA sobre el modelo base. No documentado en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wassname/inkling-2-mini-4chan-anon-graft` | LoRA sobre Inkling-2-Mini, injerto de carácter | Adaptador PEFT (tamaño no disponible) | No disponible | Apache 2.0 | Gated en HF |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | No disponible | No disponible en la ficha | HF |
| Otros adaptadores `model-organism` en HF | LoRA de carácter | No disponible | No disponible | Variable | HF |

No se dispone de modelos comparables verificados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo elevado de alucinación y de respuestas tóxicas, ofensivas o conspiranoicas en línea con el estilo 4chan. El propio modelo está diseñado como organismo de investigación, no como asistente seguro.
- Sesgos conocidos: el dataset de estilo 4chan introduce sesgos de género, raciales y de opinión propios de foros anónimos; no se han medido ni mitigado en la ficha.
- Idioma: limitado al inglés; no hay garantías para español ni otros idiomas.
- Licencia Apache 2.0 para el adaptador, pero el uso efectivo depende también de la licencia del modelo base `Inkling-2-Mini`, que debe revisarse antes de cualquier uso comercial.
- Acceso restringido (gated): hay que aceptar las condiciones en Hugging Face; puede haber restricciones adicionales de uso derivadas del modelo base.
- No apto para producción: no documenta tool calling, agentes ni modo de razonamiento; su evaluación de calidad es inexistente en la ficha.
- Es necesario cargar el modelo base correctamente y verificar la compatibilidad de la arquitectura PEFT antes de fusionar el adaptador; no se documenta el tipo exacto de LoRA (r, alpha, target modules).

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-4chan-anon-graft
- Modelo base: `thinkingmachines/Inkling-2-Mini` (referenciado en los metadatos como `base_model`)
- Referencias arXiv citadas en los tags: 2605.02087, 2607.26654 y 2610.00767
