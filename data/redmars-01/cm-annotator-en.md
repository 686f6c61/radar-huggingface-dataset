# redmars-01/cm-annotator-en

## Resumen

cm-annotator-en es un adaptador LoRA publicado por el usuario redmars-01 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su propósito es la anotación automática de metáforas conceptuales en textos en inglés, siguiendo el marco teórico de Lakoff y Johnson. El modelo está pensado para generar anotaciones estructuradas sobre corpus paralelos, lo que lo orienta a tareas de investigación en lingüística computacional más que a aplicaciones de producción general.

El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador LoRA de bajo rango sobre un modelo de 1.500 millones de parámetros. La información disponible no detalla el rango del adaptador, el número de tokens de entrenamiento ni la composición exacta del corpus de anotación. El acceso está restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.

La relevancia del modelo es acotada y especializada. No compite en benchmarks generales, sino que cubre una necesidad concreta: etiquetar expresiones metafóricas con categorías conceptuales de forma reproducible. Su licencia MIT facilita la reutilización en investigación, aunque el acceso gated añade una fricción operativa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) montado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. La adaptación de bajo rango congela los pesos del modelo base e incorpora matrices de rango reducido en determinadas capas, lo que explica el reducido tamaño del repositorio (0,1 GB) frente al modelo completo. No se especifica en la información disponible qué módulos se adaptaron ni el valor de rango utilizado.

Los datos de entrenamiento se orientan a anotación de metáforas conceptuales según la tradición lakoffiana, probablemente a partir de un corpus paralelo anotado. No se dispone de cifras sobre número de tokens, proporción de ejemplos positivos/negativos, ni sobre si se aplicaron técnicas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Anotación de metáforas conceptuales en texto en inglés, con etiquetado orientado al marco de Lakoff.
- Generación de anotaciones estructuradas sobre corpus paralelos.
- Generación de texto instructivo heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de instrucciones en formato chat (heredado del base Instruct).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Anotación de corpus lingüísticos: el adaptador permite etiquetar automáticamente expresiones metafóricas en grandes volúmenes de texto en inglés, reduciendo el coste frente a la anotación manual en proyectos de lingüística de corpus.
- Investigación en metáfora conceptual: útil para estudios que necesitan identificar sistemáticamente metáforas lakoffianas en textos y comparar su distribución entre subcorpus.
- Construcción de datasets paralelos: el modelo está entrenado para operar sobre corpus paralelos, por lo que encaja en pipelines de alineación y etiquetado de pares de textos.
- Preprocesamiento para análisis del discurso: integrable como paso previo en estudios de análisis crítico del discurso que requieran una capa de detección metafórica.
- Prototipado de anotadores especializados: al ser un LoRA pequeño sobre un modelo de 1,5B, puede desplegarse en entornos con recursos limitados para validar esquemas de anotación antes de escalar.
- Docencia y experimentación: sirve como ejemplo reproducible de ajuste fino con LoRA sobre Qwen2.5 para tareas de etiquetado estructurado en cursos de PLN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precisión completa (fp16) requiere aproximadamente 3 GB; en cuantización de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1 GB. Estas cifras son estimaciones para el modelo base y no están confirmadas para el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16 o cuantizado.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: el adaptador puede cargarse con la librería PEFT de Hugging Face sobre transformers; también es posible fusionarlo con el modelo base y exportarlo a GGUF para llama.cpp u Ollama, o servirlo con vLLM o TGI tras la fusión. No se documentan configuraciones específicas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| cm-annotator-en (este modelo) | 1,5B (base) + LoRA | no disponible | Anotación de metáforas conceptuales | MIT | Gated |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Abierto |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128.000 tokens | Instrucciones generales | Apache 2.0 | Abierto |
| Modelos de anotación lingüística especializados | Variable | Variable | Etiquetado de fenómenos lingüísticos | Variable | Variable |

La comparación directa con alternativas especializadas en anotación de metáforas no está disponible en la información proporcionada. Frente al modelo base, cm-annotator-en añade una capa de especialización a costa de perder generalidad y de un acceso restringido.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que complica la integración automatizada en pipelines.
- Idiomas: solo se declara inglés; su uso en castellano u otros idiomas no está validado.
- Especialización estrecha: el adaptador está entrenado para una tarea concreta y puede degradar el rendimiento general del modelo base en otras tareas.
- Riesgo de alucinación: como todo modelo generativo, puede producir anotaciones plausibles pero incorrectas; se recomienda validación humana en muestras.
- Sesgos: no se documentan análisis de sesgos; el corpus de entrenamiento podría introducir sesgos en la selección de metáforas o en la terminología lakoffiana empleada.
- Licencia MIT: permite uso comercial, pero el acceso gated y la falta de documentación sobre el corpus de entrenamiento pueden plantear dudas sobre la procedencia de los datos.
- Sin benchmarks: no hay evidencia publicada de calidad de anotación, por lo que la adopción en producción exige una evaluación propia.
- Fecha de creación futura (2026-11-08): dato que conviene verificar, ya que puede indicar una ficha incompleta o un error de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/redmars-01/cm-annotator-en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
