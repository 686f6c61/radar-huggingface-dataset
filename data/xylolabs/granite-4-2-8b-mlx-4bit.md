# Xylolabs/granite-4.2-8b-MLX-4bit

## Resumen

Granite-4.2-8b-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo ibm-granite/granite-4.2-8b de IBM, publicada por el usuario Xylolabs. Su propósito es permitir la ejecución del modelo base en hardware Apple Silicon (MacBook, Mac mini, Mac Studio) dentro de un presupuesto de memoria unificada razonable, reduciendo el peso de los pesos de aproximadamente 17,6 GB en BF16 a 6,55 GB en el repositorio cuantizado.

El modelo base es un transformer denso de IBM del linaje Granite 4.2, con 8.791.592.960 parámetros totales según los safetensors del repositorio. La cuantización emplea una estrategia mixta OBS (4/6/8 bits, grupos de 64 con normas, escalas y sesgos en BF16) que busca preservar la fidelidad respecto a la referencia BF16 mejor que una cuantización uniforme de 4 bits.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa práctica para desarrolladores que quieren probar Granite 4.2 8B en portátiles Apple sin GPU dedicada; por otro, advierte de que se trata de una cuantización de terceros con métricas de fidelidad publicadas (KL y top-1) pero sin benchmarks de tarea completos, por lo que su idoneidad en producción debe validarse empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 4.2 de IBM); pesos en formato MLX cuantizado |
| Parametros totales | 8.791.592.960 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit OBS con mezcla 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16; existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx; tamaño del repo 6,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM perteneciente a la familia Granite 4.2, con 8.791 millones de parámetros. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base ibm-granite/granite-4.2-8b, no incluida en la información proporcionada.

La innovación técnica de esta publicación es el proceso de cuantización: se aplica una calibración Hessiana OBS (Optimal Brain Surgeon) que asigna precisiones mixtas de 4, 6 y 8 bits por grupo de 64 elementos, manteniendo normas, escalas y sesgos en BF16. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,081666 en WikiText-2 y 0,044837 en prosa reservada, con una tasa de acuerdo top-1 del 90,02% y 91,72% respectivamente. La variante de 8 bits del mismo autor alcanza KL de 0,009481 y top-1 del 97,12% en WikiText-2, lo que sirve de referencia para calibrar la pérdida de calidad del 4-bit.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Granite 4.2 8B.
- Razonamiento y generación de código: capacidades propias del modelo base; no se documentan métricas específicas en esta cuantización.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible para esta cuantización; debe verificarse contra la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.
- Modo thinking o etiquetas think: no documentado en la información proporcionada.
- Vision o audio: no soportado según la información disponible (pipeline text-generation).

## Casos de uso

- Desarrollo local en MacBook Air o Mac mini de 16 GB: el modelo cuantizado ocupa 6,55 GB y cabe en memoria unificada de 16 GB con contexto de hasta 32K, lo que permite prototipar asistentes conversacionales sin GPU dedicada.
- Evaluación rápida de Granite 4.2 8B antes de desplegar la versión completa: sirve para comparar respuestas y decidir si merece la pena invertir en la variante BF16 o en la de 8 bits en infraestructura con GPU.
- Generación de texto y borradores en flujos de trabajo de escritorio: integrable mediante `mlx_lm.generate` en scripts locales para resúmenes, reescritura o generación de documentación técnica.
- Asistente de código en el portátil del desarrollador: con 32K de contexto puede procesar archivos y fragmentos de repositorio, aunque la fidelidad del 4-bit exige validar la calidad del código generado antes de usarlo.
- Chatbot de atención al cliente en prototipos: la ventana de 32K permite conversaciones multi-turno con historial largo; adecuado para demos y pruebas de concepto, no para producción sin evaluación adicional.
- Fine-tuning ligero o experimentación con adaptadores sobre MLX: al ser un checkpoint MLX de 4 bits, sirve como base para experimentos de adaptación en Apple Silicon, aunque la cuantización limita la precisión del ajuste.
- Despliegue en Mac Studio con 64-256 GB para servir varias instancias o contextos largos: la model card confirma compatibilidad con 32K de contexto en todos los perfiles de memoria listados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente a la referencia BF16:

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 9,34 GB | 6,55 GB |
| WikiText-2 KL | 0,009481 | 0,081666 |
| WikiText-2 top-1 | 97,12% | 90,02% |
| Held-out KL | 0,004258 | 0,044837 |
| Held-out top-1 | 97,50% | 91,72% |

## Requisitos de hardware

- VRAM/memoria unificada: 6,55 GB de pesos en 4-bit; con contexto de 32K y overhead de ejecución se recomienda un mínimo de 16 GB de memoria unificada.
- Perfiles confirmados por el autor: MacBook Air / Mac mini 16 GB (32K), MacBook Pro / Mac mini 24 GB (32K), MacBook Pro 36 GB (32K), MacBook Pro / Mac mini 48 GB (32K), MacBook Pro / Mac Studio 64 GB (32K), Mac Studio 128 GB (32K), Mac Studio Ultra 256 GB (32K).
- GPU dedicadas: no aplica; el formato MLX está diseñado para Apple Silicon. Para NVIDIA se requeriría otra cuantización (GGUF, AWQ, etc.) del modelo base.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en Macs de consumo con 16 GB o más de memoria unificada; no en GPUs NVIDIA de consumo con el formato MLX.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado en la model card) y el ecosistema MLX (mlx-lm) para Apple Silicon. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-4bit | 8,79B | 32K | MLX 4-bit (6,55 GB) | Apache 2.0 | Hugging Face, 0 descargas |
| Xylolabs/granite-4.2-8b-MLX-8bit | 8,79B | 32K | MLX 8-bit (9,34 GB) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-8b (base) | 8,79B | No disponible en esta ficha | BF16 (safetensors) | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros fabricantes (Llama, Qwen, Mistral de tamaño similar) no está disponible en la información proporcionada; se recomienda consultar la model card del modelo base para benchmarks comparativos.

## Limitaciones y advertencias

- Cuantización de terceros: no es una publicación oficial de IBM; la fidelidad y el comportamiento pueden diferir del modelo base.
- Pérdida de calidad medible: el 4-bit OBS reduce el acuerdo top-1 al 90,02% en WikiText-2 frente al 97,12% del 8-bit; en tareas sensibles a la precisión (código, matemáticas) conviene validar con evaluaciones propias.
- Idiomas no documentados: la model card no enumera idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Sin benchmarks de tarea: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta cuantización; no se deben asumir los resultados del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización puede amplificarlo en contextos largos o dominios especializados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente al modelo base de IBM y a la cuantización de Xylolabs.
- Ecosistema limitado: el formato MLX solo se ejecuta en Apple Silicon; no es portable a NVIDIA, AMD ni TPU sin reconversión.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni informes de producción.
- Contexto de 32K: aunque la model card lo confirma para todos los perfiles de hardware, no se especifica si es el máximo del modelo base o una limitación práctica de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
