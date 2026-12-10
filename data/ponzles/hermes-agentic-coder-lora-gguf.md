# ponzles/Hermes-Agentic-Coder-LoRA-GGUF

## Resumen

Hermes-Agentic-Coder-LoRA-GGUF es un modelo de lenguaje publicado por el usuario ponzles en Hugging Face, distribuido en formato GGUF y orientado a tareas de programación agéntica, uso de terminal y eficiencia de tokens. Se trata de un merge de múltiples modelos derivados de la familia Qwen3.8-27B, combinando adaptadores LoRA y variantes especializadas como DaisyRose-27B, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b, Qwen3.8-27b-Terse-Coder-LoRA y el super-adapter de harness-hub. El resultado es un modelo único que integra las capacidades de razonamiento, codificación y adaptación a harness de sus componentes.

El modelo está etiquetado como image-text-to-text, lo que sugiere capacidades multimodales heredadas de la base Qwen3.8, aunque la información disponible no detalla el alcance exacto de dichas capacidades. Su enfoque declarado es el "agentic coding": ingeniería de software asistida, interacción con terminal, contexto largo y eficiencia en el consumo de tokens, lo que lo posiciona para flujos de trabajo de agentes autónomos y asistentes de código.

La relevancia actual del modelo radica en su empaquetado en GGUF para su uso con llama.cpp y LM Studio, lo que facilita el despliegue local en hardware de consumo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. No obstante, la información pública es escasa: no se detallan composición del dataset, número de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, merge de LoRA y modelos) |
| Parametros totales | 1.400.733.696 (dato real de safetensors; el nombre del modelo sugiere 27B, discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta "long-context" sugiere ventana extendida, sin cifra concreta) |
| Tipos de cuantizacion | GGUF (niveles especificos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,6 GB) |

## Arquitectura y entrenamiento

El modelo es un merge de varios componentes: Qwen/Qwen3.8-27B como base principal, junto con RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. La relación declarada es "merge", lo que implica una combinación de pesos (posiblemente mediante técnicas como SLERP, TIES o DARE) para fusionar las capacidades de cada variante en un único conjunto de pesos. No se especifica la metodología exacta de merge ni los hiperparámetros empleados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La etiqueta "harness-adapter" sugiere que parte del entrenamiento se orientó a la adaptación a harnesses de evaluación o entornos de agente, y "token-efficiency" indica una optimización para reducir el consumo de tokens en tareas de codificación. La arquitectura subyacente es la de Qwen3.8-27B, presumiblemente un transformer decoder-only, aunque no se detallan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredado de la base Qwen3.8-27B.
- Codificación y ingeniería de software: el modelo está especializado en tareas de programación, incluyendo generación, revisión y depuración de código.
- Uso de terminal y entornos de línea de comandos: la etiqueta "terminal" indica capacidad para interactuar con shells y ejecutar comandos en flujos agénticos.
- Codificación agéntica: soporte para razonamiento multi-paso y ejecución de tareas autónomas de software.
- Eficiencia de tokens: optimizado para reducir el consumo de tokens en contextos de codificación, según la etiqueta "token-efficiency".
- Contexto largo: etiqueta "long-context" sin cifra concreta disponible.
- Capacidades multimodales: el pipeline image-text-to-text sugiere entrada de imagen y texto, aunque no se detalla el alcance.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de codificación en local: el modelo puede desplegarse con llama.cpp o LM Studio en hardware de consumo gracias a su formato GGUF, permitiendo autocompletado y generación de código sin conexión a servicios en la nube.
- Agente autónomo de terminal: integrado en un harness agéntico, puede ejecutar comandos, interpretar salidas y encadenar pasos para tareas como instalación de dependencias, ejecución de tests o gestión de repositorios.
- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y generar informes de revisión, aprovechando su especialización en ingeniería de software y su eficiencia de tokens para procesar múltiples archivos.
- Refactorización asistida: con su capacidad de contexto largo, puede manejar módulos extensos y proponer refactorizaciones coherentes en varios archivos.
- Generación de documentación técnica: a partir de código fuente y comentarios, el modelo puede producir documentación estructurada, aprovechando su entrenamiento en tareas de software.
- Depuración interactiva: el modelo puede analizar trazas de error y sugerir correcciones, integrándose en entornos de desarrollo o como parte de un agente de soporte.
- Automatización de tareas de mantenimiento: scripts de migración, actualización de dependencias o limpieza de código, ejecutados por un agente que utiliza el modelo para decidir acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repo GGUF ocupa 9,6 GB, lo que sugiere que las cuantizaciones más bajas (Q4_K_M o similares) podrían caber en GPUs con 12-16 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repo, una RTX 4090 (24 GB) o A100/H100 serían adecuadas para cuantizaciones mayores, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en GPUs con al menos 12 GB de VRAM para cuantizaciones agresivas, sin confirmación oficial.
- Opciones de despliegue: llama.cpp y LM Studio (mencionados en las etiquetas). Otras opciones como vLLM u Ollama no se confirman.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hermes-Agentic-Coder-LoRA-GGUF | 1.400.733.696 (safetensors) / nombre sugiere 27B | no disponible | Apache 2.0 | GGUF | Merge de LoRA y modelos Qwen3.8-27B |
| Qwen/Qwen3.8-27B | 27B (según nombre) | no disponible | no disponible | no disponible | Base principal del merge |
| Shockem/Qwen3.8-27b-Terse-Coder-LoRA | 27B (según nombre) | no disponible | no disponible | no disponible | Componente del merge, especializado en código |
| bottlecapai/ThinkingCap-Qwen3.8-27B | 27B (según nombre) | no disponible | no disponible | no disponible | Componente del merge, orientado a razonamiento |

La comparativa es limitada porque no se dispone de datos de rendimiento ni de especificaciones completas de los modelos base. No se conocen alternativas directas con las mismas características de merge y formato GGUF.

## Limitaciones y advertencias

- Discrepancia en el número de parámetros: el dato real de safetensors (1.400.733.696) no coincide con el nombre del modelo (27B), lo que genera incertidumbre sobre el tamaño real y los requisitos de hardware.
- Información incompleta: no se detallan datos de entrenamiento, benchmarks, idiomas ni contexto, lo que dificulta una evaluación rigurosa.
- Riesgo de alucinación: inherente a los modelos de lenguaje, especialmente en tareas de codificación donde puede generar APIs o funciones inexistentes.
- Sesgos: no documentados, pero heredados de los datos de entrenamiento de los modelos base.
- Limitaciones de contexto e idioma: no disponibles; la etiqueta "long-context" no especifica la ventana real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base subyacentes podrían tener condiciones adicionales no reflejadas en esta ficha.
- Uso en producción: la falta de benchmarks y de documentación técnica desaconseja su adopción en entornos críticos sin una evaluación previa.
- El modelo es un merge no oficial: la calidad y coherencia del merge no están validadas por el equipo original de Qwen.

## Enlaces

- [Hugging Face: ponzles/Hermes-Agentic-Coder-LoRA-GGUF](https://huggingface.co/ponzles/Hermes-Agentic-Coder-LoRA-GGUF)
- [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [RadixArk/DaisyRose-27B](https://huggingface.co/RadixArk/DaisyRose-27B)
- [harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
- [bottlecapai/ThinkingCap-Qwen3.8-27B](https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B)
- [ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
- [Shockem/Qwen3.8-27b-Terse-Coder-LoRA](https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA)
