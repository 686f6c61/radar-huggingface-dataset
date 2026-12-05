# vikhanglam625/vn-land-counsel-adapters

## Resumen

VN Land Counsel Adapters es una colección de adaptadores LoRA de ajuste supervisado (SFT) orientados a construir un sistema de RAG agéntico para consultas sobre derecho inmobiliario y de tierras de Vietnam. El modelo no es un modelo generativo completo, sino un conjunto de adaptadores PEFT que se montan sobre modelos base de la familia Qwen3 (Qwen3-4B y Qwen3-8B) para especializar cada etapa del pipeline: extracción de hechos, planificación de cuestiones jurídicas, revisión del plan y verificación de afirmaciones.

El autor es vikhanglam625, que publica el repositorio junto con el código del proyecto en GitHub y un almacén de recuperación en Hugging Face. El paquete incluye siete adaptadores diferenciados, cada uno con su propio esquema de entrada y salida (campos `facts`, `issues`, `issue_replacements`, `decisions`), lo que lo convierte en un ejemplo concreto de diseño modular de agentes jurídicos con modelos pequeños.

Su relevancia actual radica en que demuestra cómo un modelo base de 4B-8B parámetros puede especializarse en tareas jurídicas de un dominio muy concreto (derecho de tierras vietnamita) mediante LoRA, manteniendo el coste de inferencia bajo. El repositorio contiene tanto pesos en safetensors como conversiones a GGUF para llama.cpp, y el total de parámetros reales del conjunto de adaptadores asciende a 43.646.976.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers Qwen3 (adaptadores SFT) |
| Parámetros totales | 43.646.976 (suma de los adaptadores del repo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3) |
| Tipos de cuantización | GGUF (carpeta `gguf/`); safetensors para PEFT |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF, LoRA (PEFT) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo monolítico, sino un conjunto de adaptadores LoRA de bajo rango que se cargan sobre Qwen3-4B o Qwen3-8B según la tarea. La relación con el modelo base es de tipo `adapter`, y la librería declarada es `peft`. Cada adaptador se ha entrenado con SFT sobre un esquema de entrada/salida propio, lo que implica que el prompt de entrenamiento y el formato de los campos de salida son específicos de cada submodelo y no intercambiables entre sí.

Los adaptadores cubiertos son: extracción de hechos (`fact_qwen3_8b_lora`), planificación con Qwen3-4B (`planner_qwen3_4b_lora`) y Qwen3-8B (`planner_qwen3_8b_lora`), una variante de planificación entrenada con un conjunto SFT de 3000 ejemplos (`planner_qwen3_8b_sft_3000_candidate`), revisión local de cuestiones (`planner_revise_qwen3_8b_lora`), revisión completa del plan tras auditoría (`planner_full_revise_qwen3_8b_lora`) y verificación de afirmaciones (`claim_verifier_qwen3_8b_lora`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción estructurada de hechos jurídicos a partir de texto en vietnamita (campo `facts`).
- Planificación de cuestiones jurídicas relevantes para un caso de disputa de tierras (campo `issues`).
- Revisión y sustitución de cuestiones concretas identificadas en una auditoría (`issue_replacements`).
- Revisión completa del plan de cuestiones tras una ronda de auditoría (campo `issues`).
- Verificación de afirmaciones o decisiones jurídicas con salida estructurada (`decisions`).
- Integración en pipelines de RAG agéntico con recuperación sobre un almacén de documentos legales.
- Soporte de tool calling y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: limitadas al vietnamita según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia jurídica en disputas de tierras: el adaptador de extracción de hechos convierte la narración del cliente en un conjunto estructurado de hechos (`facts`) que alimenta las etapas posteriores del pipeline.
- Planificación de la estrategia jurídica: el adaptador planner genera la lista de cuestiones (`issues`) que deben resolverse, actuando como esqueleto del razonamiento del agente.
- Auditoría y corrección del plan: el adaptador de revisión completa (`planner_full_revise`) reescribe el plan de cuestiones tras una ronda de verificación, útil en flujos con control de calidad humano.
- Verificación de afirmaciones: el adaptador `claim_verifier` clasifica las afirmaciones del expediente en `decisions`, reduciendo el riesgo de que el agente dé por válidas conclusiones no sustentadas.
- Construcción de un sistema RAG agéntico completo: combinando los adaptadores con el almacén de recuperación publicado (`dataset-luat-dat-dai-tranh-chap`) se puede montar un asistente que consulte normativa y jurisprudencia vietnamita antes de responder.
- Despliegue ligero en producción: al ser LoRA sobre Qwen3-4B/8B, el sistema puede servirse con llama.cpp o PEFT en GPUs de consumo, lo que abarata el coste frente a modelos jurídicos de mayor tamaño.
- Prototipado e investigación: el repositorio sirve como referencia reproducible de cómo descomponer una tarea jurídica compleja en subagentes especializados con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza a una sección de evaluación en el repositorio de GitHub, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica para los adaptadores; depende del modelo base. Como referencia orientativa, Qwen3-4B en FP16 requiere aproximadamente 8 GB y Qwen3-8B en FP16 en torno a 16 GB, a lo que se suma el adaptador (pequeño, ~44M parámetros en total).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los modelos base, una RTX 4090 (24 GB) o A100/H100 son opciones razonables para FP16; GPUs de 8-12 GB pueden servir para Qwen3-4B cuantizado.
- Cabe en GPU de consumo: probablemente sí para Qwen3-4B en cuantización GGUF; para Qwen3-8B en cuantización de 4-8 bits también es viable en GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp (carpeta `gguf/`), PEFT (carpeta `hf_adapter/`), y los runners descritos en el README del proyecto en GitHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VN Land Counsel Adapters | 43,6M (adaptadores LoRA) | heredado de Qwen3 | no disponible | Adaptadores jurídicos vietnamitas sobre Qwen3 |
| Qwen3-4B / Qwen3-8B (base) | 4B / 8B | no disponible | no disponible | Modelos generalistas multilingües |
| Adaptadores LoRA legales genéricos | variable | variable | variable | Especialización jurídica sin pipeline agéntico |

La comparativa con alternativas específicas de derecho vietnamita no está disponible en la información proporcionada. La diferencia principal frente a un LoRA legal genérico es la descomposición en etapas (hechos, plan, revisión, verificación) con esquemas de salida diferenciados.

## Limitaciones y advertencias

- El repositorio contiene múltiples adaptadores; al cargar con PEFT es imprescindible seleccionar el subdirectorio correcto, ya que cada uno tiene su propio prompt y esquema.
- El adaptador de planificación SFT 3000 usa un prompt y esquema distintos de los planners 4B y 8B anteriores; no son intercambiables.
- El adaptador de revisión local (`planner_revise`) devuelve `issue_replacements` y no tiene callsite en el PlannerEngine actual, según el propio autor.
- La entrada SFT de Full Revise incluye `REQUEST ANCHORS`, pero la función de construcción de entrada actual no envía ese bloque; los ejemplos de la model card son etiquetas del conjunto de entrenamiento, no evaluaciones de razonamiento nuevas.
- El modelo está entrenado únicamente en vietnamita, por lo que su uso en castellano u otros idiomas no está soportado.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinación jurídica: al ser adaptadores SFT sobre modelos pequeños, las salidas estructuradas pueden contener hechos o cuestiones inventadas; se recomienda validación humana y recuperación documental obligatoria.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está cuantificado.
- El dominio es muy específico (derecho de tierras vietnamita); fuera de ese ámbito el modelo no aporta ventaja frente a su base.

## Enlaces

- Hugging Face: https://huggingface.co/vikhanglam625/vn-land-counsel-adapters
- Repositorio de código y evaluación: https://github.com/vikhang-lam/VN-Land-Counsel
- Almacén de recuperación (dataset): https://huggingface.co/datasets/vikhanglam625/dataset-luat-dat-dai-tranh-chap
