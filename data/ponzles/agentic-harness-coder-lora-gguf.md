# ponzles/Agentic-Harness-Coder-LoRA-GGUF

## Resumen

Agentic-Harness-Coder-LoRA-GGUF es una distribución en formato GGUF de un modelo fusionado (merge) orientado a programación agéntica, publicado por el usuario ponzles en Hugging Face. No se trata de un modelo entrenado desde cero, sino de la combinación de seis modelos y adaptadores derivados de la familia Qwen3.8-27B: el modelo base Qwen/Qwen3.8-27B, RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. El objetivo declarado es mejorar el comportamiento del modelo en tareas de ingeniería de software, uso de terminal y flujos agénticos de múltiples pasos, con énfasis en la eficiencia de tokens.

La ficha de Hugging Face declara el pipeline image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla el entrenamiento multimodal. El repositorio ocupa 9,6 GB y acumula 797 descargas y 3 likes en el momento de la consulta, con licencia Apache 2.0. La información técnica publicada es escasa: no se documentan la longitud de contexto efectiva, los idiomas soportados ni los resultados de benchmarks.

El dato de parámetros es contradictorio: el campo de safetensors indica 1.400.733.696 parámetros, mientras que la nomenclatura de los modelos base apunta a la familia Qwen3.8-27B. Esta discrepancia debe tratarse con cautela y verificarse antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, según los modelos base declarados); detalles no disponibles |
| Parámetros totales | 1.400.733.696 según safetensors; la nomenclatura de los modelos base indica 27B (dato contradictorio, no verificado) |
| Parámetros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible (la etiqueta "long-context" sugiere ventana extendida, sin cifra publicada) |
| Tipos de cuantización | GGUF (niveles concretos no especificados en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio orientado a llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento nuevo. Combina el modelo base Qwen/Qwen3.8-27B con cinco artefactos adicionales: DaisyRose-27B, el super-adapter de harness-hub, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b y el LoRA Terse-Coder de Shockem. La relación declarada en la model card es `merge`, y las etiquetas incluyen `lora`, `merge` y `harness-adapter`, lo que indica que parte del material fusionado son adaptadores de bajo rango orientados a comportamiento agéntico y a la concisión en la generación de código.

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la técnica exacta de fusión (por ejemplo, SLERP, TIES o DARE) ni los hiperparámetros empleados. La model card se limita a una presentación visual con metadatos y etiquetas temáticas (coding, agentic-coding, software-engineering, terminal, token-efficiency); el contenido técnico sustantivo no está disponible en la información proporcionada.

## Capacidades

- Generación de código y asistencia en tareas de ingeniería de software, según las etiquetas `coding` y `software-engineering`.
- Comportamiento agéntico y razonamiento multi-paso, indicado por las etiquetas `agentic` y `agentic-coding`.
- Interacción con terminal y entornos de línea de comandos (etiqueta `terminal`).
- Eficiencia de tokens en la generación (etiqueta `token-efficiency`, coherente con el LoRA Terse-Coder fusionado).
- Procesamiento de contexto largo (etiqueta `long-context`; longitud concreta no disponible).
- Capacidades image-text-to-text declaradas en el pipeline, presumiblemente heredadas del modelo base; sin documentación específica.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de codificación en el IDE: el modelo puede integrarse mediante llama.cpp o LM Studio para autocompletado y generación de funciones, aprovechando el sesgo hacia respuestas concisas del LoRA Terse-Coder para reducir el consumo de tokens en cada sugerencia.
- Automatización de tareas de terminal: con la etiqueta `terminal` y el enfoque agéntico, encaja en flujos que traducen instrucciones en lenguaje natural a comandos de shell y secuencias de diagnóstico, siempre con supervisión humana por el riesgo de ejecución destructiva.
- Refactorización guiada por agentes: el modelo puede operar en bucles de múltiples pasos que leen archivos, proponen parches y verifican resultados, apoyándose en la orientación a eficiencia de tokens para mantener contextos largos manejables.
- Revisión de código en pipelines de CI: integrado como paso de análisis, puede generar comentarios de revisión y detectar patrones problemáticos; requiere validación previa del rendimiento real, no documentado.
- Prototipado rápido en local: al distribuirse en GGUF, permite probar un modelo de la familia Qwen3.8-27B en estaciones de trabajo con GPU de consumo mediante cuantización, sin depender de APIs externas.
- Experimentación en investigación sobre merges y adaptadores: sirve como caso de estudio de fusión de LoRA y adaptadores de harness sobre un mismo modelo base, útil para quienes investigan técnicas de composición de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Si el modelo efectivo corresponde a la familia 27B, una cuantización Q4 requeriría del orden de 16-18 GB de VRAM; si el dato de safetensors (1,4B) fuera el correcto, cabría en GPUs de consumo con 8 GB o menos. La discrepancia impide dar una cifra fiable.
- GPU recomendadas: no disponibles en la información proporcionada. Para un modelo de 27B en cuantización alta serían necesarias A100 40/80 GB, H100 o varias RTX 4090/3090; para un modelo de 1,4B bastaría una RTX 3060 o superior.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) si el modelo es de 27B en Q4; seguro en GPUs de 8-12 GB si el modelo es de 1,4B.
- Despliegue: llama.cpp y LM Studio están explícitamente soportados según las etiquetas; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-Coder-LoRA-GGUF | 1,4B según safetensors / 27B según nomenclatura (no verificado) | no disponible | Apache 2.0 | GGUF | Merge de seis artefactos sobre Qwen3.8-27B |
| Qwen/Qwen3.8-27B (modelo base) | 27B (según nombre) | no disponible | no disponible en esta ficha | safetensors y derivados | Base del merge; comportamiento original sin adaptadores |
| Shockem/Qwen3.8-27b-Terse-Coder-LoRA | 27B (según nombre) | no disponible | no disponible en esta ficha | LoRA | Adaptador de concisión en código, uno de los componentes del merge |
| harness-hub/Qwen3.8-27B-super-adapter | 27B (según nombre) | no disponible | no disponible en esta ficha | adaptador | Adaptador de harness agéntico, componente del merge |

Los datos de rendimiento comparado no están disponibles.

## Limitaciones y advertencias

- Inconsistencia crítica en el número de parámetros: safetensors declara 1.400.733.696, mientras que todos los modelos base referenciados llevan "27B" en el nombre. Verificar los pesos reales antes de planificar el despliegue.
- Ausencia total de benchmarks: no hay evidencia publicada de que el merge mejore a los componentes individuales; los merges pueden degradar capacidades por interferencia de pesos.
- Model card sin contenido técnico sustantivo: no se documentan datos de entrenamiento, hiperparámetros de fusión ni metodología de evaluación.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en tareas de código donde una sugerencia incorrecta puede introducir vulnerabilidades.
- Ejecución de comandos de terminal: el uso agéntico en entornos reales exige sandboxing y supervisión humana para evitar acciones destructivas.
- Idiomas y cobertura multilingüe no documentados; no asumir buen rendimiento en castellano sin evaluación previa.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base y adaptadores fusionados deben verificarse individualmente, ya que un merge puede heredar restricciones de sus componentes.
- Sesgos conocidos: no documentados en la información disponible.
- Contexto largo anunciado por etiqueta pero sin cifra verificable; no planificar arquitecturas que dependan de ventanas específicas sin medirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ponzles/Agentic-Harness-Coder-LoRA-GGUF
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.8-27B
- Componente DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Componente super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Componente ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Componente Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Componente Terse-Coder-LoRA: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
