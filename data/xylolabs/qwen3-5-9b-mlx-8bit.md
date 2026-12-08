# Xylolabs/Qwen3.5-9B-MLX-8bit

## Resumen

Qwen3.5-9B-MLX-8bit es una cuantización a 8 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs y empaquetada en formato MLX para su ejecución sobre Apple Silicon mediante la librería `mlx-lm`. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta versión se limita a los pesos de texto: se eliminan explícitamente la torre de visión y la capa MTP (multi-token prediction) del modelo base. Con 8.953.801.728 parámetros reales según los safetensors y un peso en disco de 9,51 GB, está pensado para despliegues locales en Mac con memoria unificada.

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica para ejecutar un modelo de casi 9.000 millones de parámetros en hardware de consumo de Apple con una degradación de precisión muy contenida: la model card reporta una divergencia KL media de 0,000573 frente a la referencia BF16 en WikiText-2, con un 99,05 % de coincidencia top-1. Por otro, el autor publica una tabla comparativa de cuantizaciones (3, 4, 6 y 8 bits) con métricas de fidelidad, lo que permite elegir el compromiso tamaño/precisión con datos medidos en lugar de estimaciones.

La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es text-generation con soporte conversacional. Al tratarse de una cuantización, sus capacidades funcionales dependen del modelo Qwen3.5-9B subyacente; esta ficha solo documenta lo que la información disponible confirma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); pesos de texto únicamente, sin torre de visión ni capa MTP |
| Parametros totales | 8.953.801.728 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica además 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados para MLX); tamaño del repo 9,5 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B más allá de su pertenencia a la familia Qwen3.5 y de la existencia de una torre de visión y una capa MTP en el modelo completo, ambas descartadas en esta conversión. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de atención o decodificación del modelo original.

Lo que sí está documentado es el proceso de cuantización. El autor menciona el uso de reconstrucción por bloques y, para la variante de 3 bits, una actualización con "2-pass Full-Hessian OBS + Gauss-Seidel refit + block reconstruction". La conversión a MLX se realizó con `mlx-lm` en su versión 0.32.2. La model card incluye métricas de fidelidad frente a la referencia BF16 medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out, con divergencia KL y coincidencia top-1 por cada tamaño de cuantización.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat propia del modelo base.
- Modo de razonamiento activado por defecto ("el modelo piensa por defecto"); puede desactivarse con la opción de plantilla `enable_thinking: false` para obtener respuestas directas.
- Ejecución local en Apple Silicon mediante MLX (`mlx_lm.generate` y `mlx_lm.chat`).
- Contexto largo de hasta 256K tokens según la tabla de hardware del autor.
- Capacidades de visión: no disponibles en esta variante (la torre de visión se elimina en la conversión).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada; debe verificarse en la documentación del modelo base Qwen3.5-9B.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: con 9,51 GB de pesos y contexto de 256K, puede mantener conversaciones largas y con mucho historial en un Mac Studio con memoria unificada, sin depender de servicios en la nube.
- Procesamiento de documentos extensos en local: la ventana de 256K permite cargar contratos, informes o bases de código completas y formular preguntas sobre ellos manteniendo la privacidad del contenido.
- Generación de código en estaciones de trabajo Apple: al ejecutarse con `mlx-lm` sobre Metal, encaja en flujos de autocompletado y revisión de código sin GPU dedicada, siempre que se valide el soporte de instrucciones del modelo base.
- Prototipado e investigación de cuantizaciones: la tabla de fidelidad por tamaño (3/4/6/8 bits) permite estudiar el impacto de la cuantización en la calidad con métricas KL y top-1 reproducibles.
- Razonamiento paso a paso con control de coste: el modo de pensamiento por defecto sirve para tareas de análisis y planificación; desactivarlo reduce latencia en consultas simples.
- Evaluación comparativa de despliegues: útil como referencia de "8 bits en MLX" frente a otras cuantizaciones del mismo modelo para decidir el tamaño adecuado al hardware disponible.
- Educación y demos: ejecución en un solo equipo con instrucciones de dos comandos (`pip install mlx-lm==0.32.2` y `mlx_lm.chat`), adecuada para talleres y pruebas de concepto.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta) | 9,51 GB | 0,000573 | 99,05 % | 0,000806 | 99,16 % | 0,000343 | 98,65 % |
| MLX 6-bit | 7,276 GB | 0,003068 | 97,27 % | no disponible | no disponible | 0,002201 | 97,57 % |
| MLX 4-bit | 5,700470 GB | 0,024386 | 92,220 % | 0,017237 | 92,843 % | 0,027930 | 92,304 % |
| MLX 3-bit | 4,690 GB | 0,062546 | 88,67 % | 0,047200 | 90,749 % | 0,082314 | 87,72 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,51 GB de pesos; con caché KV para contexto largo, la memoria efectiva crece por encima de esa cifra. La model card asocia esta variante a equipos con 36 GB de memoria unificada o más para contexto de 256K.
- Hardware recomendado según el autor: Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36, 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que está en formato MLX; para esas GPUs habría que usar los pesos originales en otro formato.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: es un modelo de 9,5 GB que entra en equipos con 16-32 GB de memoria unificada, aunque el autor solo documenta configuraciones de 36 GB en adelante para contexto completo.
- Despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-8bit | 8,95 mil M | 256K | MLX safetensors 8-bit | Apache 2.0 | 9,51 GB; KL 0,000573 en WikiText-2 |
| Xylolabs/Qwen3.5-9B-MLX-6bit | 8,95 mil M | 256K | MLX safetensors 6-bit | Apache 2.0 | 7,276 GB; KL 0,003068 |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 8,95 mil M | 256K | MLX safetensors 4-bit | Apache 2.0 | 5,700470 GB; KL 0,024386 |
| Qwen/Qwen3.5-9B (base) | 8,95 mil M (texto) | no disponible | safetensors (BF16) | Apache 2.0 | Referencia de precisión completa; incluye visión y MTP |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- Es una cuantización: introduce una pérdida de fidelidad medible (KL de 0,000573 en WikiText-2 y 0,000806 en chat), pequeña pero no nula; para tareas muy sensibles conviene validar contra el modelo BF16.
- Se han eliminado la torre de visión y la capa MTP: no admite entradas de imagen y pierde cualquier capacidad asociada a la predicción multi-token del modelo original.
- El paquete es específico de MLX y Apple Silicon; no es directamente utilizable en CUDA, ROCm ni en servidores x86 convencionales.
- No se documentan los idiomas soportados; el rendimiento multilingüe debe verificarse empíricamente.
- No hay información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad en la model card.
- El modo de razonamiento está activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que la conversión y cuantización están cubiertas en el fichero `NOTICE`; conviene revisarlo antes de redistribuir.
- El número de descargas (296) y de likes (0) es bajo, por lo que la validación comunitaria es escasa; para producción conviene hacer pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit/blob/main/accuracy-by-size.csv
- Comparativa completa de benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit/blob/main/BENCHMARKS.md
