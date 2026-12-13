# YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Split-Step80

## Resumen

NonCorp-Qwen3.5-4B-CoTrain-Split-Step80 es un ajuste fino (finetune) del modelo multimodal Qwen3.5-4B, publicado por el usuario YuyangZhao en Hugging Face. El modelo está especializado en negociación automatizada: actúa como comprador ("buyer") en escenarios de regateo simulado, operando bajo un límite de presupuesto y comunicándose con un vendedor fijo (un Qwen3.5-27B) mediante un formato de acciones JSON. Se trata de un checkpoint intermedio, concretamente el paso 80 del optimizador del experimento denominado CoTrain "split".

El entrenamiento combina aprendizaje por refuerzo con GRPO (comparando ocho negociaciones completas por escenario) y un objetivo supervisado que enseña al modelo a predecir el coste del vendedor, su respuesta y su contraoferta. La pérdida "split" pondera cada objetivo según la recompensa perdida por sobrepago o por acuerdos fallidos. El resultado es un modelo de 5.174.964.736 parámetros reales (según safetensors) con licencia Apache 2.0, pensado para investigación en negociación simulada.

Es relevante ahora porque ejemplifica una tendencia creciente: el uso de RL con recompensas específicas de tarea para dotar a modelos pequeños de habilidades de agente en dominios acotados (bargaining multi-turno), combinando objetivos de refuerzo y supervisados en un único entrenamiento. No obstante, se trata de un checkpoint de investigación con cero descargas y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y conserva su tokenizador, chat template y ficheros de configuración. Sobre esa base se aplica un ajuste fino orientado a negociación. El proceso de entrenamiento usa rollouts síncronos contra un vendedor fijo (Qwen3.5-27B) y combina dos señales: GRPO, que compara ocho negociaciones completas por escenario para optimizar las decisiones del comprador, y un objetivo supervisado que entrena al modelo para predecir el coste del vendedor, su respuesta y su contraoferta. La denominada pérdida "split" pondera el objetivo de coste por la recompensa perdida a causa del sobrepago y los objetivos de respuesta por la recompensa perdida en acuerdos fallidos.

El checkpoint corresponde al paso 80 del optimizador del experimento CoTrain "split". El autor no publica el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF/DPO adicionales. Tampoco se documentan innovaciones arquitectónicas propias: las modificaciones se limitan al ajuste de comportamiento mediante RL y supervisión, no a la arquitectura del modelo base.

## Capacidades

- Negociación multi-turno en rol de comprador bajo un límite de presupuesto, con formato de acciones JSON.
- Predicción del coste del vendedor, de su respuesta y de su contraoferta (capacidad entrenada explícitamente mediante el objetivo supervisado).
- Razonamiento orientado a objetivos con recompensas de RL (GRPO) sobre negociaciones completas.
- Procesamiento de entradas image-text-to-text heredado del modelo base Qwen3.5-4B.
- Generación de texto y conversación general, en la medida en que el finetune no las degrade (no verificado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: parcialmente, limitadas al escenario de negociación para el que fue entrenado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento ("thinking"): el autor recomienda desactivar el razonamiento extendido durante la evaluación.

## Casos de uso

- Investigación en negociación automatizada: el modelo sirve como comprador en simulaciones de regateo contra un vendedor fijo, permitiendo estudiar estrategias de bargaining con presupuesto limitado.
- Evaluación de técnicas de RL: útil como caso de estudio de GRPO con recompensas compuestas (sobrepago y acuerdos fallidos) sobre un modelo pequeño.
- Generación de datos sintéticos de negociación: puede producir trayectorias de comprador para entrenar o evaluar otros agentes, dado su formato JSON de acciones.
- Estudio de predicción de contraparte: su objetivo supervisado de predecir coste, respuesta y contraoferta del vendedor permite analizar modelos de teoría de juegos aplicada.
- Benchmarking de agentes de bargaining: sirve como baseline especializado para comparar con modelos generalistas en tareas de negociación simulada.
- Prototipado de asistentes de compra/venta en entornos controlados: con el prompt NonCorp y el formato JSON, puede integrarse en pipelines de simulación para probar políticas de precios antes de desplegar sistemas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 10-11 GB solo para pesos (5,17 mil millones de parámetros), más overhead de activaciones y KV cache.
- En cuantización de 8 bits: aproximadamente 5-6 GB de VRAM; en 4 bits: en torno a 3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16; GPUs consumer de 8-12 GB posibles solo con cuantización.
- Cabe en GPU consumer: sí, con cuantización en GPUs de 8 GB o más; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-CoTrain-Split-Step80 | 5,17 B | no disponible | Negociacion (RL + supervisado) | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | ~4 B (nominal) | no disponible | Multimodal generalista | Apache 2.0 (segun base) | Hugging Face |
| Qwen3.5-27B (vendedor del experimento) | ~27 B | no disponible | Generalista, usado como contraparte | no disponible | Hugging Face |

La comparación con alternativas especializadas en negociación no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 80 del optimizador), no un modelo final pulido; su comportamiento puede ser inestable fuera del escenario de entrenamiento.
- Especializado en un rol concreto (comprador) y contra un vendedor fijo (Qwen3.5-27B); su generalización a otros oponentes o dominios no está validada.
- Requiere el prompt NonCorp y el formato JSON de acciones, además de la opción `--forecast` en los scripts de evaluación, para funcionar según lo previsto.
- Riesgo de alucinación y de acciones inválidas en el formato JSON fuera de distribución.
- Sesgos: no documentados por el autor; al entrenarse con RL sobre recompensas de sobrepago, podría adoptar políticas agresivas de regateo no deseables en contextos reales.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es de investigación y no se han validado sus resultados en producción.
- No se incluyen estados del optimizador ni logs de entrenamiento, lo que dificulta reproducir el proceso.
- Cero descargas y cero "likes": sin validación comunitaria ni evidencia de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-CoTrain-Split-Step80
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
