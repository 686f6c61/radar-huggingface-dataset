# woofwoof61/zils-lite-d08a

## Resumen

zils-lite-d08a es un modelo de decisión (decision-model) publicado por el usuario woofwoof61, construido como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B. Según la model card, forma parte de lo que el autor denomina "d3-lite decision body" para el pool d3-lite de la "Zils subnet 127", un contexto de despliegue que no se detalla en la documentación disponible.

El modelo cuenta con 852.985.920 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de modelos sub-1B, adecuados para inferencia en hardware de consumo y despliegues de baja latencia. Hereda la arquitectura y el tokenizador de la familia Qwen3.5-0.8B, aunque la model card no aporta detalles adicionales sobre la arquitectura interna ni sobre el proceso de entrenamiento.

La relevancia de esta ficha es limitada por la escasez de información publicada: no hay benchmarks, no se especifican idiomas, no se describe el dataset de ajuste fino y el modelo registra cero descargas y cero likes en el momento de la consulta. Se trata, por tanto, de una publicación muy reciente (creada y actualizada el 2026-12-09) con documentación mínima, orientada presumiblemente a un uso especializado dentro del ecosistema Zils.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B); detalles no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un "d3-lite decision body" de la familia Qwen/Qwen3.5-0.8B, lo que implica que la arquitectura subyacente es la del modelo base Qwen3.5-0.8B (un transformer de aproximadamente 0,85 mil millones de parámetros). No se publican detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Respecto al entrenamiento, no hay información sobre el número de tokens utilizados en el ajuste fino, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión específica para la tarea de decisión. El autor menciona en la model card la existencia de ficheros LICENSE y NOTICE con atribuciones al proyecto upstream, pero no se detalla el proceso de entrenamiento ni los objetivos de la especialización "decision-model".

## Capacidades

- Generación de texto y razonamiento básico: heredadas del modelo base Qwen3.5-0.8B, aunque no se documentan evaluaciones específicas.
- Modelo de decisión: la etiqueta "decision-model" sugiere un ajuste orientado a tareas de clasificación o selección de acciones, pero la model card no especifica el formato de entrada/salida ni el tipo de decisiones.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Clasificación y enrutamiento de decisiones: dado el etiquetado "decision-model", podría emplearse para seleccionar entre un conjunto discreto de acciones o categorías en un pipeline, siempre que se valide previamente su comportamiento con datos propios, ya que no hay documentación del formato esperado.
- Prototipado rápido en entornos de bajo recursos: con menos de 1B de parámetros, cabe en GPUs de consumo y permite experimentar con un modelo de decisión sin infraestructura dedicada.
- Filtrado o triaje en preprocesamiento de datos: podría usarse como clasificador ligero para descartar o etiquetar muestras antes de pasarlas a un modelo mayor.
- Componente de un sistema multi-agente dentro del ecosistema Zils: la model card lo sitúa como "decision body" del pool d3-lite de la subnet 127, por lo que su uso previsto sería como pieza de decisión en ese entorno concreto.
- Evaluación comparativa de ajustes finos: sirve como referencia para estudiar cómo un finetune de Qwen3.5-0.8B se comporta en tareas de decisión frente al modelo base.
- Investigación sobre modelos pequeños especializados: útil para analizar el efecto de ajustes finos en modelos sub-1B, aunque la falta de documentación limita la reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,7 GB solo para pesos (coherente con el tamaño del repo de 1,7 GB); en cuantización de 8 bits, en torno a 0,9 GB; en 4 bits, alrededor de 0,5 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI serían viables, pero no hay confirmación de compatibilidad publicada ni pesos GGUF disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-d08a | 852.985.920 | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas sub-1B de decisión | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos de decisión comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, el objetivo de entrenamiento ni el formato de entrada/salida, lo que dificulta su uso reproducible.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no se recomienda su uso en producción sin una evaluación propia.
- Riesgo de alucinación: inherente a los modelos generativos de esta familia; no se documentan mitigaciones.
- Idiomas no especificados: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas usados en el ajuste fino.
- Contexto desconocido: se desconoce la ventana de contexto efectiva tras el finetune.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones del proyecto upstream indicadas en LICENSE y NOTICE.
- Adopción nula: cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Contexto de origen incierto: la referencia a "Zils subnet 127" no se explica en la documentación y podría implicar dependencias de un ecosistema concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-lite-d08a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
