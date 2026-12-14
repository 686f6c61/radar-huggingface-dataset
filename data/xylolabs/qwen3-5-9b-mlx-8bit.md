# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Qwen3.5-9B-MLX-8bit es una conversión y cuantización a 8 bits del modelo de texto Qwen/Qwen3.5-9B, publicada por Xylolabs para su ejecución sobre MLX, el framework de Apple Silicon. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: toma los pesos de texto del modelo original, los convierte al formato MLX y los cuantiza, dejando fuera la torre de visión y la capa MTP del modelo base. Su utilidad principal es permitir inferencia eficiente de un modelo de 9B parámetros en hardware Apple con memoria unificada.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, con arquitectura transformer y licencia Apache 2.0. La versión de Xylolabs conserva esa licencia y se distribuye como safetensors en formato MLX, con un tamaño de repositorio de 9,5 GB. Está pensado para generación de texto y conversación, con modo de razonamiento activado por defecto.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en Mac con chip Apple Silicon y necesitan ejecutar un modelo de 9B con contexto largo (hasta 256K según la model card) sin recurrir a GPUs NVIDIA. La cuantización a 8 bits mantiene una fidelidad muy alta respecto al BF16 de referencia, con una divergencia KL media de 0,000573 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B); conversión MLX sin torre de visión ni capa MTP |
| Parametros totales | 9B (según nombre del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica también 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); librería mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-9B de Alibaba, un transformer denso de 9B parámetros. Xylolabs no entrena el modelo: convierte los pesos de texto a MLX y los cuantiza a 8 bits. La model card indica explícitamente que la torre de visión y la capa MTP (multi-token prediction) del modelo base quedan excluidas, por lo que esta variante es exclusivamente de texto. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de este artefacto es la cuantización con preservación de fidelidad: según la tabla de precisión, la variante 8-bit alcanza un top-1 de concordancia del 99,05% en WikiText-2, 99,16% en Chat y 98,65% en held-out respecto a BF16, con divergencias KL de 0,000573, 0,000806 y 0,000343 respectivamente. El autor menciona el uso de OBS/GPTQ en la actualización de la variante 3-bit, aunque no detalla el método exacto empleado para la 8-bit. El modelo base incluye modo de razonamiento (thinking) activado por defecto, que puede desactivarse mediante configuración de plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking activado por defecto; desactivable con `enable_thinking: false` en la configuración de plantilla de chat.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen3.5-9B, aunque no se detallan en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: no incluye visión ni audio en esta variante (torre de visión excluida).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, adecuado para usuarios que trabajan en Apple Silicon y necesitan privacidad sin depender de la nube.
- Generación de texto y redacción asistida: con una fidelidad del 99% respecto a BF16, es apto para tareas de redacción, resumen y reescritura donde la calidad del texto importa y el hardware es un Mac Studio.
- Razonamiento paso a paso en local: el modo thinking por defecto permite resolver problemas de lógica y matemáticas en entornos sin GPU NVIDIA, útil para investigación y prototipado.
- Procesamiento de documentos largos: la ventana de 256K tokens permite analizar contratos, informes o codebases extensos en una sola pasada, siempre que la memoria unificada del equipo lo permita.
- Desarrollo y pruebas de pipelines MLX: sirve como modelo de referencia para validar flujos con `mlx-lm` antes de desplegar variantes más pequeñas (4-bit, 6-bit) en hardware con menos memoria.
- Evaluación comparativa de cuantizaciones: el autor publica CSV y gráficas de precisión por tamaño, lo que permite a investigadores medir el impacto de la cuantización en sus propias tareas.
- Chatbot de soporte interno en empresa con flota de Mac: al ser Apache 2.0 y ejecutarse en memoria unificada, se puede desplegar en estaciones de trabajo Apple sin coste de licencia.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización respecto a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 9,51 GB | 0,000573 | 99,05% | 0,000806 | 99,16% | 0,000343 | 98,65% |
| MLX 6-bit | 7,276 GB | 0,003068 | 97,27% | no disponible | no disponible | 0,002201 | 97,57% |
| MLX 4-bit | 5,700 GB | 0,024386 | 92,220% | 0,017237 | 92,843% | 0,027930 | 92,304% |
| MLX 3-bit | 4,690 GB | 0,062546 | 88,67% | 0,047200 | 90,749% | 0,082314 | 87,72% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el archivo pesa 9,51 GB, por lo que se recomienda al menos 16 GB de memoria unificada para contexto corto y 32 GB o más para aprovechar la ventana de 256K.
- GPU recomendadas: Apple Silicon con GPU integrada; la model card cita Mac Studio M5 Max (32 y 40 núcleos GPU) y M5 Ultra (80 núcleos GPU) con 36 GB a 512 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: `mlx-lm` versión 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 256K | 8-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 256K | 4-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 256K | 6-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base, únicos datos disponibles. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP del modelo base están excluidas, por lo que no admite entradas de imagen ni decodificación especulativa multi-token.
- Dependencia de MLX: no es ejecutable en GPUs NVIDIA ni en entornos CUDA sin conversión adicional; requiere `mlx-lm` 0.32.2 o compatible.
- Idiomas soportados no documentados: la model card no especifica la cobertura lingüística, lo que impide garantizar calidad fuera de los idiomas del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en esta conversión.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE y el NOTICE del autor.
- El recuento de parámetros no está verificado por el autor de la ficha; el tamaño de 9B procede del nombre del modelo base.
- El modo thinking está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- No se han publicado benchmarks de tareas estándar, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión por tamaño: ./accuracy-by-size.csv (referenciado en la model card)
- Benchmarks completos: ./BENCHMARKS.md (referenciado en la model card)
