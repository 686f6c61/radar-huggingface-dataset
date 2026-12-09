# ponzles/Agentic-Harness-Coder-LoRA-GGUF

## Resumen

Agentic-Harness-Coder-LoRA-GGUF es un modelo derivado de la familia Qwen3.8, publicado por el usuario ponzles en Hugging Face. No se trata de un entrenamiento desde cero, sino de un merge de LoRAs y adaptadores sobre Qwen/Qwen3.8-27B, combinando seis contribuciones distintas (DaisyRose-27B, el super-adapter de harness-hub, ThinkingCap-Qwen3.8-27B, Swift-1.5-Qwen3.8-27b y el Terse-Coder-LoRA de Shockem). El objetivo declarado por el autor es el coding agéntico: uso en terminal, eficiencia de tokens y contexto largo.

El modelo se distribuye en formato GGUF, lo que lo orienta a inferencia local con llama.cpp y LM Studio. La model card está construida como una página HTML con temática de "mission control" y contiene fundamentalmente tablas de especificaciones y diagramas de arquitectura del harness, más que una descripción narrativa del entrenamiento.

Un dato importante a tener en cuenta: la metadata de safetensors indica 1.400.733.696 parámetros totales, una cifra incompatible con el nombre "27B" que aparece en los modelos base. Esta discrepancia no queda explicada en la información disponible y conviene tratarla con cautela antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8 (merge de LoRAs y adaptadores); detalles de atención y capas no disponibles |
| Parametros totales | 1.400.733.696 según safetensors (la nomenclatura de los modelos base indica "27B"; discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context" como tag, sin cifra) |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones en formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; los modelos base son safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de múltiples adaptadores LoRA sobre Qwen/Qwen3.8-27B. Los componentes declarados son RadixArk/DaisyRose-27B, harness-hub/Qwen3.8-27B-super-adapter, bottlecapai/ThinkingCap-Qwen3.8-27B, ukisai/Swift-1.5-Qwen3.8-27b y Shockem/Qwen3.8-27b-Terse-Coder-LoRA. La relación declarada en la metadata es `merge`, es decir, los pesos se combinan sin un entrenamiento adicional documentado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card se centra en describir el "harness" (el entorno de ejecución agéntica) mediante diagramas y tablas de especificaciones, no en el proceso de entrenamiento. El tag "token-efficiency" sugiere que parte del ajuste busca reducir el consumo de tokens en tareas de coding, pero no se aportan métricas que lo cuantifiquen.

## Capacidades

- Generación de código orientada a ingeniería de software: el modelo está etiquetado como "coding" y "software-engineering".
- Coding agéntico: soporte declarado para flujos multi-paso y uso en terminal ("terminal", "agentic", "agentic-coding").
- Eficiencia de tokens: tag "token-efficiency", orientado a reducir el coste por tarea en pipelines agénticos.
- Contexto largo: tag "long-context", aunque sin cifra concreta de ventana.
- Adaptador de harness: tag "harness-adapter", pensado para integrarse en un entorno de ejecución agéntica.
- Procesamiento image-text-to-text: el pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada imagen y texto, si bien no se detalla su alcance.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de coding en terminal: el modelo está diseñado para operar dentro de un harness agéntico que ejecuta comandos y edita ficheros; su orientación a "terminal" y "agentic-coding" lo hace adecuado para tareas de refactorización y corrección de errores en línea de comandos.
- Automatización de tareas de ingeniería de software: generación de parches, escritura de tests y revisión de código en pipelines, aprovechando la eficiencia de tokens para reducir el coste por iteración.
- Agentes multi-paso con contexto largo: para tareas que requieren mantener el estado de un repositorio o de una sesión de depuración prolongada, aunque la ventana concreta no está documentada y debe verificarse.
- Despliegue local con llama.cpp o LM Studio: al distribuirse en GGUF, permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, útil para equipos que necesitan privacidad del código.
- Prototipado de flujos agénticos: el tag "harness-adapter" sugiere su uso como componente de un entorno de agentes configurable, para experimentar con distintos adaptadores de ejecución.
- Tareas multimodales básicas: dado el pipeline image-text-to-text, podría emplearse para interpretar capturas de pantalla o diagramas junto a instrucciones de código, aunque la información sobre esta capacidad es mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Con 1.400 millones de parámetros según safetensors, una cuantización Q4 requeriría del orden de 1 GB; si el modelo real fuese de 27B, una Q4 necesitaría aproximadamente 16-18 GB. La discrepancia entre ambas cifras impide dar una estimación fiable.
- GPU recomendadas: no disponible. Depende del tamaño real del modelo, que no está confirmado.
- GPU de consumo: no confirmado. Si el modelo es de ~1,4B, cabría en cualquier GPU de consumo moderna; si es de 27B, requeriría GPUs de 24 GB o superiores en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp y LM Studio (declarados en los tags). vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agentic-Harness-Coder-LoRA-GGUF | 1,4B según safetensors (nombre "27B" en bases) | no disponible | apache-2.0 | GGUF | Merge de LoRAs sobre Qwen3.8 |
| Qwen/Qwen3.8-27B | 27B (por nomenclatura) | no disponible | no disponible | safetensors | Modelo base principal |
| Shockem/Qwen3.8-27b-Terse-Coder-LoRA | 27B (por nomenclatura) | no disponible | no disponible | no disponible | Uno de los adaptadores fusionados |

La comparativa con alternativas de la misma categoría (modelos de coding agéntico) no está disponible en la información proporcionada. Los únicos puntos de referencia son los propios modelos base del merge, cuyas fichas técnicas no se han consultado.

## Limitaciones y advertencias

- Discrepancia de tamaño: la metadata de safetensors indica 1.400.733.696 parámetros, mientras que todos los modelos base se denominan "27B". Esta inconsistencia no está explicada y debe resolverse antes de planificar el despliegue.
- Falta de documentación de entrenamiento: no se detallan datos, tokens, ni metodología de merge, lo que dificulta evaluar la calidad y reproducibilidad.
- Sin benchmarks: no hay resultados publicados que permitan comparar su rendimiento real frente a alternativas.
- Idiomas no especificados: no se indica qué idiomas soporta, por lo que el rendimiento en castellano es incierto.
- Contexto no cuantificado: el tag "long-context" no va acompañado de una cifra de ventana.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica disponible.
- Sesgos: no documentados.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base y adaptadores fusionados, que no se detallan en la información disponible.
- Naturaleza del merge: al combinar múltiples LoRAs sin evaluación publicada, el comportamiento resultante puede degradarse en tareas no cubiertas por los adaptadores.

## Enlaces

- [Hugging Face: ponzles/Agentic-Harness-Coder-LoRA-GGUF](https://huggingface.co/ponzles/Agentic-Harness-Coder-LoRA-GGUF)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Adaptador: RadixArk/DaisyRose-27B](https://huggingface.co/RadixArk/DaisyRose-27B)
- [Adaptador: harness-hub/Qwen3.8-27B-super-adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)
- [Adaptador: bottlecapai/ThinkingCap-Qwen3.8-27B](https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B)
- [Adaptador: ukisai/Swift-1.5-Qwen3.8-27b](https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b)
- [Adaptador: Shockem/Qwen3.8-27b-Terse-Coder-LoRA](https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA)
