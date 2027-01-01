# Xylolabs/Ling-3.3-flash-MLX-3bit

## Resumen

Ling-3.3-flash-MLX-3bit es una cuantización en 3 bits, en formato MLX, del modelo inclusionAI/Ling-3.3-flash, publicada por Xylolabs para su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo original es un mixto de expertos (MoE) multimodal nativo de 560B parámetros totales y 25B activos por token, con una ventana de contexto de 1M tokens y soporte de texto, imagen y vídeo. Esta versión cuantizada conserva únicamente la modalidad de texto y reduce el peso en disco a 257,2 GB frente a los 566,7 GB de la versión FP8 original.

La ficha resulta relevante porque una cuantización de 3 bits de un MoE de 560B parámetros permitiría, según el autor, ejecutar el modelo en un Mac con 512 GB de memoria unificada, un escenario inusual para modelos de esta escala. El modelo base declara mejoras sustanciales frente a Ling-3.2-flash en razonamiento científico, automatización de flujos multi-paso y fiabilidad factual, con una puntuación de 41 en el Artificial Analysis Intelligence Index v5.1.1. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) multimodal nativa, tipo `bailing_moe_v3_vl` según los tags del repositorio |
| Parametros totales | 560B (modelo base) |
| Parametros activos | 25B por token (modelo base) |
| Longitud de contexto | 1M tokens (modelo base); el autor de la cuantización indica un consumo de unos 266,6 GB con contexto de 32K |
| Tipos de cuantizacion | 3 bits (MLX); existe también una versión de 4 bits del mismo autor |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | MIT |
| Formato de pesos | MLX (`safetensors`), 257,2 GB |

Nota: el recuento de parámetros del repositorio figura sin verificar y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Arquitectura y entrenamiento

El modelo base es un mixto de expertos multimodal nativo con 560B parámetros totales y 25B activos por token, capaz de procesar entradas de texto, imagen y vídeo en una ventana de 1M tokens. El identificador de arquitectura que aparece en los tags del repositorio es `bailing_moe_v3_vl`. La cuantización publicada por Xylolabs aplica pesos de 3 bits en formato MLX sobre ese modelo y elimina las capacidades de imagen y vídeo: el resultado es un modelo solo de texto. El autor indica que no incluye el draft model DSpark de inclusionAI porque `mlx-lm` no puede deshacer tokens rechazados en capas de atención lineal, lo que sugiere que el modelo base emplea atención lineal en alguna parte de su arquitectura; no se dispone de más detalle sobre el diseño interno.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base incluye una capacidad de razonamiento explícito (etiquetas think) que puede desactivarse en el servidor MLX mediante el argumento `--chat-template-args '{"enable_thinking": false}'`. La cuantización de 3 bits reporta una divergencia KL de 0,0974 en el conjunto de chat frente a los pesos FP8 de inclusionAI, con un 90,1% de coincidencia en top-1; la versión de 4 bits del mismo autor alcanza 0,0568 de KL y 93,0% de top-1.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento activable o desactivable mediante la plantilla de chat.
- Capacidad de automatización de flujos multi-paso y agentes, reflejada en la evaluación AutomationBench-AA del modelo base (78,7).
- Comprensión y generación de código orientada a tareas de ingeniería (evaluada en el modelo base con FrontierCode-AA 2.0, ProgramBench, SWE-Marathon v1.2 y FrontierSWE v2).
- Razonamiento científico y resolución de problemas complejos (Terminal-Bench-Science 0.1: 39,0%; HLE Diamond: 37,1).
- Comprensión de documentos profesionales (GDP.pdf: 38,0% de tareas con todos los requisitos cumplidos).
- Multilingüismo limitado a inglés y chino.
- La cuantización MLX 3 bits **no soporta** imagen ni vídeo; solo texto.
- No se incluye el draft model DSpark para decodificación especulativa.

## Casos de uso

- Automatización de flujos multi-paso en un Mac de 512 GB: el modelo puede gestionar cadenas de tareas con llamadas a herramientas y razonamiento intermedio, ya que la cuantización cabe en memoria unificada y la versión base obtiene 78,7 en AutomationBench-AA.
- Asistente de código en local: con capacidades de agente y evaluación en SWE-Marathon v1.2 y FrontierSWE v2, puede integrarse en un entorno de desarrollo sobre Apple Silicon para tareas de generación y corrección de código sin depender de la nube.
- Análisis de documentos largos en inglés o chino: la ventana de contexto de 1M tokens del modelo base permite procesar manuales, informes o expedientes extensos; en esta cuantización conviene limitarse a contextos de 32K para no superar los ~266,6 GB de memoria indicados por el autor.
- Atención al cliente automatizada en inglés y chino: conversaciones multi-turno con modo de pensamiento desactivable para reducir latencia en respuestas simples.
- Servidor local de inferencia con API compatible con OpenAI: `mlx_lm.server` expone un endpoint `/v1/chat/completions` que permite conectar clientes existentes sin cambios de código.
- Razonamiento científico y técnico asistido: el modelo base mejora de 19,1% a 39,0% en Terminal-Bench-Science 0.1, lo que lo hace adecuado para consultas técnicas en un entorno aislado.
- Prototipado de agentes de investigación con contexto largo: útil para desarrolladores que quieran experimentar con un MoE de gran escala en local antes de desplegarlo en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de la cuantización MLX 3 bits en la información disponible. El autor sí publica métricas de fidelidad frente a los pesos FP8 del modelo base:

| Metrica | MLX 3-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 257,2 GB | 325,7 GB |
| KL, chat | 0,0974 | 0,0568 |
| KL, WikiText-2 | 0,0926 | 0,0321 |
| KL, held-out | 0,0613 | 0,0261 |
| KL, 32K tokens | 0,0837 | 0,0282 |
| Top-1 | 90,1% | 93,0% |

Datos del modelo base (Ling-3.3-flash) recogidos en la model card:

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas completas) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinación) | 34,7% | 20,8% |
| AA-Omniscience (precisión) | 31,8% | 34,0% |

## Requisitos de hardware

- Memoria: 257,2 GB para los pesos y aproximadamente 266,6 GB con un contexto de 32K, según el autor; recomienda un Mac de 512 GB de memoria unificada.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en GPUs de centro de datos individuales de 80 GB (A100, H100); se requiere memoria unificada de Apple Silicon de gran capacidad o configuraciones multi-GPU con el modelo base.
- Opciones de despliegue: `mlx-lm` (versión >= 0.32.2) mediante `mlx_lm.server`, con `--trust-remote-code` para cargar `ling33_mlx.py` del repositorio. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Existe una alternativa del mismo autor para una sola GPU, Ling-3.3-flash-Strata, y una versión de 4 bits de 325,7 GB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ling-3.3-flash-MLX-3bit (esta ficha) | 560B totales / 25B activos (base) | 1M (base); 32K recomendado con 266,6 GB | MIT | Solo texto, MLX 3 bits, 257,2 GB |
| Ling-3.3-flash-MLX-4bit | 560B totales / 25B activos (base) | 1M (base) | MIT | Solo texto, MLX 4 bits, 325,7 GB; KL 0,0568 y top-1 93,0% |
| Ling-3.3-flash (base, FP8) | 560B totales / 25B activos | 1M | No disponible en la información proporcionada | Multimodal (texto, imagen, vídeo), 566,7 GB |
| Ling-3.2-flash | Mismo orden de escala | No disponible | No disponible | Generación anterior; índice 30 frente a 41 |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría y escala.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce una degradación medible: KL de 0,0974 en chat y 90,1% de coincidencia top-1 frente a los pesos FP8, peor que la versión de 4 bits (0,0568 y 93,0%).
- El modelo solo procesa texto; no conserva las capacidades de imagen y vídeo del modelo base.
- Soporte de idiomas limitado a inglés y chino; no se ha validado para castellano.
- No incluye el draft model DSpark, por lo que no se beneficia de la decodificación especulativa del modelo base.
- El modelo base presenta una tasa de alucinación del 20,8% en AA-Omniscience según su model card; conviene validar las salidas en producción.
- Licencia MIT, que permite uso comercial sin restricciones conocidas; el repositorio incluye un fichero NOTICE que debe revisarse.
- Requiere `--trust-remote-code` para ejecutar `ling33_mlx.py`, lo que implica aceptar código distribuido con el repositorio.
- Los pesos ocupan 257,2 GB y la memoria recomendada es de 512 GB en Apple Silicon; no es desplegable en GPUs convencionales sin recurrir a otras variantes.
- No se han publicado datos de sesgos, ni de entrenamiento (tokens, dataset, RLHF/DPO) en la información disponible.
- El recuento de parámetros del repositorio figura sin verificar.

## Enlaces

- [Hugging Face: Xylolabs/Ling-3.3-flash-MLX-3bit](https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit)
- [Modelo base: inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)
- [Versión MLX 4-bit](https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-4bit)
- [Versión para una GPU: Ling-3.3-flash-Strata](https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata)
- [Draft model DSpark de inclusionAI](https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark)
- [Guía de ejecución de Model Zoo](https://modelzoo.xylolabs.com/m/ling-3.3-flash-mlx-3bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [ModelScope: inclusionAI/Ling-3.3-flash](https://modelscope.cn/models/inclusionAI/Ling-3.3-flash)
- [Página de inclusionAI en Hugging Face](https://huggingface.co/inclusionAI)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit/blob/main/BENCHMARKS.md)
- [Ling-3.2-flash (generación anterior)](https://huggingface.co/inclusionAI/Ling-3.2-flash)
