# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e es una cuantización en formato MLX del modelo DeepSeek V4.1 Flash 1214, adaptada por el usuario xiaobaiyuan666 para su ejecución en Apple silicon. Se trata de un router de mezcla de expertos (MoE) multimodal de unos 95.000 millones de parámetros totales, derivado del modelo base oficial de DeepSeek y modificado para eliminar parte de los mecanismos de rechazo en 54 proyecciones del modelo. La variante se publica como un repositorio completo de pesos MLX (313,27 GB) que incluye visión, el módulo Engram, el tokenizador y los pesos MTP, sin necesidad de un checkpoint base o adaptador separado.

El modelo resuelve la necesidad de ejecutar un MoE de gran tamaño en memoria unificada de Apple sin depender de CUDA ni de GPUs discretas. Emplea una cuantización denominada oQ2e (8 bits afines en grupos de 64 valores para las proyecciones editadas) combinada con descarga de expertos a SSD mediante la proporción de expertos residentes configurable (48 de 384 por capa, un 12,5 %), lo que reduce la asignación pico de MLX a 34,36 GiB en una máquina de 128 GiB.

Su relevancia radica en dos factores: demuestra que un MoE multimodal de casi 100.000 millones de parámetros puede decodificar en un SoC de consumo (M5 Max) a 10,95 tokens/s en Metal, y sirve de referencia de ingeniería para el repacking selectivo de pesos cuantizados sin reinstalar el resto del modelo. La licencia MIT del autor facilita su uso y análisis, aunque el nombre "Uncensored" no garantiza la ausencia de rechazos ni de contenido inseguro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con vision, módulo Engram y MTP |
| Parámetros totales | 95.072.364.338 (95,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ2e (8 bits afines, grupos de 64 valores en proyecciones editadas); checkpoint cuantizado derivado de mlx-community oQ2e |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors MLX (repositorio de 313,3 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de la familia DeepSeek V4.1 Flash 1214 con componentes adicionales: torre de visión para entrada de imagen y texto, el módulo Engram (mecanismo de memoria/retrieval propio de esta arquitectura) y pesos MTP (multi-token prediction) para decodificación especulativa, aunque esta se desactiva en las pruebas publicadas. No se especifica el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO en la información disponible.

La modificación concreta de esta build consiste en sustituir 54 proyecciones del modelo base "XBY Uncensored" por versiones reempaquetadas en 8 bits afines con grupos de 64 valores. El resto de tensores, el tokenizador, la configuración, la asignación de expertos y el redondeo de expertos se conservan del checkpoint cuantizado de mlx-community. Los 27 shards editados se verificaron byte a byte contra la fuente y contra las proyecciones reempaquetadas, lo que documenta la trazabilidad del proceso de cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Generación de código: las pruebas incluyen la generación de código Python (6,82 tokens/s en Metal).
- Aritmética y soporte multilingüe en chino e inglés; el repositorio informa de aciertos en aritmética, explicación en chino, recuperación, parseo de herramientas y visión (5/5).
- Soporte de tool calling y parseo de llamadas a funciones.
- Capacidades de agente y razonamiento multi-paso.
- Módulo Engram y pesos MTP incluidos, que habilitan flujos de recuperación y decodificación especulativa (desactivada en las pruebas).
- Versión "Uncensored": las proyecciones editadas buscan reducir los rechazos, aunque el autor advierte de que pueden persistir negativas o errores.

## Casos de uso

- Ejecución local en Mac de escritorio: el modelo se puede cargar en un M5 Max de 128 GiB con oMLX, descargando expertos a SSD y reservando espacio para el repositorio (313 GB). Es adecuado para desarrollo sin conexión con hardware Apple.
- Asistente de análisis de imágenes y texto: al ser multimodal con visión, sirve para describir, extraer o responder preguntas sobre capturas e ilustraciones en flujos interactivos locales.
- Generación de código en entornos aislados: la generación de Python a ~7 tokens/s permite prototipado y autocompletado en scripts, con soporte de tool calling para involucrar al sistema operativo.
- Investigación sobre cuantización MLX: el repositorio documenta la sustitución de proyecciones concretas y la verificación byte a byte, y sirve como caso de estudio replicable para repacking selectivo de pesos.
- Pruebas de decodificación especulativa con MTP: los pesos MTP están incluidos, pero desactivados en los benchmarks; sirven para experimentos de decodificación con borradores en Apple silicon.
- Evaluación de riesgos de versiones sin filtros: la variante "Uncensored" resulta útil para estudiar tasas de rechazo, alucinaciones y contenido inseguro, con la advertencia de que los tests publicados no miden esos indicadores.
- Parseo de llamadas a herramientas y agentes: el repositorio reporta acierto en parseo de herramientas, lo que permite integrar el modelo en pipelines de agentes con herramientas locales en un Mac.

## Benchmarks y rendimiento

| Métrica (M5 Max · 128 GiB, oMLX 0.8.6rc2) | Valor |
|---|---:|
| Decodificación Metal, mediana de 3 | 10,95 tokens/s |
| Explicación en chino, una ejecución | 8,33 tokens/s |
| Generación Python, una ejecución | 6,82 tokens/s |
| Tiempo hasta primer token en Metal, mediano | 3.774,71 ms |
| oMLX HTTP extremo a extremo, mediana de 3 | 9,48 tokens/s |
| oMLX HTTP primer evento no vacío, mediano | 1.961,01 ms |
| Tiempo de carga | 6,36 s |
| Asignación pico de MLX | 34,36 GiB |
| Acierto funcional (aritmética, chino, retrieval, tool parsing, visión) | 5/5 |

Con la proporción de expertos residentes fijada al 12,5 % (48/384 expertos por capa), la generación de chino y Python vía oMLX alcanza medianas de 8,23 y 7,10 tokens/s, respectivamente, con 3 prompts por tipo y 128 tokens generados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria: con descarga de expertos a SSD y 48/384 expertos residentes, la asignación pico de MLX es de 34,36 GiB. El repositorio completo ocupa 313,3 GB en disco, más espacio para cachés y sistema.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada. No se documentan pruebas en GPUs NVIDIA, aunque la lógica de MoE cuantizado sugiere que una A100 80 GB o una H100 serían insuficientes para los 95.000 millones de parámetros sin descarga similar; no disponemos de datos de esas configuraciones.
- Cabe en GPUs de consumo: no hay datos para RTX 4090 u otras; el formato MLX es específico de Apple silicon.
- Despliegue: oMLX (0.8.6rc2 probado) con Metal, Engram SSD activado, MoE SSD offload, 12,5 % de expertos residentes y DSpark desactivado. También existen builds del mismo autor en GGUF y EXL3, lo que abre la puerta a llama.cpp y ExLlamaV2, aunque no se documentan resultados.
- Latencia/throughput: 10,95 tokens/s (Metal) y 9,48 tokens/s (HTTP); primer token en 1,96 s por HTTP y 3,77 s en Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e (este) | 95,07 mil M | no disponible | 10,95 tokens/s en M5 Max | MIT | Hugging Face (MLX) |
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e | no disponible | no disponible | medido en el mismo M5 Max, más lento que oQ2e | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e | no disponible | no disponible | medido en el mismo M5 Max, más lento que oQ2e | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF / EXL3 | 95,07 mil M (mismo base) | no disponible | no disponible | MIT | Hugging Face |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp | 95,07 mil M | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de comparativas con modelos de otros autores ni con datos de accuracy.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; los idiomas cubiertos son solo chino e inglés.
- Alucinación: no se han publicado métricas de exactitud ni de tasa de alucinación; las pruebas 5/5 cubren funcionalidad básica, no precisión amplia.
- "Uncensored" no equivale a libre de rechazos: el autor advierte de que las respuestas pueden incluir negativas, errores o contenido inseguro.
- Limitación de hardware: los 313 GB de repositorio y la necesidad de SSD con espacio libre abundante restringen su uso; no hay datos de despliegue en GPU NVIDIA.
- Contexto e idiomas: la longitud de contexto no está especificada y no hay cobertura de idiomas fuera de zh/en.
- Licencia: MIT aparece en la ficha, pero el modelo deriva de DeepSeek V4.1 Flash 1214; conviene revisar la licencia del modelo base antes de uso comercial.
- Producción: los benchmarks miden velocidad con prompts cortos y 64-128 tokens generados; no caracterizan estabilidad a contextos largos ni concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante no cuantizada "XBY Uncensored": https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- oMLX (runtime): https://github.com/jundot/omlx
- Informe de rendimiento en Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/M5-Max.md
- Resultados Metal (JSON): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/results.json
- Resultados HTTP (JSON): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/http-results.json
- Comparativa Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/Mac-comparison.md
- Datos de comparativa (JSON): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/benchmarks/comparison.json
- Checksums: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e/blob/main/LICENSE
- Variantes del mismo autor: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e , https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e , https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF , https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
