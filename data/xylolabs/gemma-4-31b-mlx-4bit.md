# Xylolabs/gemma-4-31B-MLX-4bit

## Resumen

Xylolabs/gemma-4-31B-MLX-4bit es una cuantización de 4 bits en formato MLX de google/gemma-4-31B, el modelo multimodal de 31.000 millones de parámetros publicado por Google DeepMind. La ficha corresponde a un artefacto derivado, no al modelo original: Xylolabs convierte los pesos del modelo base a MLX para su uso con `mlx-lm` en hardware Apple Silicon (unified memory), con un tamaño de repositorio de 17,8 GB.

El modelo base forma parte de la familia Gemma 4, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con ventana de contexto de hasta 256K tokens en los modelos medianos, soporte multimodal de texto, imagen y vídeo (y audio en E2B, E4B y 12B), más de 140 idiomas, modos de razonamiento configurables y function calling nativo.

La relevancia de esta versión radica en que permite ejecutar un modelo de 31B en equipos Apple con memoria unificada desde 36 GB, algo inviable con los pesos BF16 originales. La cuantización mantiene una fidelidad declarada del 93,3 % en top-1 frente a BF16 en WikiText-2, con una divergencia KL de 0,0313, según las métricas del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4); el modelo base pertenece a la familia con variantes densas y MoE, pero no se especifica qué variante es el 31B |
| Parámetros totales | 31B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | 32K tokens en la configuración de ejecución recomendada por el autor (hasta 256K en el modelo base según la model card de Google) |
| Tipos de cuantización | 4 bits (MLX); el autor ofrece también una versión de 8 bits |
| Idiomas soportados | No disponibles en esta ficha; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (requiere `mlx-lm`) |

## Arquitectura y entrenamiento

El artefacto es una cuantización a 4 bits del modelo google/gemma-4-31B. Según la model card del modelo base, Gemma 4 combina arquitecturas densas y Mixture-of-Experts, procesa texto, imagen con relación de aspecto y resolución variables y vídeo (además de audio en los tamaños menores), e incorpora modos de razonamiento configurables, soporte nativo del rol `system` y function calling. Los detalles concretos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información disponible.

La cuantización de Xylolabs se ha medido frente a los pesos MLX BF16 del modelo mediante divergencia KL y tasa de acuerdo top-1 sobre tres conjuntos: WikiText-2, chat sin procesar y texto retenido. El changelog indica que los pesos base de 4 bits se reemplazaron el 2 de diciembre de 2026.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (el modelo base usa etiquetas think para el modo de razonamiento).
- Comprensión de imagen y vídeo en el modelo base; la pipeline declarada de esta ficha es `image-text-to-text`, aunque la model card del cuantizador describe los pesos como "text-only MLX weights" para `mlx-lm`.
- Generación de código y soporte de function calling nativo en el modelo base.
- Capacidades agénticas y razonamiento multi-paso en el modelo base.
- Soporte multilingüe amplio en el modelo base (más de 140 idiomas).
- Soporte del rol `system` nativo para conversaciones estructuradas.

## Casos de uso

- Asistencia local en Mac: ejecutar un modelo de 31B en Mac Studio o MacBook con Apple Silicon y memoria unificada desde 36 GB mediante `mlx-lm`, sin depender de la nube.
- Prototipado y evaluación offline: probar prompts, modos de razonamiento y flujos agénticos en local antes de pasar a un despliegue en servidor.
- Generación de código en estaciones de trabajo Apple: usar el modelo como asistente de programación con function calling, integrándolo en scripts y herramientas CLI.
- Procesamiento de documentos con contexto largo: aprovechar la ventana de 32K tokens de la configuración recomendada para resumir o extraer información de documentos extensos.
- Desarrollo de aplicaciones de escritorio privadas: integrar el modelo en apps macOS donde los datos no deben salir del dispositivo.
- Investigación reproducible: comparar el impacto de la cuantización 4-bit frente a 8-bit o BF16 usando las métricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del mismo modelo (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Raw chat KL | Raw chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,735 GB | 0,031330 | 93,275 % | 0,026509 | 93,784 % | 0,032655 | 93,255 % |
| Xylolabs MLX 8-bit | 32,600188 GB | 0,001769 | 97,853 % | 0,002050 | 98,275 % | 0,002043 | 98,000 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima recomendada: 36 GB (Mac Studio M5 Max, GPU de 32 núcleos) para la versión 4-bit de 17,7 GB con contexto de 32K.
- Configuraciones recomendadas por el autor: 48 GB y 128 GB (M5 Max, GPU de 40 núcleos) y 96 GB, 256 GB y 512 GB (M5 Ultra) con la versión 4-bit o 8-bit según memoria.
- Solo está soportado en hardware Apple Silicon con MLX; no se indica soporte para GPU NVIDIA ni AMD en esta ficha.
- Despliegue: `mlx-lm` versión 0.32.2, con el comando `mlx_lm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-4bit | 31B | 32K (configuración recomendada) | MLX 4-bit, 17,7 GB | Apache 2.0 | Hugging Face, 539 descargas |
| Xylolabs/gemma-4-31B-MLX-8bit | 31B | 32K (configuración recomendada) | MLX 8-bit, 32,6 GB | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | 31B | Hasta 256K (familia Gemma 4) | Pesos originales (BF16) | Apache 2.0 | Hugging Face |

El único comparable directo con datos es la versión de 8 bits del mismo autor, que ofrece mayor fidelidad (top-1 del 97,9 % frente al 93,3 % en WikiText-2) a cambio de casi el doble de tamaño.

## Limitaciones y advertencias

- El cuantizador describe los pesos como "text-only" para `mlx-lm`, aunque la pipeline declarada es `image-text-to-text`; la capacidad multimodal puede no estar disponible en esta conversión.
- La cuantización 4-bit reduce la fidelidad: aproximadamente un 6,7 % de desacuerdo top-1 frente a BF16 en WikiText-2, con posible degradación en tareas sensibles a precisión.
- El recuento de parámetros de 31B no está verificado en la ficha.
- El contexto recomendado por el autor es de 32K, inferior a los 256K del modelo base.
- Riesgo de alucinación y sesgos heredados del modelo base: no se documentan en la información disponible.
- El changelog indica un reemplazo de pesos el 2 de diciembre de 2026; verificar la versión de pesos descargada.
- Uso comercial permitido por la licencia Apache 2.0, con las obligaciones de atribución y aviso correspondientes (archivo NOTICE).
- Requiere `mlx-lm` 0.32.2 y hardware Apple Silicon; no es portable a otros ecosistemas sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Versión 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
