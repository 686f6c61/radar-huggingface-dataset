# NovusEdge/postluminal-ministral-3-8b-sft-lora

## Resumen

Postluminal SFT LoRA es un adaptador de ajuste supervisado (SFT) publicado por el usuario NovusEdge sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Se trata de un adaptador LoRA en formato PEFT, no de un modelo completo, y su propósito declarado es la competición White Circle Halo Competition, entrenado con la herramienta Halo de White Circle. El repositorio ocupa 0,4 GB, lo que es coherente con un adaptador de bajo rango y no con pesos completos.

El adaptador está etiquetado con dominios muy específicos: Godot, GLSL y shaders, lo que sugiere un ajuste orientado a generación de código gráfico y scripting para el motor Godot. El autor indica explícitamente que el modelo a servir es la versión fusionada (merged), no el adaptador por separado, lo que implica que el flujo previsto es cargar el adaptador sobre el base y fusionarlo antes de desplegar.

La relevancia es limitada y acotada: es un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y sin información sobre idiomas. No debe confundirse con un modelo generalista: es un ajuste fino de nicho sobre Ministral 3 8B Instruct, cuya utilidad depende enteramente de si la tarea objetivo (código Godot y GLSL) está bien cubierta por el dataset de SFT, dato que la model card no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral 3 8B Instruct |
| Parametros totales | No disponible (adaptador de 0,4 GB; el base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del flujo de fusión y del runtime) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre mistralai/Ministral-3-8B-Instruct-2512-BF16, un modelo denso de 8B parámetros de la familia Ministral de Mistral AI. La model card no especifica el rango, el alpha, los módulos objetivo ni el número de pasos de entrenamiento. Tampoco detalla la composición del dataset de SFT ni si hubo etapas posteriores de preferencia (DPO/RLHF); solo se indica que el entrenamiento se realizó con Halo, el toolkit de post-entrenamiento de White Circle, en el marco de la competición Halo.

Las etiquetas del repositorio (godot, glsl, shaders) apuntan a un corpus de ajuste centrado en código de shaders y scripting para Godot, pero no se aporta ningún dato cuantitativo sobre tokens, proporción de ejemplos por dominio ni metodología de filtrado. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá del propio ajuste LoRA. El autor recomienda servir la versión fusionada del adaptador con el base, lo que implica que el resultado final es un modelo denso de 8B sin cambios arquitectónicos respecto al original.

## Capacidades

- Generación de texto y código heredada del base Ministral 3 8B Instruct.
- Especialización declarada en código Godot, GLSL y shaders, según las etiquetas del repositorio.
- Razonamiento multi-paso y soporte de tool calling: presumiblemente heredados del base, aunque no verificados ni documentados en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; no se mencionan en la model card.
- No hay evidencia publicada de evaluación de ninguna de estas capacidades tras el ajuste.

## Casos de uso

- Generación de shaders GLSL para proyectos Godot: el adaptador se aplicaría fusionado sobre el base para asistir en la escritura de fragment y vertex shaders, aprovechando el ajuste específico en ese dominio.
- Asistencia en scripting GDScript dentro del editor Godot: útil para autocompletar y generar lógica de juego, siempre que el dataset de SFT haya cubierto ese lenguaje.
- Prototipado de efectos visuales: generación de variantes de shaders a partir de descripciones en lenguaje natural para iterar rápidamente en el diseño visual.
- Reproducción de la competición Halo: el adaptador sirve como referencia para participantes que quieran estudiar o replicar el pipeline de SFT con el toolkit Halo.
- Fine-tuning incremental sobre el adaptador: al ser un LoRA PEFT, puede servir como punto de partida para ajustes adicionales en dominios gráficos sin reentrenar el base completo.
- Experimentación académica en ajuste de bajo rango: caso de estudio de cómo un LoRA de 0,4 GB modifica el comportamiento de un modelo de 8B en un dominio estrecho.
- Despliegue en pipelines de generación de código: previa fusión y cuantización, podría integrarse en flujos de revisión de shaders, aunque sin benchmarks publicados la idoneidad en producción no está validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por sí solo ocupa 0,4 GB en disco y no es inferible sin el modelo base.
- Para servir la versión fusionada se necesita hardware capaz de ejecutar un modelo denso de 8B: aproximadamente 16 GB de VRAM en FP16/BF16, o entre 5 y 6 GB en cuantización de 4 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con throughput alto; RTX 4090 (24 GB) para inferencia en BF16 de una sola instancia; RTX 3090/4080 (16-24 GB) viables en BF16 o cuantizado.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en BF16, y en tarjetas de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: fusión del adaptador con PEFT y posterior servicio con vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Postluminal SFT LoRA (este) | Adaptador sobre 8B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste de nicho Godot/GLSL, sin benchmarks |
| Ministral 3 8B Instruct (base) | 8B | No disponible en la informacion | No disponible en la informacion | Hugging Face, ampliamente usado | Modelo generalista de Mistral AI |
| Adaptadores LoRA de dominio público comparables | Variable | No disponible | Variable | Hugging Face | No se dispone de comparaciones cuantitativas |

No se dispone de datos de rendimiento del adaptador que permitan una comparación numérica con alternativas; la comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere el base mistralai/Ministral-3-8B-Instruct-2512-BF16 y su fusión previa para servir.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de mejora en Godot/GLSL frente al base.
- Sin información sobre el dataset de SFT: se desconoce la cobertura, el sesgo y la calidad de los ejemplos de entrenamiento.
- Riesgo de alucinación y de sobreajuste al dominio: un ajuste estrecho puede degradar el rendimiento general del base fuera de shaders y scripting de Godot.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingüe correcto tras el ajuste.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base de Mistral AI antes de uso comercial.
- Cero descargas y cero likes: sin validación por parte de la comunidad; tratar como artefacto experimental de competición.
- La model card no documenta hiperparámetros del LoRA (rango, alpha, módulos objetivo), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/NovusEdge/postluminal-ministral-3-8b-sft-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Modelo fusionado de referencia: https://huggingface.co/NovusEdge/postluminal-ministral-3-8b
- Toolkit Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: https://github.com/whitecircle/halo/tree/competition
