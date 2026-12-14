# sraising/Qwen3.8-27B-pi-adapted

## Resumen

srasing/Qwen3.8-27B-pi-adapted es un adaptador LoRA (PEFT) publicado por el usuario sraising sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador entrenado mediante aprendizaje por refuerzo con el algoritmo GRPO en su variante asíncrona (AsyncGRPO), aplicado sobre el modelo de lenguaje de Qwen. El autor lo presenta como una reproducción del trabajo de Hugging Face "Harness Adapters at Scale", especializado en la tarea que denomina "pi specialist" y entrenado durante 80 pasos con rango de LoRA 32.

El interés técnico del artefacto reside en su metodología de entrenamiento: combina la librería TRL (concretamente el `HarnessAsyncGRPOTrainer`), el entorno OpenEnv en versión 1.0.0 y la librería `safeagents`, ejecutado sobre infraestructura Modal con dos GPUs H200. El resultado es un adaptador que modifica el comportamiento del modelo base mediante refuerzo, no mediante ajuste supervisado clásico, lo que lo sitúa en la línea de adaptadores orientados a agentes y a tareas de razonamiento multi-paso.

La información pública disponible es muy limitada: el repositorio tiene 1 GB de tamaño, cero descargas y cero "likes" en el momento de la consulta, y la model card no incluye especificaciones del modelo base, resultados de evaluación, licencia ni idiomas. Esta ficha documenta lo que el autor declara explícitamente y marca como "no disponible" todo aquello que no figura en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3.8-27B; no se especifica la arquitectura interna del modelo base |
| Parametros totales | No disponible (el adaptador ocupa 1.0 GB en el repositorio; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, rango r=32) |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de entrenamiento | AsyncGRPO (TRL HarnessAsyncGRPOTrainer) + OpenEnv v1.0.0 + safeagents |
| Pasos de entrenamiento | 80 |
| Hardware de entrenamiento | Modal, 2x H200 |
| Libreria | peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 sobre el modelo Qwen/Qwen3.8-27B, cargado en modo `--language-model-only`, lo que sugiere que se utilizó únicamente la torre de lenguaje del modelo base y se descartaron componentes multimodales si los hubiera. Al ser un adaptador PEFT, no redefine la arquitectura del transformer subyacente: inyecta matrices de baja dimensionalidad en las capas del modelo base, que permanece congelado durante el entrenamiento.

El entrenamiento se realizó con el `HarnessAsyncGRPOTrainer` de TRL, una implementación asíncrona de Group Relative Policy Optimization, combinada con el entorno OpenEnv v1.0.0 y la librería `safeagents`. El proceso se ejecutó sobre dos GPUs H200 en Modal y se detuvo en el checkpoint 80, según la ruta de origen declarada (`/training-outputs/runs/qwen38-pi-h200/checkpoint-80`). No se especifican el número de tokens de entrenamiento, la composición del dataset, la función de recompensa ni si hubo fases adicionales de DPO o RLHF. Tampoco se documentan innovaciones técnicas propias más allá del uso de GRPO asíncrono en un contexto de adaptadores tipo "harness".

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen/Qwen3.8-27B, aunque el adaptador está orientado específicamente a la tarea "pi specialist" definida por el autor.
- Comportamiento de agente: el entrenamiento con GRPO y OpenEnv apunta a tareas de interacción con entornos, potencialmente con múltiples pasos y uso de herramientas, si bien no se detalla el conjunto exacto de habilidades adquiridas.
- Tool calling / function calling: no se confirma explícitamente en la información disponible; el marco `safeagents` sugiere integración con agentes, pero no se documenta el soporte concreto.
- Razonamiento multi-paso: plausible por el uso de GRPO asíncrono, pero sin evidencia publicada en la model card.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el flag `--language-model-only` indica que se entrenó solo la parte de lenguaje.

## Casos de uso

- Investigación en RL para agentes: el adaptador sirve como referencia reproducible del flujo HarnessAsyncGRPOTrainer + OpenEnv + safeagents, útil para equipos que quieran replicar entrenamientos con GRPO asíncrono sobre modelos Qwen.
- Experimentación con adaptadores LoRA de refuerzo: al ser un adaptador de 1 GB, permite probar el efecto del RL sobre el modelo base sin necesidad de reentrenar los 27B de parámetros completos.
- Evaluación comparativa de especialización: útil para medir cuánto mejora (o degrada) un adaptador de 80 pasos de GRPO frente al modelo base en tareas de agente.
- Desarrollo de pipelines de agentes seguros: la inclusión de `safeagents` lo hace candidato para estudiar restricciones de seguridad en entornos de ejecución de agentes.
- Reproducción de resultados de "Harness Adapters at Scale": sirve como artefacto de verificación de la metodología publicada por Hugging Face.
- Base para ajuste posterior: al ser un adaptador PEFT, puede combinarse o continuar entrenándose con otros adaptadores o datos específicos del dominio del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen/Qwen3.8-27B, no del adaptador. Para un modelo de 27B en precisión completa (BF16) se requieren aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 27 GB; en 4 bits, alrededor de 14-16 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o H200; para cuantización 4/8 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) podrían ser suficientes, aunque no se confirma compatibilidad.
- Cabe en consumer GPU: probablemente en RTX 4090/3090 con cuantización de 4 bits, sujeto a verificación.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; para inferencia se puede cargar con `transformers` + `peft`, y potencialmente con vLLM o TGI si soportan adaptadores LoRA sobre el modelo base. No se documenta compatibilidad con llama.cpp, Ollama o GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sraising/Qwen3.8-27B-pi-adapted | Adaptador LoRA sobre 27B | No disponible | Adaptador PEFT + GRPO | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible en la información | Modelo denso completo | No disponible | Hugging Face |
| Otros adaptadores Harness de Hugging Face | Variable | No disponible | Adaptadores PEFT | No disponible | Hugging Face |

No se dispone de información suficiente para comparar rendimiento, contexto o licencia con alternativas concretas. La comparativa se limita a la relación con el modelo base y con otros adaptadores de la misma familia metodológica.

## Limitaciones y advertencias

- Repositorio sin tracción: cero descargas y cero "likes" en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Model card mínima: no se documentan dataset, función de recompensa, métricas de evaluación ni hiperparámetros completos, lo que dificulta la reproducibilidad.
- Licencia no especificada: no se puede confirmar el uso comercial; además, la licencia del adaptador debe ser compatible con la del modelo base Qwen/Qwen3.8-27B, que tampoco se detalla aquí.
- Especialización estrecha: el adaptador está entrenado para la tarea "pi specialist" con solo 80 pasos; es previsible que su efecto sea limitado y específico, y que pueda degradar capacidades generales del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas: no se especifican; se desconoce si el adaptador conserva el multilingüismo del modelo base.
- Sesgos: no documentados.
- Producción: no recomendado sin una evaluación propia exhaustiva, dado que no hay benchmarks ni documentación de seguridad más allá de la mención a `safeagents`.
- Compatibilidad: al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3.8-27B; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/sraising/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- TRL (HarnessAsyncGRPOTrainer): no disponible enlace directo en la información proporcionada
- OpenEnv v1.0.0: no disponible enlace directo en la información proporcionada
- safeagents: no disponible enlace directo en la información proporcionada
- Modal: https://modal.com
- Paper "Harness Adapters at Scale" de Hugging Face: no disponible enlace directo en la información proporcionada
