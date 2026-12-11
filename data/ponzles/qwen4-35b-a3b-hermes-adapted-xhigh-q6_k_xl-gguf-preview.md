# ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview

## Resumen

Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview es una cuantización GGUF en Q6_K_XL del modelo Qwen4-35B-A3B, publicada por el usuario ponzles. Se trata de una variante "adaptada a Hermes" del modelo base, orientada a tareas de razonamiento y uso como agente, con etiquetas que indican entrenamiento mediante RL (GRPO y async-GRPO) y optimización de eficiencia de tokens. El modelo base es un MoE de Qwen con 35B parámetros totales y aproximadamente 3B activos por token.

El repositorio ocupa 30,5 GB y contiene pesos en formato GGUF, pensados para su uso con llama.cpp y LM Studio. La licencia es Apache 2.0. No se dispone de información sobre idiomas soportados, número de tokens de entrenamiento ni detalles concretos del dataset.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card disponible consiste mayoritariamente en CSS de presentación sin datos técnicos verificables. Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), basada en Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura "A3B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K_XL (esta variante); otras cuantizaciones del base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE, con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura del identificador. Esta variante concreta ha sido adaptada con un "harness adapter" y entrenada mediante RL (GRPO y async-GRPO), según las etiquetas de la model card, con énfasis en eficiencia de tokens y comportamiento de agente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones técnicas específicas más allá de las etiquetas mencionadas. La model card no aporta detalles verificables sobre estos aspectos.

## Capacidades

- Generación de texto: pipeline declarado como text-generation.
- Razonamiento: etiqueta "reasoning" en la model card, sin detalles sobre modo de pensamiento explícito.
- Uso como agente: etiqueta "agent" y "harness-adapter", orientado a tareas multi-paso.
- Eficiencia de tokens: etiqueta "token-efficiency", presumiblemente con salidas más compactas.
- Entrenamiento con RL: etiquetas "rl", "grpo" y "async-grpo".
- Compatibilidad con llama.cpp y LM Studio por el formato GGUF.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser GGUF Q6_K_XL de un MoE con ~3B activos, puede ejecutarse en llama.cpp o LM Studio en equipos con suficiente memoria, aunque el tamaño de 30,5 GB condiciona el hardware.
- Prototipado de agentes: las etiquetas "agent" y "harness-adapter" sugieren su uso en bucles de razonamiento multi-paso con herramientas, aunque la ausencia de benchmarks impide garantizar su fiabilidad.
- Experimentación con eficiencia de tokens: útil para comparar la verbosidad frente al modelo base en tareas de generación controlada.
- Investigación en RL aplicado a LLM: el modelo puede servir como referencia de variantes entrenadas con GRPO y async-GRPO.
- Evaluación de cuantizaciones: permite medir la degradación de un Q6_K_XL frente al modelo original en tareas de razonamiento.
- Generación de texto asistida en local: para entornos con requisitos de privacidad donde no se quiera depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 30,5 GB, por lo que se necesita al menos ~31-32 GB de memoria (VRAM o RAM unificada) para cargarlo completo en Q6_K_XL.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 32 GB o más (RTX 5090, por ejemplo). En GPUs de 24 GB no cabe entero en VRAM y requeriría offloading a RAM.
- Cabe en consumer GPU: solo en modelos con 32 GB o más de VRAM; en 24 GB requiere descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp y LM Studio (declarados); vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B hermes-adapted Q6_K_XL) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantización de comunidad, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo original de Qwen |
| Otras cuantizaciones GGUF del base | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | No disponibles en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de comunidad con 0 descargas y 0 likes: sin validación externa ni evidencia de calidad.
- La model card no aporta detalles técnicos verificables (contexto, dataset, benchmarks).
- Riesgo de alucinación inherente a los LLM, agravado por la ausencia de evaluación publicada.
- Idiomas soportados no confirmados; no se garantiza un buen rendimiento en castellano.
- Al ser una adaptación "hermes-adapted" con RL, puede presentar comportamientos no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo.
- El tamaño de 30,5 GB limita su despliegue a hardware con memoria abundante.
- No se confirma soporte de tool calling ni de modo de pensamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-hermes-adapted-xhigh-Q6_K_XL-GGUF-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
