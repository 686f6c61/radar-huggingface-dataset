# Xylolabs/Qwen3-8B-MLX-4bit

## Resumen

Xylolabs/Qwen3-8B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen3-8B de Alibaba Qwen, publicada por Xylolabs para su ejecución eficiente sobre hardware Apple Silicon mediante la librería `mlx-lm`. Resuelve el problema de desplegar un modelo de 8.190 millones de parámetros en equipos con memoria unificada limitada, reduciendo el peso de los pesos a 4,72 GB frente a los aproximadamente 16 GB del modelo en BF16. La publicación se apoya en la licencia Apache 2.0 del modelo original y mantiene el pipeline de generación de texto y conversación.

El modelo base Qwen3-8B es un transformer denso de la familia Qwen3, orientado a razonamiento, generación de código y conversación multilingüe, con modo de pensamiento activado por defecto. Esta versión cuantizada no altera la arquitectura: solo comprime los pesos a 4 bits y los empaqueta para MLX, por lo que hereda las capacidades y limitaciones del original. La model card reporta métricas de fidelidad frente a BF16 (KL de 0,051408 en WikiText-2 y un top-1 del 89,49 %), lo que permite evaluar la pérdida de calidad introducida por la cuantización.

Es relevante ahora porque permite ejecutar un modelo de 8B con contexto largo en portátiles y estaciones de trabajo Mac sin GPU dedicada, y porque la cuantización fue revisada el 1 de diciembre de 2026 para mejorar sustancialmente la fidelidad respecto a la versión inicial (KL en WikiText-2 de 0,099188 a 0,051408). No obstante, la información pública disponible sobre el modelo base y sobre esta conversión es limitada, y varios datos técnicos no están documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); pesos convertidos a MLX y cuantizados a 4 bits |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card de esta conversión; la tabla de hardware del autor sugiere 40K para la variante de 8 bits. Para el modelo base no se documenta en la información proporcionada |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica además una variante de 8 bits (Xylolabs/Qwen3-8B-MLX-8bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original: un transformer denso de 8.190 millones de parámetros. Esta publicación no entrena ni ajusta el modelo; únicamente convierte los pesos a MLX y los cuantiza a 4 bits, según indica el propio autor ("We converted the weights to MLX and quantized them"). Por tanto, los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) no se documentan en la información proporcionada y deben consultarse en la model card de Qwen/Qwen3-8B.

La innovación técnica de esta ficha es la propia cuantización: el autor publica métricas de fidelidad frente a BF16 medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out, con valores de divergencia KL y acuerdo top-1. La versión actual (actualizada el 1 de diciembre de 2026) mejora notablemente respecto a la primera publicación, con KL de 0,051408 en WikiText-2, 0,035699 en chat y 0,041108 en held-out, y top-1 de 89,49 %, 93,13 % y 91,87 % respectivamente. El método exacto de cuantización (grupos, calibración, tratamiento de capas sensibles) no se detalla en la model card.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-8B.
- Modo de pensamiento (thinking) activado por defecto; el autor indica que puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` para obtener respuestas directas.
- Razonamiento y matemáticas: capacidades propias del modelo base, no verificadas de forma independiente en esta conversión.
- Generación de código: capacidad esperada del modelo base; no se aportan evaluaciones específicas en la información disponible.
- Soporte de tool calling y function calling: no documentado en la model card de esta conversión; debe verificarse en el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` sobre memoria unificada, gestionando conversaciones multi-turno sin conexión a servicios externos y con la privacidad que ello implica.
- Generación de texto en portátiles Apple Silicon: con 4,72 GB de pesos, cabe en equipos de 16 GB o más de memoria unificada, lo que permite prototipar aplicaciones de generación de texto en local.
- Razonamiento asistido con modo thinking: útil para tareas de análisis, resolución de problemas y explicaciones paso a paso, activando el modo de pensamiento por defecto y desactivándolo cuando se prioriza latencia.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas permiten comparar la pérdida de fidelidad de esta conversión frente a otras cuantizaciones y decidir si el ahorro de memoria compensa la degradación.
- Despliegue en pipelines de investigación: integrable mediante `mlx-lm` 0.32.2 en scripts de generación por lotes para experimentos de NLP en hardware Apple.
- Base para ajuste fino ligero o experimentación: al estar en formato MLX y con licencia Apache 2.0, sirve como punto de partida para pruebas de adaptación sobre Apple Silicon, aunque el autor no documenta soporte de fine-tuning para esta conversión.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Se reproducen a continuación los datos disponibles.

| Metrica | Valor |
|---|---|
| Tamano de pesos | 4,72 GB |
| WikiText-2 KL | 0,051408 |
| WikiText-2 top-1 | 89,49 % |
| Chat KL | 0,035699 |
| Chat top-1 | 93,13 % |
| Held-out KL | 0,041108 |
| Held-out top-1 | 91,87 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,72 GB solo para los pesos en 4 bits; hay que sumar la memoria del contexto y del runtime de MLX, por lo que se recomienda al menos 8-16 GB de memoria unificada para uso cómodo.
- Hardware objetivo: Apple Silicon con MLX. El autor documenta su tabla de recomendaciones para Mac Studio M5 Max y M5 Ultra con 36, 48, 64, 96, 128, 256 y 512 GB de memoria unificada, aunque en esa tabla recomienda la variante de 8 bits (8,70 GB) con contexto de 40K.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este formato; MLX está orientado a Apple Silicon. Para CUDA habría que usar otras conversiones del modelo base.
- Cabe en consumer hardware: sí, en equipos Apple con memoria unificada suficiente; no está pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` 0.32.2 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-4bit | 8,19B | No disponible | 4 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-8B-MLX-8bit | 8,19B | 40K (segun tabla del autor) | 8 bits | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-8B | 8,19B | No disponible en la informacion | BF16 | Apache 2.0 | safetensors |

La comparación con otras familias de modelos del mismo tamaño (Llama 3.1 8B, Mistral 7B, Gemma 2 9B) no está disponible en la información proporcionada, y no se aportan benchmarks de tareas que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación respecto a BF16: el top-1 frente al modelo original es del 89,49 % en WikiText-2, lo que implica que aproximadamente una de cada diez predicciones de token difiere del modelo de referencia.
- Solo es ejecutable con MLX sobre Apple Silicon; no es portable a CUDA, ROCm ni CPU genérica sin reconversión.
- La model card no documenta sesgos, idiomas soportados ni evaluación de seguridad; deben asumirse los del modelo base Qwen3-8B.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones específicas de factualidad para esta conversión.
- El modo de pensamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- La información sobre tool calling, agentes y contexto máximo del modelo base no está verificada en esta ficha; conviene consultar la model card original de Qwen/Qwen3-8B.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y el fichero NOTICE del autor, que documenta la conversión y cuantización.
- El repositorio tiene pocas descargas (126) y ningún like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit/blob/main/BENCHMARKS.md
