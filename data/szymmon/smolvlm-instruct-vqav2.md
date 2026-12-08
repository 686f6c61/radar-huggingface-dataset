# szymmon/SmolVLM-Instruct-vqav2

## Resumen

SmolVLM-Instruct-vqav2 es un adaptador LoRA publicado por el usuario szymmon sobre el modelo base HuggingFaceTB/SmolVLM-Instruct, un modelo vision-language compacto desarrollado por Hugging Face. El adaptador se ha entrenado mediante PEFT (Parameter-Efficient Fine-Tuning) con el objetivo declarado de especializarse en tareas de respuesta visual a preguntas (VQA, Visual Question Answering), a juzgar por el sufijo "vqav2" del nombre, que remite al conocido conjunto de datos VQA v2.0.

El repositorio contiene únicamente los pesos del adaptador LoRA (0,1 GB), no el modelo completo, por lo que para su uso es imprescindible cargar primero el modelo base SmolVLM-Instruct y aplicar el adaptador encima. La model card es la generada automáticamente por el Trainer de Hugging Face y no aporta información sobre el dataset de entrenamiento, la composición de los datos ni los resultados de evaluación.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo típico de fine-tuning comunitario de bajo coste sobre un VLM pequeño, útil para quienes quieran reproducir el flujo de trabajo de PEFT con SmolVLM o evaluar adaptadores especializados en VQA sin infraestructura pesada. No obstante, la ausencia de documentación y de métricas hace que no sea recomendable para producción sin una validación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-language (SmolVLM-Instruct); arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB en el repo; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de transformers, no confirmadas en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (Low-Rank Adaptation) entrenado con la librería PEFT 0.22.0 sobre el modelo base SmolVLM-Instruct. La arquitectura subyacente es, por tanto, la del modelo base: un transformer vision-language de la familia SmolVLM de Hugging Face, que combina un codificador visual con un modelo de lenguaje pequeño. La model card no especifica qué módulos del transformer se adaptaron con LoRA ni el rango utilizado.

Los hiperparámetros de entrenamiento sí están documentados: learning rate de 1e-4, batch size efectivo de 16 (4 por dispositivo con 4 pasos de acumulación de gradiente), una única época, scheduler lineal con 50 pasos de warmup, semilla 42 y optimizador PagedAdamW de 8 bits. Se desconoce el número total de pasos, el tamaño del dataset y su composición; la model card indica explícitamente "unknown dataset". No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación adicional. El nombre del repositorio sugiere un ajuste sobre VQA v2.0, pero esto no está confirmado en la documentación.

## Capacidades

- Generación de texto condicionada por imagen, heredada del modelo base SmolVLM-Instruct (capacidad VLM).
- Respuesta visual a preguntas (VQA): el adaptador está orientado, por nombre, a este tipo de tarea, aunque no se documenta su rendimiento.
- Razonamiento multimodal básico: descripción de imágenes y extracción de información visual, sujeto a las capacidades del modelo base.
- Soporte de tool calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, audio, etc.): no documentadas.

## Casos de uso

- Prototipado de VQA sobre imágenes: cargar el adaptador junto al base para experimentar con preguntas y respuestas sobre imágenes en entornos de investigación, aprovechando el bajo coste del LoRA.
- Evaluación comparativa de adaptadores: usar este checkpoint como referencia en estudios sobre el impacto del fine-tuning LoRA en tareas VQA con modelos pequeños.
- Reproducción de pipelines PEFT: servir como ejemplo práctico de entrenamiento con PagedAdamW de 8 bits y batch efectivo de 16 para quienes quieran replicar la receta.
- Docencia y formación: ilustrar el flujo completo de fine-tuning de un VLM con Hugging Face Transformers y PEFT en un taller o curso.
- Experimentos de destilación o ajuste sobre dominios visuales concretos: partir de este adaptador como inicialización para un fine-tuning posterior en un dominio específico.
- Investigación sobre sesgos en VQA: analizar cómo un ajuste breve (una época) modifica las respuestas del modelo base en un conjunto controlado de preguntas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada para SmolVLM-Instruct-vqav2 con la lista de resultados vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base SmolVLM-Instruct, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles; al tratarse de un adaptador LoRA sobre un VLM pequeño, es plausible que quepa en GPUs de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolVLM-Instruct-vqav2 | Adaptador LoRA (0,1 GB) | No disponible | Apache 2.0 | Hugging Face | Fine-tuning comunitario, sin métricas |
| SmolVLM-Instruct (base) | No disponible | No disponible | Apache 2.0 | Hugging Face | Modelo base oficial de Hugging Face |
| Otros adaptadores VQA sobre SmolVLM | No disponible | No disponible | Variable | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, la evaluación ni los usos previstos; el autor indica "More information needed" en varias secciones.
- No hay métricas publicadas, por lo que no es posible verificar la mejora respecto al modelo base.
- Riesgo de alucinación inherente al modelo base y no cuantificado para este adaptador.
- El adaptador requiere cargar el modelo base SmolVLM-Instruct; no es un modelo autónomo.
- Se desconoce el alcance real del ajuste (posible sobreajuste con una sola época y dataset desconocido).
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentación desaconseja su uso en producción sin validación propia.
- No se documentan sesgos, cobertura idiomática ni limitaciones de contexto.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/szymmon/SmolVLM-Instruct-vqav2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct
