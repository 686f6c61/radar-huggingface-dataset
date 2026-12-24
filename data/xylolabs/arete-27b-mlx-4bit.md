# Xylolabs/Arete-27B-MLX-4bit

## Resumen

Arete-27B-MLX-4bit es una cuantización de 4 bits en formato MLX de NousResearch/Arete-27B, publicada por Xylolabs para ejecutar el modelo en Apple Silicon mediante ml-explore/mlx-lm. El modelo base es un transformer de 27.000 millones de parámetros de Qwen3.5 (tag `qwen3_5`) orientado a generación de texto conversacional; esta variante reduce el peso del checkpoint a 15,49 GB con pesos mixtos de 4, 6 y 8 bits y normalizaciones, escalas y sesgos en BF16.

La relevancia de la ficha radica en que permite ejecutar un modelo de 27B en Macs de gama alta con memoria unificada: desde 24 GB (ventana de 8K) hasta 256 GB (32K). El autor publica métricas de degradación frente a la referencia BF16 (KL media de 0,0196 en WikiText-2 y 93,39% de acuerdo top-1), lo que permite cuantificar el coste de la cuantización antes de desplegarla. El repo acumula 265 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 27.000 millones (según el nombre del modelo y el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (hasta 8K con 24 GB de memoria unificada, según el autor) |
| Tipos de cuantizacion | MLX affine mixta: 4-bit/6-bit/8-bit, grupo g=64, OBS, BF16 en norms/scales/biases |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `mlx`) |
| Tamano del repo | 15,5 GB |
| Modelo base | NousResearch/Arete-27B (revision `108f0afb`) |
| Biblioteca y pipeline | `mlx` / `text-generation` |
| Fecha de creacion / actualizacion | 2026-12-03 / 2026-12-23 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3.5 de NousResearch/Arete-27B, según los tags `qwen3_5` y `base_model:NousResearch/Arete-27B`. La model card no documenta número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF, DPO o entrenamiento por refuerzo; tampoco detalla innovaciones del modelo base.

La innovación de esta ficha concreta es el proceso de cuantización: cuantización affine mixta con asignación por grupo de 64 pesos, diferentes precisiones (4, 6 y 8 bits) según la capa, uso de OBS (Optimal Brain Surgeon) para compensar el error y mantenimiento de normas, escalas y sesgos en BF16. El autor compara esta configuración con una variante de 8 bits del mismo modelo base, detallada en la sección de rendimiento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: no disponible información específica del modelo.
- Generación de código: no disponible información específica del modelo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Visión: no disponible; los tags no incluyen multimodalidad.
- Capacidad diferencial: inferencia optimizada para Apple Silicon vía MLX con cuantización selectiva.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` en MacBooks de 24 GB o más para conversaciones de uso personal sin depender de la nube, aprovechando los 8K-32K de contexto.
- Prototipado de aplicaciones RAG en portátil: con 32K de contexto en Macs de 36 GB o superiores, el modelo puede recibir varios documentos largos en el prompt para resumen, pregunta-respuesta o extracción de información.
- Investigación offline: evaluar el comportamiento de un modelo de 27B en entornos sin conexión (laboratorio, trabajo de campo) donde no es viable subir datos a servicios externos.
- Generación de texto en lotes: procesar prompts en local en Apple Silicon para tareas de redacción, clasificación o paráfrasis, usando MLX como backend.
- Desarrollo de pipelines MLX: usar el checkpoint como banco de pruebas para medir el impacto de la cuantización 4-bit frente a 8-bit y BF16 en la tarea concreta del desarrollador.
- Estudio de cuantización: comparar las métricas de degradación publicadas (KL y top-1) con evaluaciones propias para calibrar la pérdida de calidad de la cuantización mixta en tareas específicas.

## Benchmarks y rendimiento

El autor publica métricas de degradación de cuantización frente a la referencia BF16: divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 15,49 GB | 0,019636 | 93,39% | 0,034444 | 93,48% |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001099 | 98,30% | 0,001382 | 98,72% |

No se han publicado resultados de benchmarks de razonamiento, código o matemáticas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 15,49 GB de pesos en disco; el tamaño de la cuantización es 15,49 GB, por lo que la inferencia necesita al menos ese espacio más la caché KV.
- Configuraciones indicadas por el autor:

| Hardware | Memoria unificada | Contexto soportado |
|---|---:|---:|
| MacBook Pro / Mac mini | 24 GB | 8K |
| MacBook Pro | 36 GB | 32K |
| MacBook Pro / Mac mini | 48 GB | 32K |
| MacBook Pro / Mac Studio | 64 GB | 32K |
| Mac Studio | 128 GB | 32K |
| Mac Studio Ultra | 256 GB | 32K |

- GPU recomendadas: hardware Apple Silicon con memoria unificada; no hay soporte documentado para CUDA (NVIDIA A100, H100, RTX 4090) al estar cuantizado en MLX.
- Despliegue: `mlx_lm.generate`, ml-explore/mlx-lm, y la guía de Model Zoo del autor. vLLM, llama.cpp, Ollama y TGI no están mencionados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano (cuant.) | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-MLX-4bit | 27B | 8K-32K según memoria | 15,49 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Arete-27B-MLX-8bit | 27B | no disponible (misma familia) | 28,58 GB | Apache 2.0 | Apple Silicon (MLX) |
| NousResearch/Arete-27B (base) | 27B | no disponible | no disponible (BF16) | Apache 2.0 (heredada) | Multiplataforma |

Otras alternativas de cuantización para 27B en la misma categoría no están documentadas en la información disponible.

## Limitaciones y advertencias

- Degradación de calidad inherente a la cuantización: frente a BF16, el 4-bit OBS tiene una KL de 0,0196 en WikiText-2 y un acuerdo top-1 del 93,39%, peor que la variante 8-bit (KL 0,0011, top-1 98,30%).
- Plataforma restringida: está cuantizado en MLX, por lo que solo es utilizable en Apple Silicon con ml-explore/mlx-lm; no es directamente portable a CUDA, llama.cpp ni vLLM.
- Contexto limitado según memoria: en Macs de 24 GB el contexto efectivo baja a 8K; el máximo publicado es 32K, inferior a otras ventanas de modelos actuales.
- Idiomas no documentados: la model card no lista lenguas soportadas, por lo que no se puede garantizar el comportamiento en castellano u otros idiomas.
- Riesgo de alucinación: no se ha publicado ningún dato de evaluación de veracidad o fiabilidad; como en cualquier modelo de cuantización 4-bit, pueden aparecer errores adicionales en tareas sensibles a precisión numérica.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de copyright y la licencia; verificar las condiciones del modelo base NousResearch/Arete-27B, ya que el checkpoint derivado hereda su licencia.
- El recuento de parámetros no está verificado por el autor y no debe inferirse a partir del tamaño del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/arete-27b-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit/blob/main/BENCHMARKS.md
