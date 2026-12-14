# YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Split-Step90

## Resumen

NonCorp Qwen3.5-4B CoTrain Split-Step90 es un checkpoint de un ajuste fino por aprendizaje por refuerzo sobre Qwen3.5-4B, desarrollado por el usuario YuyangZhao dentro del proyecto NonCorp. El modelo está especializado en negociación automatizada: actúa como comprador (buyer) en escenarios de regateo simulados, operando bajo un límite de presupuesto y enfrentándose a un vendedor fijo basado en Qwen3.5-27B. Se trata de un modelo multimodal de tipo image-text-to-text, heredado de la familia Qwen3.5, con aproximadamente 5.175 millones de parámetros según los metadatos del Hub.

El entrenamiento combina GRPO (Group Relative Policy Optimization) con un objetivo supervisado auxiliar. GRPO compara ocho negociaciones completas por escenario para optimizar las decisiones del comprador, mientras que el objetivo supervisado entrena al modelo para predecir el coste del vendedor, su respuesta y su contraoferta. La pérdida tipo split pondera cada objetivo según la recompensa perdida por sobrepago o por negociaciones fallidas.

Este checkpoint corresponde al paso 90 del optimizador de la variante `split` del experimento CoTrain original. Es relevante como artefacto de investigación para estudiar dinámicas de negociación multiagente con RL, aunque su utilidad práctica fuera de ese dominio es muy limitada. La licencia es Apache 2.0 y el repositorio ocupa 10,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parámetros totales | 5.174.964.736 (~5,17 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. Sobre esa base se aplica un ajuste fino por RL con GRPO: por cada escenario de negociación se generan ocho rollouts síncronos completos contra un vendedor fijo (Qwen3.5-27B), y las recompensas de esas trayectorias se usan para actualizar la política del comprador. A esto se suma un objetivo supervisado que entrena al comprador para predecir el coste del vendedor, su respuesta y su contraoferta.

La innovación destacable es la función de pérdida `split`: pondera el objetivo de predicción de coste por la recompensa perdida a causa del sobrepago, y los objetivos de respuesta por la recompensa perdida en negociaciones fallidas. El checkpoint liberado incluye pesos, tokenizer, plantilla de chat y ficheros de configuración, pero excluye el estado del optimizador y los logs de entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de alineación.

## Capacidades

- Negociación automatizada como comprador bajo un límite de presupuesto, con formato de acción JSON propio del proyecto NonCorp.
- Predicción del coste del vendedor, de su respuesta y de su contraoferta (objetivo supervisado auxiliar).
- Procesamiento multimodal image-text-to-text heredado de Qwen3.5-4B.
- Generación de texto y razonamiento general, aunque no evaluados en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: parcial, limitado al bucle de negociación simulado.
- Capacidades multilingües: no disponibles.
- Modo thinking: la model card indica desactivar el razonamiento extendido durante la evaluación; no se detalla un modo thinking específico.

## Casos de uso

- Investigación en negociación multiagente: el modelo sirve como comprador en simulaciones de regateo contra un vendedor fijo, permitiendo estudiar estrategias emergentes de RL.
- Análisis de dinámicas de sobrepago: al predecir el coste del vendedor, se puede usar para medir cómo la estimación del coste afecta al resultado económico de la negociación.
- Evaluación de recompensas en RL: útil como referencia para comparar variantes de la pérdida split frente a otros objetivos en el mismo entorno NonCorp.
- Reproducción de experimentos: el checkpoint permite reproducir el paso 90 del experimento CoTrain split con los scripts de evaluación NonCorp.
- Estudio de fallos de negociación: el objetivo supervisado sobre respuestas permite analizar por qué se rompen negociaciones y cómo se correlaciona con la recompensa.
- Base para ajustes posteriores: al ser un fine-tune Apache 2.0 sobre Qwen3.5-4B, puede servir de punto de partida para otros experimentos de RL en dominios de diálogo estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~5,17 mil millones de parámetros, en bf16 se requieren aproximadamente 10-11 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G, L4) en bf16, y en GPUs de 16 GB con cuantización a 8 bits.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y RTX 4080 (16 GB) con cuantización; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp Qwen3.5-4B CoTrain Split-Step90 | ~5,17 B | no disponible | Negociación (RL/GRPO) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4 B (según nombre) | no disponible | Propósito general multimodal | no disponible | Hugging Face |
| Qwen3.5-27B (vendedor en simulación) | ~27 B | no disponible | Propósito general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para el rol de comprador en el entorno NonCorp; su comportamiento fuera de ese dominio no está evaluado.
- Requiere el prompt de comprador NonCorp y el formato de acción JSON; sin ellos, la salida puede ser incoherente.
- La model card indica habilitar `--forecast` en los scripts de evaluación y desactivar el razonamiento extendido; ignorar esto puede degradar los resultados.
- Riesgo de alucinación en las predicciones de coste y contraoferta del vendedor, ya que son estimaciones aprendidas, no observaciones reales.
- Sesgos: no documentados por el autor; al derivar de Qwen3.5-4B, puede heredar sesgos del modelo base.
- Limitaciones de idioma y contexto: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación en negociación simulada; no se recomienda su despliegue en producción sin evaluación adicional.
- El checkpoint excluye estado del optimizador y logs, por lo que no es reanudable directamente desde el paso 90.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Split-Step90
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio o paper del proyecto NonCorp: no disponible en la información proporcionada.
