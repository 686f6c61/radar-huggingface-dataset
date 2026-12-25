# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen

Xylolabs/gemma-4-12B-it-MLX-4bit es una cuantización de 4 bits en formato MLX de google/gemma-4-12B-it, el modelo de la familia Gemma 4 de Google DeepMind desarrollado para ejecución local en dispositivos Apple Silicon. Xylolabs convierte los pesos del modelo base a MLX y los cuantiza por debajo de 4,5 bits por peso, produciendo un repositorio de 6,9 GB que puede ejecutarse con la librería `mlx-lm` en Macs con memoria unificada limitada.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE), soporta hasta 256 000 tokens de contexto en los modelos medianos y mantiene capacidades multimodales nativas (texto, imagen, vídeo y audio) en las variantes E2B, E4B y 12B. Esta versión concreta de Xylolabs es solo texto, según la model card, y está pensada para despliegues con restricciones de memoria.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B de la gama Gemma 4 en hardware de consumo Apple sin cuantización adicional, con métricas de fidelidad frente a los pesos BF16 publicadas por el autor (KL de 0,688582 en formato chat y 76,06 % de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4 12B Unified (encoder-free); pesos convertidos a MLX. Dense o MoE no especificado para la variante 12B en la informacion disponible |
| Parametros totales | 12B (segun el nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens en los modelos medianos de Gemma 4 (la model card de Xylolabs no lo detalla para esta cuantizacion) |
| Tipos de cuantizacion | 4 bits (por debajo de 4,5 bpw); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas segun la model card de Gemma 4; no detallado para esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato `gemma4_unified`, cuantizado) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-12B-it, es un modelo multimodal de Google DeepMind que procesa texto, imagen, vídeo y audio de forma nativa sin encoders separados (enfoque encoder-free). La familia Gemma 4 incluye arquitecturas densas y MoE, con tamaños E2B, E4B, 12B, 26B A4B y 31B, y está optimizada para ejecución en dispositivos locales. La model card de Gemma 4 menciona mejoras en razonamiento con modos de pensamiento configurables, ventanas de contexto de 128K en modelos pequeños y 256K en modelos medianos, y capacidades de function calling nativo.

Xylolabs no ha realizado entrenamiento adicional: convierte los pesos de google/gemma-4-12B-it a MLX y los cuantiza a 4 bits. La model card del autor indica que la cuantización se evalúa frente a los pesos MLX BF16 del mismo modelo usando WikiText-2 y un conjunto held-out, con métricas de divergencia KL y coincidencia top-1. No se proporcionan datos sobre el conjunto de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat integrada.
- Razonamiento con modos de pensamiento configurables (según la familia Gemma 4).
- Capacidades multimodales en el modelo base: texto, imagen con relación de aspecto y resolución variables, vídeo y audio nativo en la variante 12B. Esta cuantización de Xylolabs se distribuye como pesos solo de texto para `mlx-lm`.
- Soporte multilingüe en más de 140 idiomas (modelo base).
- Function calling y capacidades agénticas nativas (modelo base).
- Generación de código y tareas de razonamiento (modelo base).
- Ejecución local en Apple Silicon mediante `mlx-lm` (versión 0.32.2 documentada).

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en un Mac con memoria unificada suficiente, ofreciendo conversaciones multi-turno sin conexión a la nube.
- Generación de código en entornos de desarrollo locales: con el modelo base orientado a coding y function calling, puede integrarse en editores o agentes de código que corran localmente en Apple Silicon para autocompletado y refactorización.
- Procesamiento de documentos largos: con la ventana de contexto de hasta 256K tokens del modelo base, puede resumir o analizar documentos extensos en local, sujeto a la memoria disponible.
- Atención al cliente automatizada en dispositivos: despliegue en portátiles o mini-PCs con Apple Silicon para gestionar conversaciones multi-turno con contexto largo sin depender de APIs externas.
- Prototipado de agentes con tool calling: el modelo base soporta function calling nativo, por lo que puede usarse en prototipos de agentes multi-paso ejecutados localmente.
- Análisis de texto multilingüe: con soporte para más de 140 idiomas en el modelo base, puede clasificar, traducir o resumir contenido en múltiples idiomas en un entorno local.
- Investigación en cuantización: sirve como referencia práctica para evaluar el impacto de la cuantización de 4 bits en la calidad de un modelo de 12B, con métricas KL y top-1 publicadas frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta) | 6,896 | 1,145092 | 62,83 % | 0,688582 | 76,06 % | 0,724360 | 72,08 % | 6/7 |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32 % | 0,179488 | 89,66 % | 0,186692 | 88,50 % | - |
| Xylolabs MLX 6-bit | 9,676 | 0,389066 | 81,03 % | 0,194013 | 89,11 % | 0,302420 | 85,05 % | - |
| Xylolabs MLX 3-bit | 5,071 | 2,345752 | 46,72 % | 1,708824 | 60,41 % | 2,014449 | 53,67 % | 7/7 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 6,9 GB; en Apple Silicon con memoria unificada se recomienda al menos 12-16 GB de RAM para dejar margen al contexto y a los buffers de inferencia (estimación orientativa, no publicada por el autor).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX; no aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU de consumo: sí, en Macs con al menos 12-16 GB de memoria unificada; no en GPUs NVIDIA de consumo sin conversión previa a otro formato.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 documentada) con `mlx_lm.generate` y `mlx_lm.chat`; el autor enlaza a la guía de Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B (sin verificar) | no detallado en la cuantizacion; hasta 256K en Gemma 4 | Chat KL 0,688582; top-1 76,06 % | Apache 2.0 | Hugging Face, formato MLX, 432 descargas |
| Xylolabs/gemma-4-12B-it-MLX-6bit | 12B (sin verificar) | no detallado | Chat KL 0,194013; top-1 89,11 % | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B (sin verificar) | no detallado | Chat KL 0,179488; top-1 89,66 % | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-12B-it (base) | 12B | 256K (modelos medianos Gemma 4) | Referencia BF16 | Apache 2.0 | Hugging Face, formato MLX original |

No se dispone de datos de modelos equivalentes de terceros en la información proporcionada para comparar parámetros, contexto y rendimiento de tareas.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una degradación medible: la KL en formato chat sube a 0,688582 y la coincidencia top-1 baja al 76,06 %, frente al 8-bit (KL 0,179488, top-1 89,66 %). En texto sin plantilla de chat la degradación es mayor (KL 1,145092, top-1 62,83 %).
- La model card del autor advierte de que, en texto sin plantilla de chat, este modelo ajustado por instrucciones produce una KL alta; los desarrolladores no deberían usar el modelo fuera de la plantilla de chat en producción.
- Solo texto: aunque el modelo base Gemma 4 12B soporta imagen, vídeo y audio, esta distribución de Xylolabs se anuncia como pesos MLX solo de texto para `mlx-lm`; las capacidades multimodales no están garantizadas en esta versión.
- Riesgo de alucinación: no hay datos específicos publicados para esta cuantización; aplica el riesgo general de los modelos de 12B en tareas de conocimiento.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; los modelos de la familia Gemma pueden heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero debe conservarse la licencia y los avisos (`LICENSE` y `NOTICE` en el repositorio).
- Plataforma: el formato MLX es específico de Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en entornos Linux/CUDA sin conversión.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir del nombre del modelo sin comprobar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
