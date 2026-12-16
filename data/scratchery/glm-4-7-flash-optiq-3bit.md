# scratchery/GLM-4.7-Flash-OptiQ-3bit

## Resumen

GLM-4.7-Flash-OptiQ-3bit es una cuantización de precisión mixta del modelo zai-org/GLM-4.7-Flash, publicada por el usuario scratchery. Se ha generado con la herramienta mlx-optiq (versión 0.8.6) mediante una asignación de bits por módulo guiada por calibración, con candidatos {2, 3, 4, 8} a tamaño de grupo 64, lo que da una media de 3,99 bits por peso y un tamaño de 14,2 GB en formato afín de MLX. El router MoE se mantiene en bf16.

El interés de esta ficha radica en que demuestra que una cuantización de precisión mixta bien calibrada puede superar en calidad a cuantizaciones uniformes más agresivas: en el smoketest GSM8K-50 (50 muestras, 3-shot, plantilla de chat, decodificación greedy) obtiene un 78,0 %, frente al 68,0 % de la cuantización uniforme de 4 bits de mlx-community y el 46,0 % de una cuantización uniforme de 3 bits. El modelo está pensado para ejecutarse en Apple Silicon mediante MLX.

Esta variante es "headless": no incluye la cabeza MTP (capa 47), que solo se conserva en la variante de 2,5 bits del mismo autor. La arquitectura subyacente es glm4_moe_lite, un transformer con mezcla de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (transformer con mezcla de expertos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta OptiQ: 2, 3, 4 y 8 bits por módulo, grupo de 64, media de 3,99 bits por peso; router MoE en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato afín de MLX), librería mlx |
| Tamano del repo | 27,7 GB (pesos cuantizados: 14,2 GB) |
| Modelo base | zai-org/GLM-4.7-Flash |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-4.7-Flash, un transformer con mezcla de expertos (tipo glm4_moe_lite) distribuido originalmente en bf16 con un tamaño aproximado de 62 GB. Esta variante no ha sido entrenada de nuevo: es una conversión de cuantización de precisión mixta realizada con `optiq convert zai-org/GLM-4.7-Flash --target-bits 3.0 --candidate-bits 2,3,4,8 --group-size 64`, con búsqueda de rango de bits bajos activada por defecto.

La innovación técnica principal es la asignación de bits por módulo guiada por calibración: en lugar de aplicar un número uniforme de bits a todos los pesos, el asignador elige entre 2, 3, 4 y 8 bits para cada módulo según su sensibilidad, manteniendo el router MoE en bf16 para preservar la estabilidad del enrutamiento. El mapa de bits por módulo queda declarado en el bloque `quantization` de `config.json` y los metadatos del asignador en el directorio `optiq/`. Los encabezados de los safetensors están rellenados con espacios finales para que los datos de cada shard empiecen en un límite de 16 bytes, sin modificar los bytes de los tensores ni `model.safetensors.index.json`.

## Capacidades

- Generación de texto y razonamiento en modo chat, con plantilla de chat y ajustes de razonamiento conciso o bajo.
- Razonamiento matemático de varios pasos: el smoketest GSM8K-50 con 3-shot alcanza un 78,0 % de acierto.
- Capacidad de seguir instrucciones y producir razonamiento coherente en decodificación greedy (se verificó con un prompt de generación de la secuencia de Fibonacci).
- Capacidades de mezcla de expertos heredadas del modelo base GLM-4.7-Flash.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 14,2 GB cabe en equipos con memoria unificada de 32 GB o superior y se ejecuta con mlx-lm, lo que permite usar un modelo MoE de calidad cercana a 4 bits en un portátil.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la precisión mixta frente a cuantizaciones uniformes de 3 y 4 bits con el mismo protocolo (GSM8K-50, 3-shot, greedy).
- Prototipado de asistentes de razonamiento matemático: el 78,0 % en GSM8K-50 lo hace adecuado para pruebas de concepto de resolución de problemas aritméticos con contexto de chat.
- Generación de código y texto en pipelines de desarrollo local: al ser un checkpoint MLX cargable con mlx-lm, se integra en scripts de generación y evaluación sin necesidad de GPU dedicada.
- Investigación sobre asignación de bits por módulo: los metadatos en `optiq/` y el bloque `quantization` de `config.json` permiten analizar qué módulos reciben más bits y correlacionarlo con la pérdida de calidad.
- Despliegue de bajo consumo en entornos macOS: al no incluir la cabeza MTP, el checkpoint es más ligero y directo de cargar para tareas de generación estándar sin decodificación especulativa.

## Benchmarks y rendimiento

GSM8K-50 (smoketest OptiQ: 50 muestras, 3-shot, plantilla de chat, greedy, ajustes de razonamiento conciso/bajo), ejecutado de forma idéntica en todos los checkpoints en un M5 Max:

| Checkpoint | ~bpw | Tamano | GSM8K-50 |
|---|---|---|---|
| zai-org/GLM-4.7-Flash (bf16 base) | 16 | ~62 GB | no ejecutado (no cabe) |
| mlx-community/GLM-4.7-Flash-4bit | ~4,5 | ~16 GB | 68,0 % |
| scratchery/GLM-4.7-Flash-3bit (uniforme mlx-lm 3-bit, eliminado) | ~3,4 | 12,4 GB | 46,0 % |
| este repo (OptiQ 3-bit) | 3,99 | 14,2 GB | 78,0 % |
| scratchery/GLM-4.7-Flash-OptiQ-2.5bit | 3,10 | 11,4 GB | 76,0 % |
| scratchery GLM-4.7-Flash-OptiQ-2bit (no publicado) | ~2,5 | 9,0 GB | 4,0 % |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 14,2 GB de pesos en formato MLX; se recomienda al menos 16 GB de memoria unificada para cargar el checkpoint y dejar margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midió en un M5 Max. No hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: en Apple Silicon con 16-32 GB de memoria unificada; no disponible para GPUs de consumo NVIDIA (el formato es MLX).
- Opciones de despliegue: mlx-lm (librería declarada en el repo); vLLM, llama.cpp, Ollama o TGI no están soportados por el formato MLX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este repo (OptiQ 3-bit) | no disponible (3,99 bpw, 14,2 GB) | no disponible | 78,0 % | MIT | Hugging Face, formato MLX |
| mlx-community/GLM-4.7-Flash-4bit | no disponible (~4,5 bpw, ~16 GB) | no disponible | 68,0 % | no disponible | Hugging Face, formato MLX |
| scratchery/GLM-4.7-Flash-OptiQ-2.5bit | no disponible (3,10 bpw, 11,4 GB) | no disponible | 76,0 % | MIT | Hugging Face, formato MLX |
| zai-org/GLM-4.7-Flash (bf16) | no disponible (~62 GB) | no disponible | no ejecutado | no disponible | Hugging Face |

## Limitaciones y advertencias

- La evaluación de calidad se limita a GSM8K-50 (50 muestras), un conjunto pequeño; no hay datos de MMLU, HumanEval ni otros benchmarks.
- La variante "headless" no incluye la cabeza MTP (capa 47), por lo que no puede usar decodificación especulativa basada en MTP; esa capacidad solo está en la variante de 2,5 bits.
- El formato es MLX, exclusivo de Apple Silicon; no es directamente utilizable en vLLM, llama.cpp o GPUs NVIDIA.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- La cuantización de 2 bits del mismo autor colapsa a un 4,0 % en GSM8K-50, lo que indica que bajar de ~3 bits por peso degrada gravemente la calidad; el margen de compresión adicional es muy limitado.
- No se han publicado datos sobre sesgos, idiomas soportados, riesgo de alucinación ni restricciones de uso comercial más allá de la licencia MIT heredada.
- El modelo base es de terceros (zai-org); la licencia MIT del repositorio de cuantización no necesariamente refleja los términos del modelo original.
- Al ser un checkpoint de la comunidad con 291 descargas y 0 likes, no hay validación externa ni mantenimiento garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-3bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante de 2,5 bits con cabeza MTP: https://huggingface.co/scratchery/GLM-4.7-Flash-OptiQ-2.5bit
- Cuantización uniforme de 4 bits de mlx-community: https://huggingface.co/mlx-community/GLM-4.7-Flash-4bit
