# PolarisDane/sciworld-qwen2.5-7b-aflora-k3

## Resumen

`sciworld-qwen2.5-7b-aflora-k3` es un conjunto de adaptadores LoRA (un "checkpoint" por cada hito de entrenamiento) entrenado sobre Qwen2.5-7B-Instruct para la tarea SciWorld, un entorno de agentes que requiere planificación y razonamiento multi-paso. Lo publica el usuario PolarisDane como parte de un experimento de ablación denominado "Separate-AF-LoRA" (K=3, coeficiente 0.01), en el que la pérdida de "plan-forecast" entrena únicamente un adaptador LoRA (`af_lora.pt`, r=64, alpha=128) mientras que los pesos de la política se entrenan con GRPO puro.

El interés del modelo es fundamentalmente de investigación: no es un modelo base nuevo ni un ajuste generalista, sino un artefacto experimental que documenta cómo separar el entrenamiento de la representación de planificación (vía LoRA) del entrenamiento de la política (vía GRPO). La model card reporta una curva de éxito en test que sube de 22,5 % en el paso 50 a 60,0 % en el paso 200, lo que permite estudiar la evolución del rendimiento del agente a lo largo del entrenamiento.

Se distribuye como repositorio de safetensors con ramas por paso (`step_50`, `step_100`, `step_150`, `step_200`) y un tamaño de repo de 67,4 GB, coherente con múltiples checkpoints de un modelo de 7B. La información pública es escasa: no se declaran licencia, idiomas ni pipeline, y las descargas son mínimas (3), lo que refleja su carácter de artefacto de ablación más que de modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-7B-Instruct) con adaptador LoRA de planificación |
| Parametros totales | 7B (modelo base); el adaptador LoRA se entrena con r=64, alpha=128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-7B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo con ramas por paso: step_50, step_100, step_150, step_200) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. Sobre él se aplica un esquema de entrenamiento en dos vías: por un lado, una pérdida de "plan-forecast" que entrena exclusivamente un adaptador LoRA (`af_lora.pt`, r=64, alpha=128); por otro, los pesos de la política se entrenan con GRPO (Group Relative Policy Optimization) puro. Esta separación ("Separate-AF-LoRA") es la innovación metodológica del experimento: busca aislar la contribución de la representación de planificación frente al aprendizaje de la política en el entorno SciWorld.

El entrenamiento corresponde a la ejecución `sciworld_qwen2.5_7b_aflora_k3_20260922_204006`, con K=3 y coeficiente 0.01. La model card reporta éxito en test creciente con el número de pasos: 22,5 % (paso 50), 31,0 % (paso 100), 49,0 % (paso 150) y 60,0 % (paso 200). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO adicional más allá del GRPO descrito.

## Capacidades

- Razonamiento y planificación multi-paso en el entorno SciWorld (tarea de agente con acciones secuenciales).
- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Entrenamiento orientado a política de agente (GRPO) con separación de la representación de planificación vía LoRA.
- Checkpoints intermedios por paso (`step_50`, `step_100`, `step_150`, `step_200`) para estudiar la evolución del rendimiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes: el modelo sirve para reproducir y analizar la ablación Separate-AF-LoRA, comparando la curva de éxito entre pasos y aislando el efecto del adaptador de planificación frente a la política GRPO.
- Estudio de planificación en entornos de agente: SciWorld exige secuencias de acciones con dependencias; los checkpoints permiten medir cómo mejora la planificación (22,5 % a 60,0 % de éxito) conforme avanza el entrenamiento.
- Evaluación de metodologías de LoRA en RL: al entrenar solo el adaptador con la pérdida de plan-forecast, se puede comparar contra variantes con y sin separación para determinar qué aporta cada componente.
- Reproducción de experimentos: la referencia a `docs/TE_AF_LORA_ABLATION.md` en Agentgym-RL-H100 facilita replicar la ejecución `sciworld_qwen2.5_7b_aflora_k3_20260922_204006` y verificar los resultados reportados.
- Análisis de checkpoints intermedios: cargar `revision='step_50'` o `'step_200'` con `transformers` permite estudiar la dinámica de aprendizaje y el sobreajuste a lo largo del entrenamiento.
- Base para futuros ajustes de agente: al partir de Qwen2.5-7B-Instruct, los adaptadores pueden servir como punto de partida para experimentos de política en otros entornos de AgentGym.

## Benchmarks y rendimiento

La model card reporta únicamente la tasa de éxito en test del entorno SciWorld a lo largo del entrenamiento:

| Checkpoint | Éxito en test |
|---|---|
| step_50 | 22,5 % |
| step_100 | 31,0 % |
| step_150 | 49,0 % |
| step_200 | 60,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un modelo de 7B, la estimación depende de la cuantización, que no se declara.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del formato y cuantización, no especificados.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM.from_pretrained(..., revision='step_200')`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Artefacto de investigación: es una ablación sobre Qwen2.5-7B-Instruct orientada a SciWorld, no un modelo generalista listo para producción.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe verificarse antes de cualquier despliegue.
- Idiomas no declarados: no se confirma el soporte multilingüe más allá de lo heredado del modelo base.
- Contexto no declarado: la longitud de contexto no se indica en la model card.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de agente entrenado para un entorno concreto, su comportamiento fuera de SciWorld no está caracterizado.
- Sesgos: no documentados.
- Tamaño del repo (67,4 GB) por múltiples checkpoints: requiere espacio de almacenamiento considerable y seleccionar la rama adecuada.
- Descargas y validación comunitaria mínimas (3 descargas, 0 likes): no hay evidencia de uso externo ni de validación independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/PolarisDane/sciworld-qwen2.5-7b-aflora-k3
- Documentación de la ablación: `docs/TE_AF_LORA_ABLATION.md` en el repositorio Agentgym-RL-H100 (referenciado en la model card; no se proporciona URL directa)
- Ejecución de origen: `sciworld_qwen2.5_7b_aflora_k3_20260922_204006` (sin URL directa en la información disponible)
