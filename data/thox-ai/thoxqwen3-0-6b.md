# Thox-ai/ThoxQwen3-0.6B

## Resumen

ThoxQwen3-0.6B es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Alibaba, desarrollado por Thox-ai como asistente on-device para su dispositivo ThoxClip. Se trata de un LoRA de rango 32 entrenado sobre un corpus propio de 205 ejemplos de conversación y uso de herramientas, fusionado posteriormente en los pesos base. El resultado es un modelo de 596 millones de parámetros publicado bajo licencia Apache-2.0, con pesos en safetensors y una cuantización Q4_K_M en GGUF.

Su relevancia no reside en el rendimiento bruto, sino en su carácter de "línea base publicada": el autor lo presenta explícitamente como un punto de partida con requisitos de grounding, no como un modelo de propósito general. Debe servirse con un system prompt específico que inyecta los hechos del dispositivo THOX y con el modo de razonamiento desactivado; fuera de ese contrato de despliegue, el modelo no está pensado para operar.

El modelo hereda la arquitectura y la ventana de contexto de Qwen3-0.6B, pero el ajuste se ha orientado a un dominio muy estrecho (asistencia de dispositivo, tool calling básico) y únicamente en inglés. Con casi 1.000 descargas y publicado en Ollama, es un ejemplo de fine-tune de nicho con documentación inusualmente transparente sobre sus propias limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido en el repo); safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.192.135.096 B) y GGUF Q4_K_M (396.704.672 B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y aplica sobre él un ajuste fino mediante LoRA de rango 32 sobre un corpus de 205 ejemplos de chat y uso de herramientas autoría de THOX. Posteriormente, el adaptador se fusiona en los pesos base, dando lugar a un checkpoint único en safetensors. El repositorio incluye además `training_summary.json` con el registro legible por máquina de la ejecución de entrenamiento, el tokenizer, la plantilla de chat y la configuración de generación.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset (más allá de su tamaño y su orientación a chat y tool use), ni si se aplicaron fases de RLHF o DPO. La innovación técnica destacable no es arquitectónica sino operativa: el modelo se publica con un contrato de despliegue explícito (grounding mediante system prompt con hechos del dispositivo y modo thinking-off), y con una evaluación de compuerta (GATE49) impresa en su totalidad, incluidos los resultados débiles.

## Capacidades

- Generación de texto conversacional en inglés, orientada a la asistencia sobre el dispositivo ThoxClip.
- Uso de herramientas (tool calling) dentro del ámbito entrenado, según el corpus de ejemplos de tool-use.
- Disciplina ante afirmaciones falsas: categoría known-false del GATE49 con 9/10, el eje comparativamente más fuerte de esta línea base.
- Operación on-device y edge: el GGUF Q4_K_M de ~397 MB está pensado para ejecución local con recursos limitados.
- Integración con Ollama mediante `ollama pull Thox-ai/thoxqwen3-0.6b`.
- Escalado a MeshStack para preguntas fuera de los hechos entrenados (mecanismo de la plataforma THOX, no una capacidad autónoma del modelo).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso fuera del contrato de grounding.

## Casos de uso

- Asistente integrado en el dispositivo ThoxClip: el modelo responde consultas sobre el dispositivo usando el system prompt de hechos THOX, que actúa como fuente de verdad y limita las respuestas al ámbito conocido.
- Respuestas con rechazo controlado de premisas falsas: gracias a su 9/10 en la categoría known-false, es adecuado para escenarios donde el asistente debe negarse a confirmar datos incorrectos sobre el producto.
- Tool calling de ámbito cerrado: invocación de funciones del dispositivo (estado, ajustes, acciones) definidas en el corpus de entrenamiento, sin exponer al modelo a APIs arbitrarias.
- Despliegue local-first en hardware modesto: el GGUF Q4_K_M permite ejecución en CPU o GPU de gama baja, útil para demos, prototipos y entornos sin conectividad.
- Enrutado con escalado: cuando la consulta cae fuera de los hechos entrenados, el modelo se combina con MeshStack para derivar la petición, manteniendo el modelo pequeño como primera línea.
- Base de partida para fine-tunes de dominio: al ser Apache-2.0 y de 0,6B, sirve como punto de partida reproducible para experimentos de SFT con LoRA sobre dominios acotados.
- Evaluación de contratos de grounding: útil como caso de estudio de cómo documentar y medir los requisitos de despliegue de un modelo pequeño en producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GATE49 (global) | 22/49 | Conjunto de desarrollo; el autor lo presenta como línea base, no como resultado fuerte |
| GATE49 (known-false) | 9/10 | Eje comparativamente más sólido de esta build |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (GGUF de ~397 MB más overhead de contexto); aproximadamente 2,4 GB en safetensors a 16 bits.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060 o superiores ofrecen margen amplio. Para despliegue en servidor, A100/H100 no son necesarias y estarían infrautilizadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más; también en CPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama (build oficial en el Hub), TGI (tag `text-generation-inference` en el repo).
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la inferencia en Q4_K_M sobre hardware consumer es de baja latencia, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxQwen3-0.6B | 0,6B | no disponible | Apache-2.0 | HF + Ollama | Fine-tune de nicho con grounding obligatorio |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Apache-2.0 | HF | Modelo base; capacidades generales sin contrato de despliegue |
| Fine-tunes comunitarios de Qwen3-0.6B | 0,6B | variable | variable | HF | Alternativas genéricas; sin evaluación de compuerta publicada comparable |

La comparación con otros modelos de 0,6B de la misma familia es la más pertinente: el valor diferencial de ThoxQwen3-0.6B no es el rendimiento general, sino la especialización en el dominio ThoxClip y la transparencia de su evaluación. No se dispone de datos de benchmarks comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Grounding obligatorio: el despliegue sin el system prompt de hechos THOX queda explícitamente fuera de contrato; no debe usarse como modelo de propósito general.
- Resultado de compuerta modesto: 22/49 en GATE49, presentado por el autor como línea base; no es un modelo validado para tareas abiertas.
- Corpus de entrenamiento muy pequeño (205 ejemplos), lo que limita la generalización y aumenta el riesgo de sobreajuste al dominio.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación fuera de los hechos entrenados; el mecanismo previsto es el escalado a MeshStack, no la fiabilidad intrínseca del modelo.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, pero el contrato de despliegue (grounding y thinking-off) condiciona la validez del comportamiento esperado.
- Modo thinking: debe servirse con el razonamiento desactivado; no se documenta el comportamiento con etiquetas think activas.
- Documentación con notas corporativas del autor (fundador y CAO) que no constituyen especificaciones técnicas; conviene separar el tono promocional de los datos verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: `ollama pull Thox-ai/thoxqwen3-0.6b`
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos del autor.
