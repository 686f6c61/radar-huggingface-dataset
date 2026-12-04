# Terexitarius2/more-qwen-grpo

## Resumen

more-qwen-grpo es un adaptador LoRA sin fusionar (unmerged) resultado del entrenamiento con GRPO (Group Relative Policy Optimization) sobre el modelo Terexitarius2/more-qwen-sft-merged, que a su vez deriva de Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario Terexitarius2 como artefacto de la competicion White Circle Halo Competition, en la pista de post-entrenamiento (ft-hf), y corresponde al checkpoint-400 de la ejecucion principal de GRPO.

El adaptador emplea rango 64, alpha 128 y ataca las proyecciones q/k/v/o del transformer base. Su proposito es afinar el comportamiento del modelo SFT mediante refuerzo con recompensa objetiva, en concreto sobre una tarea de asignacion (allocation) evaluada con un oraculo exacto. Segun la model card, la version fusionada del adaptador alcanzo un objetivo medio de 1.000000 (72/72 exact-oracle) frente a 0.301481 del modelo base en la evaluacion oficial.

Es relevante como ejemplo reproducible de un pipeline completo de post-entrenamiento (SFT seguido de GRPO con LoRA) sobre un modelo pequeno de 4B parametros, con codigo y datos publicados. No obstante, se trata de un artefacto de competicion con cero descargas y sin documentacion de benchmarks generales, por lo que su interes es mas metodologico que de uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors del adaptador; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA sin fusionar) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Qwen3, en su variante Instruct-2507 de 4B parametros. La configuracion LoRA usa rango 64 y alpha 128 sobre las proyecciones de atencion q, k, v y o. El adaptador se entrena sin fusionar, de modo que para inferencia se recomienda usar la version fusionada Terexitarius2/more-qwen-grpo-merged.

El entrenamiento consta de dos fases: primero un ajuste supervisado (SFT) que produce Terexitarius2/more-qwen-sft-merged, y despues un entrenamiento con GRPO (optimizacion de politica con recompensa relativa por grupo) que genera este adaptador. El checkpoint publicado corresponde al paso 400 de la ejecucion principal. Los datos de entrenamiento estan publicados en el dataset Terexitarius2/more-allocation-data, orientado a tareas de asignacion con recompensa verificable. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni detalles sobre decodificacion especulativa u otras innovaciones de inferencia.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento orientado a tareas de asignacion y optimizacion con recompensa verificable, afinado mediante GRPO.
- Capacidad de seguir instrucciones y resolver problemas estructurados gracias a la fase SFT previa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en post-entrenamiento con RL: el adaptador sirve como referencia reproducible de un pipeline SFT + GRPO con LoRA sobre un modelo de 4B, con codigo en GitHub y dataset publicados.
- Reproduccion de experimentos de competicion: permite replicar el checkpoint-400 y comparar el objetivo 1.000000 frente al 0.301481 del modelo base en la tarea de asignacion.
- Tareas de asignacion y planificacion de recursos: el modelo se entrena especificamente para resolver problemas de allocation con criterio de oraculo exacto, util en entornos donde la recompensa es verificable.
- Generacion de codigo y razonamiento estructurado: el modelo base Qwen3-4B-Instruct-2507 ofrece capacidades generales de codigo que el adaptador conserva, aunque no se documentan mejoras especificas en esta area.
- Base para nuevos ciclos de RL: al ser un adaptador LoRA sin fusionar y de pequeno tamano (repo de 0.1 GB), es adecuado como punto de partida para experimentar con nuevas recompensas o hiperparametros de GRPO.
- Prototipado en hardware modesto: al partir de un modelo de 4B parametros, puede desplegarse en GPUs de consumo para pruebas de concepto, siempre que se use la version fusionada.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es el objetivo medio de la evaluacion oficial de la competicion, que compara la version fusionada del adaptador con el modelo base:

| Modelo | Objetivo medio (evaluacion oficial) | Casos exact-oracle |
|---|---|---|
| Terexitarius2/more-qwen-grpo-merged | 1.000000 | 72/72 |
| Modelo base (SFT) | 0.301481 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4B parametros, se estima en torno a 8-10 GB en FP16 y 3-5 GB en cuantizacion de 4 bits, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar funcionamiento en GPUs de consumo como RTX 3060/4060/4090, sin confirmacion oficial.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 4B, aunque no se confirma en la model card.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la informacion). El adaptador requiere fusion con el modelo base o carga mediante PEFT para su uso.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| more-qwen-grpo (adaptador) | 4B (base) | no disponible | GRPO LoRA sobre Qwen3-4B | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Instruct generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores GRPO de competiciones similares | variable | no disponible | RL con recompensa verificable | variable | no disponible |

La comparativa con alternativas de la misma categoria (adaptadores GRPO de competicion) no esta disponible en la informacion proporcionada. Frente al modelo base Qwen3-4B-Instruct-2507, la diferencia documentada es el objetivo de evaluacion en la tarea de asignacion (1.000000 frente a 0.301481), sin datos de rendimiento general.

## Limitaciones y advertencias

- Es un adaptador LoRA sin fusionar: no debe usarse directamente para inferencia sin cargarlo sobre el modelo base o sin fusionarlo con Terexitarius2/more-qwen-grpo-merged.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validacion externa.
- Entrenado especificamente para una tarea de asignacion con oraculo exacto; su rendimiento en tareas generales no esta documentado y podria degradarse respecto al modelo base.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- Licencia Apache 2.0 heredada de Qwen3-4B-Instruct-2507, lo que permite uso comercial, pero conviene verificar las condiciones de la competicion White Circle Halo y del dataset utilizado.
- Ausencia de benchmarks estandar: no es posible evaluar su calidad general frente a alternativas sin ejecutar pruebas propias.
- Fecha de creacion futura (2026-12-03) en los metadatos, lo que sugiere posible desalineacion temporal en el repositorio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Terexitarius2/more-qwen-grpo
- Modelo fusionado: https://huggingface.co/Terexitarius2/more-qwen-grpo-merged
- Modelo SFT base: https://huggingface.co/Terexitarius2/more-qwen-sft-merged
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Terexitarius2/more-allocation-data
- Codigo: https://github.com/TerexitariusStomp/halo
- Competicion: https://whitecircle.com/halo/competition
