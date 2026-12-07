# Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit

## Resumen

Qwen2.5-7B-Instruct-MLX-8bit es una cuantización de 8 bits del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicada por Xylolabs y empaquetada para el framework MLX de Apple. El modelo base es un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) afinado para instrucciones, y esta versión concreta aplica cuantización afín de 8 bits con grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16.

El objetivo de esta publicación es ofrecer una variante de alta fidelidad numérica respecto al modelo original en BF16, pensada para ejecutarse en Apple Silicon (MacBook, Mac mini, Mac Studio) mediante MLX. Según la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,001391 con un 97,76 % de acuerdo en el token top-1, lo que la sitúa como una opción de cuantización conservadora frente a la variante de 4 bits del mismo autor.

Es relevante para desarrolladores que quieran desplegar un modelo de 7B con calidad cercana al original en hardware de Apple sin depender de CUDA ni de GPUs dedicadas. La licencia Apache 2.0 del modelo base se mantiene, y el repositorio ocupa 8,1 GB en formato safetensors compatible con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32K según hardware (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8 bits afín, grupos de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atención por causalidad estándar, entrenado por Alibaba Qwen sobre un corpus multilingüe y posteriormente afinado para seguir instrucciones. Esta publicación no reentrena el modelo: aplica cuantización de 8 bits con esquema afín y tamaño de grupo 64, conservando las normas, escalas y sesgos en BF16 para reducir la degradación numérica. El autor menciona además una calibración Hessian OBS para la variante de 4 bits, pero la versión de 8 bits se describe como cuantización afín directa.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal en esta variante. La contribución técnica principal de esta publicación es la evaluación de fidelidad (KL y top-1) frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite comparar el coste de la cuantización con datos concretos.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y resolución de problemas de complejidad media, adecuado para un modelo de 7B.
- Generación de código y asistencia en tareas de programación, según las capacidades del modelo base.
- Matemáticas y cálculo simbólico a nivel de modelo de 7B, sin garantías de precisión en problemas largos.
- Soporte de conversaciones multi-turno con contexto largo (hasta 32K tokens en hardware con memoria suficiente).
- Capacidades multilingües: no detalladas en la información proporcionada para esta variante.
- Tool calling y function calling: no documentado explícitamente en esta publicación; depende del modelo base.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Visión y audio: no disponibles; es un modelo puramente de texto.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB con contexto de 8K para tareas de redacción, resumen y preguntas frecuentes sin conexión a la nube.
- Desarrollo de prototipos de agentes conversacionales: usar la ventana de 32K en equipos de 24 GB o más para mantener historiales largos de conversación y contexto de documentos en aplicaciones de soporte.
- Generación de código en local: integrar el modelo en editores o scripts de automatización en Apple Silicon para autocompletado y explicación de fragmentos, aprovechando la fidelidad de la cuantización de 8 bits.
- Evaluación de cuantizaciones: servir como referencia práctica para comparar la calidad de 8 bits frente a 4 bits en flujos de trabajo de MLX, usando las métricas KL y top-1 publicadas.
- Procesamiento de documentos largos: resumir informes o extraer información de textos de hasta 32K tokens en un Mac Studio con 64 GB o más, sin depender de GPUs dedicadas.
- Educación e investigación: desplegar un modelo de 7B con licencia Apache 2.0 en laboratorios con hardware Apple para experimentos de prompting, evaluación y ajuste ligero.
- Automatización de atención al cliente en entornos controlados: gestionar conversaciones multi-turno con contexto amplio en un servidor Mac mini, con la ventaja de no requerir infraestructura CUDA.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,09 GB | 0,001391 | 97,76 % | 0,001103 | 98,23 % |
| Xylolabs MLX 4-bit (OBS) | 4,39 GB | 0,036836 | 91,01 % | 0,023599 | 92,93 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 8,1 GB; se recomienda al menos 16 GB de memoria unificada para contexto de 8K y 24 GB o más para contexto de 32K.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max, Ultra). No está pensado para GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o superior (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Opciones de despliegue: MLX (`mlx_lm.generate`), con integración en scripts Python mediante la librería `mlx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7,6B | 32K (segun hardware) | 8 bits afín | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7,6B | 32K (segun hardware) | 4 bits OBS | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7,6B | 32K | sin cuantizar | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye datos de otros modelos comparables. La diferencia principal entre las tres opciones es el equilibrio entre tamaño (8,09 GB frente a 4,39 GB y aproximadamente 15 GB en BF16) y fidelidad (KL de 0,0014 frente a 0,037 y referencia).

## Limitaciones y advertencias

- La cuantización de 8 bits introduce una degradación numérica medible (KL de 0,001391 en WikiText-2), aunque pequeña; para tareas de altísima precisión puede ser preferible el modelo en BF16.
- No se detallan sesgos conocidos del modelo base en esta publicación; se heredan los del Qwen2.5-7B-Instruct original.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en dominios especializados y en contextos largos.
- Los idiomas soportados no están documentados en esta variante; conviene validar el comportamiento multilingüe antes de usarla en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen2.5-7B-Instruct por si hubiera condiciones adicionales.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es directamente portable a CUDA sin reconversión.
- El contexto máximo práctico depende de la memoria unificada del equipo: 8K en 16 GB y 32K en 24 GB o más.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido en esta publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md
