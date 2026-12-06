# ponzles/Agentic-Harness-Coder-LoRA-GGUF

## Resumen

Agentic-Harness-Coder-LoRA-GGUF es una distribución en formato GGUF de un modelo fusionado (merge) orientado a programación agéntica, publicado por el usuario ponzles en Hugging Face. El modelo parte de Qwen/Qwen3.8-27B y combina mediante fusión de pesos varias variantes derivadas: RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. El resultado se empaqueta en GGUF para su uso en llama.cpp y LM Studio.

El objetivo declarado por las etiquetas de la model card es el código agéntico en entornos de ingeniería de software y terminal, con énfasis en eficiencia de tokens y contexto largo. La ficha técnica del repositorio indica 1.400.733.696 parámetros en los pesos safetensors, un dato que entra en contradicción con la nomenclatura "27B" de los modelos base y que conviene tratar con cautela. El repositorio ocupa 9,6 GB.

La relevancia actual del modelo reside en su enfoque práctico: un artefacto GGUF listo para ejecución local en herramientas de inferencia habituales, con licencia Apache 2.0 y un pipeline declarado de image-text-to-text. No obstante, la información pública disponible es escasa y no incluye resultados de benchmarks ni detalles de entrenamiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (fusión de pesos con LoRAs y adaptadores); detalles internos no disponibles |
| Parametros totales | 1.400.733.696 según safetensors del repo; la nomenclatura de los modelos base indica 27B (dato contradictorio, no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las etiquetas mencionan "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF (las cuantizaciones concretas incluidas en el repo no se detallan en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); los modelos base se distribuyen presumiblemente en safetensors |
| Pipeline declarado | image-text-to-text |
| Repo size | 9,6 GB |
| Descargas / likes | 1029 / 3 |
| Fecha de creación / actualización | 2026-11-25 / 2026-12-04 |

## Arquitectura y entrenamiento

El modelo es un merge: se combinan los pesos de Qwen/Qwen3.8-27B con varias variantes especializadas (DaisyRose-27B, super-adapter, ThinkingCap, Swift-1.5 y Terse-Coder-LoRA). La model card no documenta la receta de fusión, los ratios de mezcla ni el método exacto (por ejemplo, SLERP, TIES o DARE). Tampoco se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

Las etiquetas sugieren un adaptador orientado a "harness" (arnés de agente) y eficiencia de tokens, pero no hay información técnica que permita verificar innovaciones como decodificación especulativa, atención lineal o modos de razonamiento extendido. La arquitectura subyacente se presume transformer denso, coherente con la familia Qwen, aunque no se confirma en la documentación disponible.

## Capacidades

- Generación de texto y código, con orientación declarada a tareas de ingeniería de software.
- Programación agéntica: las etiquetas indican soporte para flujos de agente y terminal.
- Eficiencia de tokens: etiqueta "token-efficiency", sin métricas publicadas que la cuantifiquen.
- Contexto largo: etiqueta "long-context", sin longitud concreta especificada.
- Pipeline image-text-to-text declarado, lo que sugiere entrada multimodal de imagen y texto, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no confirmado; la información no menciona etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Asistencia de programación en local: al distribuirse en GGUF, puede cargarse en llama.cpp o LM Studio para autocompletado y generación de código sin conexión, útil en entornos con requisitos de privacidad.
- Automatización de tareas de terminal: las etiquetas de agente y terminal sugieren su uso en scripts que interpretan comandos y proponen acciones, integrándose en arneses de agente personalizados.
- Refactorización asistida: el modelo puede emplearse para reescribir funciones y sugerir cambios en bases de código, aprovechando su orientación a ingeniería de software.
- Revisión de código en pipelines de CI: con un servidor de inferencia compatible con GGUF, podría incorporarse a comprobaciones automatizadas de estilo y errores, aunque sin benchmarks publicados la idoneidad en producción no está validada.
- Prototipado de agentes de codificación: sirve como base para experimentar con arneses agénticos y medir eficiencia de tokens en tareas multi-paso.
- Despliegue en estaciones de trabajo con GPU de consumo: el tamaño del repo (9,6 GB) sugiere que las cuantizaciones caben en GPUs de gama alta de consumo, lo que facilita pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo GGUF ocupa 9,6 GB, por lo que las cuantizaciones de menor precisión podrían caber en GPUs con 12-16 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del artefacto, GPUs de consumo de gama alta (por ejemplo, RTX 4090) serían candidatas, sin datos verificados.
- ¿Cabe en GPU de consumo? Probablemente en cuantizaciones bajas, pero no hay confirmación oficial.
- Opciones de despliegue: llama.cpp y LM Studio aparecen en las etiquetas; vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-Coder-LoRA-GGUF | 1.400.733.696 (safetensors) / nomenclatura 27B | no disponible | Apache 2.0 | GGUF | Merge de Qwen3.8-27B con LoRAs; sin benchmarks |
| Qwen/Qwen3.8-27B | 27B (según nomenclatura) | no disponible | no disponible | safetensors | Modelo base principal |
| Shockem/Qwen3.8-27b-Terse-Coder-LoRA | 27B (según nomenclatura) | no disponible | no disponible | no disponible | LoRA de código incluida en el merge |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27B (según nomenclatura) | no disponible | no disponible | no disponible | Variante con posible modo de razonamiento |

## Limitaciones y advertencias

- Inconsistencia de parámetros: los safetensors indican 1.400.733.696 parámetros, mientras que los modelos base se denominan 27B; conviene verificar el tamaño real antes de planificar el despliegue.
- Ausencia de benchmarks: no hay datos publicados que permitan evaluar su calidad frente a alternativas.
- Documentación escasa: no se detallan datos de entrenamiento, receta de fusión ni cuantizaciones incluidas.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación específica no puede acotarse.
- Sesgos: no documentados.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un merge conviene revisar las licencias de todos los modelos base.
- Producción: la falta de métricas de latencia, throughput y calidad desaconseja su uso en entornos críticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-Coder-LoRA-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- RadixArk/DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- harness-hub/Qwen3.8-27B-super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- bottlecapai/ThinkingCap-Qwen3.8-27B: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- ukisai/Swift-1.5-Qwen3.8-27b: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Shockem/Qwen3.8-27b-Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
