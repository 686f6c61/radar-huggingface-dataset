# Xylolabs/phi-4-MLX-8bit

## Resumen

phi-4-MLX-8bit es una cuantización de 8 bits del modelo microsoft/phi-4, realizada por Xylolabs para su ejecución nativa en Apple Silicon mediante el framework MLX. El modelo base phi-4 es un transformer decoder-only de aproximadamente 14.700 millones de parámetros desarrollado por Microsoft Research, orientado a razonamiento, matemáticas y generación de código en contextos de hasta 16.000 tokens. Esta versión cuantizada reduce el peso de los pesos a 15,58 GB y permite su despliegue en equipos Mac con memoria unificada desde 24 GB.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en entornos macOS y necesitan ejecutar un modelo de 14B con calidad cercana a BF16 sin depender de GPUs NVIDIA. Según la model card, la cuantización de 8 bits mantiene una divergencia KL media de 0,000678 frente a la referencia BF16 y una concordancia top-1 del 97,91% en WikiText-2, lo que la sitúa como una opción de alta fidelidad para inferencia local.

El modelo se publica bajo licencia MIT y se distribuye en formato safetensors con pesos cuantizados de 8 bits (afín, grupo de 64, con normas, escalas y sesgos en BF16). Está pensado exclusivamente para text-generation y conversación, sin soporte multimodal declarado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia phi-3 en tags; base phi-4 de Microsoft) |
| Parametros totales | 14.659.507.200 (14,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K en el modelo base; en esta cuantización MLX se documenta hasta 32K según memoria unificada (8K en 24 GB) |
| Tipos de cuantizacion | 8-bit afín, grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8 bits) del mismo autor |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base phi-4 es principalmente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base microsoft/phi-4 es un transformer decoder-only denso de 14,66 mil millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento del modelo original ni el número exacto de tokens utilizados, por lo que esos datos se consideran no disponibles en la información proporcionada. La arquitectura sigue el linaje phi-3 (según los tags del repositorio), con atención multi-cabeza estándar y sin mecanismos MoE ni SSM híbridos.

La innovación técnica de esta publicación es el proceso de cuantización: se aplica cuantización afín de 8 bits con tamaño de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la fidelidad numérica. El autor reporta métricas de divergencia KL y concordancia top-1 frente a la referencia BF16, lo que permite evaluar objetivamente la pérdida de calidad. Adicionalmente, el mismo autor publica una variante 4-bit con calibración Hessian OBS y precisión mixta (4/6/8 bits), lo que sugiere un pipeline de cuantización post-entrenamiento orientado a minimizar el error de reconstrucción.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (heredado del modelo base phi-4).
- Generación y comprensión de código.
- Soporte de contextos largos: hasta 32K tokens en configuraciones de memoria alta según la tabla de hardware del autor.
- Ejecución nativa en Apple Silicon mediante MLX (`mlx_lm.generate`).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- No se documenta soporte de visión ni audio en esta cuantización.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores macOS: el modelo puede integrarse en editores o terminales mediante MLX y generar fragmentos de código, explicaciones y refactorizaciones sin enviar datos a la nube, aprovechando que cabe en un MacBook Pro de 36 GB con contexto de 32K.
- Razonamiento matemático y tutoría: adecuado para resolver problemas paso a paso y explicar procedimientos, gracias a la orientación del modelo base phi-4 hacia matemáticas y razonamiento.
- Procesamiento de documentos largos en local: con 32K tokens de contexto en equipos de 36 GB o más, permite resumir y extraer información de contratos, informes o artículos sin depender de servicios externos.
- Prototipado rápido de aplicaciones de chat: la licencia MIT y el formato MLX facilitan la experimentación y el despliegue en entornos de desarrollo sin restricciones comerciales.
- Generación de texto asistida en flujos de trabajo editorial: redacción y reescritura de contenido en inglés (idioma principal del modelo base) con baja latencia en hardware Apple.
- Evaluación comparativa de cuantizaciones: sirve como referencia de alta fidelidad (8 bits) frente a la variante 4-bit del mismo autor para estudiar el impacto de la cuantización en tareas downstream.
- Inferencia offline en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, es apto para datos sensibles que no pueden salir del equipo.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no están disponibles en la información proporcionada.

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 15,58 GB | 8,57 GB |
| WikiText-2 KL | 0,000678 | 0,022090 |
| WikiText-2 top-1 | 97,91% | 92,37% |
| Held-out KL | 0,000487 | 0,011095 |
| Held-out top-1 | 98,37% | 95,12% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,58 GB de pesos en 8 bits; se recomienda al menos 24 GB de memoria unificada para contexto de 8K.
- Equipos recomendados según el autor: MacBook Pro o Mac mini con 24 GB (contexto 8K); MacBook Pro con 36 GB, 48 GB o 64 GB (contexto 32K); Mac Studio con 64 GB, 128 GB o 256 GB (contexto 32K).
- Cabe en GPU de consumo Apple Silicon; no se documenta soporte para GPUs NVIDIA en esta publicación (el formato es MLX).
- Opciones de despliegue: MLX (`mlx_lm.generate`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/phi-4-MLX-8bit | 14,66B | 16K base / 32K en MLX según memoria | safetensors MLX 8-bit | MIT | Alta fidelidad (KL 0,000678) |
| Xylolabs/phi-4-MLX-4bit | 14,66B | 32K | safetensors MLX 4-bit mixto | MIT | Menor tamano (8,57 GB), mayor pérdida (KL 0,022090) |
| microsoft/phi-4 (BF16) | 14,66B | 16K | safetensors BF16 | MIT | Referencia original, ~29 GB |
| Otros 14B cuantizados (p. ej. variantes GGUF) | ~14B | variable | GGUF | variable | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo base phi-4; no se han publicado evaluaciones específicas de esta cuantización en tareas de veracidad.
- Idiomas soportados no documentados; el modelo base está orientado principalmente al inglés, por lo que el rendimiento en castellano puede ser limitado.
- La cuantización introduce una pérdida medible de fidelidad (KL 0,000678, top-1 97,91% en WikiText-2), aceptable para la mayoría de usos pero no idéntica al modelo BF16.
- Sin soporte documentado de tool calling, agentes o modo thinking; no debe asumirse su disponibilidad.
- El contexto efectivo depende de la memoria unificada del equipo: 8K en 24 GB y 32K en 36 GB o más.
- Formato exclusivo MLX: no es desplegable directamente en ecosistemas CUDA sin conversión.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base microsoft/phi-4.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria aún.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/phi-4
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/phi-4-MLX-4bit
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
