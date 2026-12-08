# YuyangZhao/NonCorp-Qwen3.5-4B-Cotrain-Step80

## Resumen

NonCorp-Qwen3.5-4B-Cotrain-Step80 es un checkpoint de ajuste fino completo (full-parameter fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario YuyangZhao. El modelo se ha entrenado como "comprador" (buyer) dentro del experimento NonCorp Cotrain, que combina aprendizaje por refuerzo (RL) sobre negociaciones con modelado supervisado del oponente usando el ground truth del simulador. Este checkpoint corresponde al paso 80 del optimizador.

El interés del modelo es fundamentalmente de investigación: se trata de un artefacto intermedio de un experimento de RL aplicado a negociación multiagente, no de un modelo de propósito general pulido para producción. Su valor radica en que documenta una metodología concreta (cotraining de política de negociación y modelo de oponente) sobre una base multimodal Qwen3.5-4B, y en que se distribuye con licencia Apache 2.0, lo que facilita su reproducción y análisis.

El modelo conserva la arquitectura y capacidades del Qwen3.5-4B original (procesamiento image-text-to-text), pero sus pesos están especializados en el rol de comprador en escenarios de negociación. El repositorio ocupa 10,4 GB y contiene 5.174.964.736 parámetros según los safetensors publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text de aproximadamente 5,17 mil millones de parámetros. Sobre esa base se aplica un ajuste fino de parámetros completos (no LoRA ni adaptadores) durante 80 pasos de optimizador, según indica la model card. El checkpoint publicado corresponde al rol de comprador en el experimento NonCorp Cotrain.

El entrenamiento combina dos señales: por un lado, aprendizaje por refuerzo sobre episodios de negociación; por otro, modelado supervisado del oponente a partir del ground truth del simulador. Esta combinación (cotraining de política y modelo de oponente) es la innovación metodológica principal del experimento. La model card fija el código de entrenamiento en el commit 9bb7332b909b0a7971f15397aa1787be6d7c1c2a y proporciona un fichero SHA256SUMS con las sumas de verificación de los siete ficheros originales del checkpoint. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO más allá del RL de negociación descrito.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-4B.
- Procesamiento multimodal image-text-to-text, al conservar la arquitectura del base.
- Negociación en el rol de comprador: la especialización principal del checkpoint.
- Modelado de oponente durante la negociación, fruto del componente de cotraining supervisado.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; los idiomas del modelo no están disponibles.
- Modo thinking explícito: no documentado en la información disponible.

## Casos de uso

- Investigación en RL aplicado a negociación: el checkpoint sirve como punto de partida o referencia para reproducir el experimento NonCorp Cotrain y comparar curvas de aprendizaje en el paso 80.
- Simulación de agentes compradores: puede integrarse en entornos de simulación de negociación para generar políticas de compra y evaluar estrategias frente a oponentes sintéticos.
- Estudio de modelado de oponente: útil para analizar cómo el cotraining supervisado con ground truth del simulador afecta al comportamiento del agente en conversaciones de regateo.
- Evaluación de transferencia desde un base multimodal: permite medir cuánto del rendimiento image-text-to-text del Qwen3.5-4B se conserva tras el ajuste fino especializado.
- Generación de datos sintéticos de negociación: el modelo puede producir transcripciones de diálogos de compra-venta para aumentar datasets de entrenamiento de otros agentes.
- Análisis de robustez y sesgos en agentes de negociación: al ser un checkpoint intermedio, facilita estudiar cómo evoluciona el comportamiento (agresividad, concesiones, cierre de acuerdos) a lo largo del entrenamiento.
- Docencia y divulgación: ejemplo práctico y reproducible de un pipeline de RL con cotraining sobre un modelo open source de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 10-11 GB solo para pesos, más overhead de activaciones y KV cache; el repo de 10,4 GB es coherente con este orden de magnitud.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones a partir del número de parámetros, no verificadas con este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16 para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB en fp16 y en tarjetas de 8-12 GB si se cuantiza, siempre que se disponga de versiones cuantizadas (no publicadas en el repo).
- Opciones de despliegue: transformers (librería declarada), además de vLLM, TGI, llama.cpp u Ollama si se generan los formatos correspondientes; no se documentan recetas oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-Cotrain-Step80 | 5,17 B | no disponible | Negociación (comprador) + multimodal | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | ~4 B (base) | no disponible | Propósito general multimodal | no disponible en la información | Hugging Face |
| Otros checkpoints NonCorp Cotrain | no disponible | no disponible | Negociación (otros pasos/roles) | no disponible | no disponible |

La comparación con alternativas de la misma categoría (agentes de negociación open source) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 80 de optimizador), no un modelo final pulido; su comportamiento puede ser inestable fuera del entorno de simulación de entrenamiento.
- Especializado en el rol de comprador: no se garantiza un rendimiento equivalente en el rol de vendedor ni en negociaciones del mundo real.
- Riesgo de alucinación y de estrategias degeneradas fuera de la distribución del simulador; no se han publicado evaluaciones independientes.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada; conviene validarla empíricamente antes de usarla en producción.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben revisarse en su propia model card.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ) ni recetas de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-Cotrain-Step80
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Código de entrenamiento (commit fijado): 9bb7332b909b0a7971f15397aa1787be6d7c1c2a (repositorio no indicado en la información disponible)
- Paper, blog o demo del experimento NonCorp Cotrain: no disponible
