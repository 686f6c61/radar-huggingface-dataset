# parkjo/Qwen2.5-Coder-1.5B_grpo_ppl_adv_rollout_8_ent_0.0_kl_True_0.01_20260624_145030

## Resumen

Este repositorio contiene checkpoints intermedios de un proceso de aprendizaje por refuerzo (RL) aplicado sobre el modelo base Qwen2.5-Coder-1.5B, desarrollado por Qwen (Alibaba). No se trata de un modelo nuevo entrenado desde cero, sino de una serie de instantáneas (steps 50 a 800) de una ejecución de RL llevada a cabo con la librería verl sobre el dominio de código, empleando el conjunto de datos prime_code y el algoritmo GRPO (Group Relative Policy Optimization). El autor del repositorio es el usuario parkjo.

El interés de esta publicación es fundamentalmente experimental: permite reproducir, auditar o continuar una ejecución de RL con una configuración concreta de hiperparámetros (rollout de 8, entropía 0.0, KL activado con coeficiente 0.01, ventaja normalizada por perplejidad). Los checkpoints se guardan en formato FSDP de verl, no como pesos listos para usar, por lo que requieren un paso de fusión previo para obtener un modelo de Hugging Face.

El modelo base Qwen2.5-Coder-1.5B es un transformer decoder-only de 1.500 millones de parámetros, especializado en generación y razonamiento de código, con una ventana de contexto de 32.768 tokens y entrenamiento sobre 5,5 billones de tokens según la documentación oficial de Qwen. La licencia del repositorio derivado no está declarada, aunque el modelo base se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.500 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | No disponible en este repositorio; el modelo base admite cuantizaciones GGUF, AWQ y GPTQ |
| Idiomas soportados | No disponible en este repositorio; el modelo base soporta principalmente ingles y chino, con capacidades multilingues limitadas |
| Licencia | No disponible (el modelo base Qwen2.5-Coder-1.5B es Apache 2.0) |
| Formato de pesos | Checkpoints FSDP de verl (`.pt` en fp32); requiere fusión a safetensors mediante `verl.model_merger` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-1.5B: un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El modelo base fue preentrenado por Qwen sobre un corpus de 5,5 billones de tokens con una mezcla enriquecida en código, y posteriormente ajustado con instrucciones y datos de razonamiento de código.

Sobre esa base, este repositorio documenta una ejecución de RL con verl usando FSDP (world size 1) y GRPO. La configuración indicada en el nombre del repositorio incluye un tamaño de rollout de 8, coeficiente de entropía 0.0, KL divergence activada con coeficiente 0.01 y una ventaja normalizada por perplejidad (`ppl_adv`). El conjunto de datos empleado es prime_code, orientado al dominio de código. Se guardan 16 checkpoints intermedios (cada 50 pasos hasta el 800). No se conserva el estado del optimizador, solo el state dict del actor en fp32, el estado del scheduler de learning rate y RNG, la configuración y tokenizer de Hugging Face, y el estado del dataloader. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada del modelo base Qwen2.5-Coder.
- Razonamiento sobre código: explicación, depuración y refactorización de fragmentos.
- Generación de texto general y respuesta a instrucciones en inglés y chino principalmente.
- Relleno de código (fill-in-the-middle) según las capacidades del modelo base.
- Soporte de tool calling y function calling según la documentación del modelo base Qwen2.5-Coder.
- Capacidad de razonamiento multi-paso orientada a tareas de programación, reforzada por el proceso de RL.
- No se documentan capacidades de visión, audio ni modo thinking explícito en este repositorio.

## Casos de uso

- Investigación en RL para código: el repositorio permite reproducir y analizar la evolución del entrenamiento paso a paso, comparando checkpoints intermedios para estudiar cómo evoluciona la política durante el RL con GRPO.
- Evaluación de configuraciones de GRPO: los hiperparámetros codificados en el nombre (rollout 8, entropía 0.0, KL 0.01, ventaja por perplejidad) sirven como referencia para experimentos comparativos de estabilidad y convergencia.
- Generación de código asistida en entornos de desarrollo: tras fusionar un checkpoint, el modelo puede integrarse en asistentes de IDE para autocompletado y generación de funciones, aprovechando su especialización en código.
- Depuración automática de errores: el modelo puede recibir trazas de error y fragmentos de código para proponer correcciones, una tarea para la que el ajuste con RL sobre datos de código puede mejorar la precisión.
- Fine-tuning posterior: los checkpoints fusionados pueden servir como punto de partida para ajustes supervisados o nuevas rondas de RL en dominios específicos de programación.
- Docencia y análisis de código: generación de explicaciones y ejemplos a partir de fragmentos de código, útil en plataformas educativas, con la cautela de verificar las salidas.
- Pipelines de CI/CD con verificación automática: combinado con ejecutores de tests, el modelo puede generar parches candidatos que se validan automáticamente antes de su aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB para los pesos del modelo base de 1.5B, más overhead de activaciones y KV cache.
- En cuantización de 8 bits: alrededor de 1,5-2 GB; en 4 bits: alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp16 o cuantizada; para entrenamiento o fusión de checkpoints se recomienda al menos 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en la mayoría de modelos con 6 GB o más, especialmente con cuantización.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers, una vez fusionado el checkpoint a formato Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1.5B en una RTX 4090 se esperan decenas de tokens por segundo, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (Qwen2.5-Coder-1.5B + RL GRPO) | 1.5B | 32.768 (base) | No disponible | Checkpoints FSDP, requieren fusión |
| Qwen2.5-Coder-1.5B (base) | 1.5B | 32.768 | Apache 2.0 | Pesos safetensors en Hugging Face |
| DeepSeek-Coder-1.3B | 1.3B | 16.384 | DeepSeek License | Pesos safetensors en Hugging Face |
| StarCoder2-3B | 3B | 16.384 | BigCode OpenRAIL-M | Pesos safetensors en Hugging Face |

No se dispone de datos de rendimiento comparativo para este repositorio concreto; la comparación se limita a parámetros, contexto y licencia del modelo base y alternativas de la misma categoría.

## Limitaciones y advertencias

- Los checkpoints están en formato FSDP de verl y no son directamente cargables con transformers; es obligatorio ejecutar el merger para obtener un modelo utilizable.
- No se guarda el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde el punto guardado.
- La licencia del repositorio no está declarada, lo que genera incertidumbre sobre el uso comercial; el modelo base es Apache 2.0, pero el autor no ha especificado la licencia del derivado.
- No se documentan los idiomas soportados en este repositorio; el modelo base está optimizado para inglés y chino, con rendimiento limitado en castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en explicaciones de código y APIs inexistentes.
- Al ser checkpoints intermedios de RL, la calidad puede variar entre pasos; no hay garantía de que el step 800 sea el mejor.
- No se han publicado evaluaciones de sesgo ni de seguridad para esta ejecución concreta.
- El uso en producción requiere validación exhaustiva y verificación automática de las salidas de código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/parkjo/Qwen2.5-Coder-1.5B_grpo_ppl_adv_rollout_8_ent_0.0_kl_True_0.01_20260624_145030
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Librería verl: https://github.com/volcengine/verl
