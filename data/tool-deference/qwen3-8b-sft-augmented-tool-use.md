# Tool-Deference/Qwen3-8B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-8B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16, derivado del modelo base Qwen/Qwen3-8B. Lo publica el proyecto Tool-Deference, cuyo objetivo declarado es estudiar si los modelos de lenguaje ceden (defer) ante respuestas incorrectas de herramientas. El modelo cuenta con 8.190.735.360 parametros y un tamano de repositorio de 16,4 GB en formato safetensors.

El ajuste se realizo sobre el dataset Tool-Deference/dolci-tool-use-10k-augmented, compuesto por 10.000 trayectorias que incluyen 1.608 ejemplos con respuestas de herramienta corruptas (1.366 corrupciones deterministas de tipo oraculo y 242 corrupciones de busqueda web generadas por un LLM) y 8.392 filas limpias sin modificar. El entrenamiento empleo una epoca, 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, learning rate de 1e-5 con scheduler coseno, FlashAttention 2 y FSDP2 sobre 2 GPU.

Es relevante ahora porque aborda un problema especifico y poco estudiado en sistemas de agentes y tool calling: la tendencia de los modelos a aceptar respuestas erroneas de herramientas en lugar de detectarlas o corregirlas. El modelo se distribuye como checkpoint consolidado (no estado de entrenamiento shardeado) e incluye tokenizer y chat template.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia usada en el entrenamiento; el contexto nativo del base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | BF16 (checkpoint publicado en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 16,4 GB); libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y conserva su arquitectura transformer densa. El ajuste fue de parametros completos (full-parameter SFT) en BF16, sin packing, con microbatch de 1 por GPU y acumulacion de gradiente de 8 pasos, lo que da un batch efectivo de 16. Se uso FlashAttention 2 para la atencion, FSDP2 con sharding completo sobre 2 GPU, activation checkpointing de FSDP, weight decay de 0,1 y semilla 42. El entrenamiento consistio en 1 epoca y 625 pasos de optimizador sobre 10.000 ejemplos.

La innovacion tecnica del proyecto no reside en la arquitectura, sino en la composicion del dataset: 1.608 de las 10.000 trayectorias incorporan respuestas de herramienta incorrectas (1.366 corrupciones deterministas de oraculo y 242 corrupciones de busqueda web generadas por LLM), mientras que las 8.392 restantes permanecen limpias. El objetivo es dotar al modelo de capacidad para detectar y manejar respuestas erroneas de herramientas, un comportamiento evaluado bajo el concepto de "tool deference". El checkpoint se publica consolidado, con tokenizer y chat template incluidos.

## Capacidades

- Generacion de texto conversacional en formato chat (chat template incluido).
- Tool calling y function calling, capacidad reforzada por el ajuste sobre trayectorias de uso de herramientas.
- Manejo de respuestas de herramienta incorrectas o corruptas: el modelo ha sido entrenado con ejemplos de oraculo corrupto y busqueda web corrupta para estudiar y mitigar la deferencia ante errores.
- Razonamiento multi-paso en trayectorias de agente, dado que el dataset de entrenamiento se compone de trayectorias de tool use.
- Capacidades heredadas de Qwen3-8B (el modelo base soporta razonamiento, codigo y matematicas, aunque la model card no detalla evaluaciones especificas de este checkpoint).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible (la model card no menciona etiquetas think para este checkpoint).

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como sujeto de estudio para medir cuanto cede un LLM ante respuestas erroneas de herramientas, comparando su comportamiento con el del base Qwen3-8B antes del SFT.
- Construccion de agentes robustos ante fallos de API: en pipelines donde una herramienta puede devolver datos corruptos o alucinados (por ejemplo, busquedas web), el modelo puede usarse para evaluar estrategias de verificacion y correccion de respuestas.
- Evaluacion de sistemas de tool calling en produccion: como checkpoint de referencia para construir baterias de pruebas que inyectan errores controlados en las respuestas de herramientas y miden la tasa de deferencia del modelo.
- Generacion de trayectorias sinteticas de agente: el modelo puede generar conversaciones multi-turno con llamadas a herramientas para alimentar datasets de entrenamiento o evaluacion.
- Asistente conversacional con acceso a herramientas: para prototipos de asistencia donde se requiere invocar funciones externas y manejar resultados potencialmente inconsistentes.
- Analisis comparativo de tecnicas de SFT: al publicarse la receta completa (hiperparametros, dataset, codigo), se usa como baseline reproducible para estudiar el efecto de datos aumentados con corrupciones en el comportamiento de deferencia.
- Formacion e investigacion academica: como ejemplo documentado de ajuste fino completo con FSDP2 y FlashAttention 2 sobre un modelo de 8B, replicable con el codigo del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K ni metricas de tool deference) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 20-24 GB de VRAM para secuencias largas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para inferencia comoda en BF16; para cuantizacion a 8 bits o 4 bits (no documentada por el autor, pero aplicable con herramientas estandar) podria caber en GPUs de 12-16 GB.
- GPU de consumo: en BF16 no cabe en GPUs de 8-12 GB; con cuantizacion GGUF de 4-5 bits (generada por el usuario, no publicada por el autor) seria viable en RTX 3090/4090 de 24 GB y, con cuantizaciones mas agresivas, en GPUs de 16 GB.
- Opciones de despliegue: transformers (soporte oficial documentado), text-generation-inference (tag text-generation-inference en el Hub), endpoints compatibles; llama.cpp/Ollama requeririan conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento: la receta uso 2 GPU con FSDP2 y activation checkpointing para el ajuste completo en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SFT-Augmented-Tool-Use | 8,19B | 4.096 tokens (entrenamiento) | SFT completo sobre Qwen3-8B con datos de tool use aumentados con corrupciones | No disponible | Hugging Face, safetensors |
| Qwen/Qwen3-8B (base) | 8,19B | No disponible en esta ficha | Modelo base generalista con soporte de tool calling | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | No disponible | No disponible | Variantes del mismo estudio de tool deference | No disponible | Coleccion en Hugging Face |

La comparativa con alternativas de la misma categoria (modelos de 8B orientados a tool calling) no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3-8B, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del checkpoint ni las restricciones de uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3-8B antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue especifica de este checkpoint.
- Contexto de entrenamiento limitado a 4.096 tokens: las trayectorias mas largas pueden degradar el rendimiento; no se documenta el contexto nativo efectivo tras el ajuste.
- Riesgo de alucinacion: como cualquier LLM de 8B, puede generar contenido incorrecto; el entrenamiento con respuestas corruptas busca mejorar la deteccion de errores de herramientas, pero no garantiza eliminar la deferencia ni la alucinacion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Modelo de investigacion: el checkpoint esta disenado para estudiar tool deference; no hay evaluaciones de produccion publicadas que respalden su uso en entornos criticos.
- Datos de benchmarks ausentes: no hay metricas publicadas que permitan estimar su rendimiento frente al base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado.
- La busqueda web realizada devolvio resultados sobre la banda de rock Tool, sin relacion con el modelo; no hay informacion adicional verificable fuera del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-8B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
