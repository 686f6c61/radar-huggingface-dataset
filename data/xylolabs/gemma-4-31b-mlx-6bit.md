# Xylolabs/gemma-4-31B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-31B-MLX-6bit` es una cuantización de 6 bits en formato MLX del modelo `google/gemma-4-31B`, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. No es un modelo entrenado desde cero, sino una conversión de pesos con cuantización post-entrenamiento orientada a reducir el espacio en disco y la memoria necesaria sin degradar apreciablemente la calidad respecto al original en BF16.

El modelo base, Gemma 4 31B de Google DeepMind, es un modelo multimodal de texto e imagen con salida de texto, ventana de contexto de hasta 256 000 tokens y soporte multilingüe en más de 140 idiomas. La familia Gemma 4 combina arquitecturas densas y de mezcla de expertos (MoE), con atención híbrida que alterna ventana deslizante local y atención global, y modos de razonamiento configurables.

La relevancia de esta variante concreta es práctica: permite ejecutar un modelo de 31B en equipos Apple con memoria unificada, ocupando 25,9 GB en disco, con una fidelidad medida frente a BF16 de 97,15 % de acuerdo top-1 en WikiText-2 y una divergencia KL de 0,004053.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (ventana deslizante local + atención global), p-RoPE y claves/valores unificados en capas globales; el modelo base 31B es denso según la información disponible |
| Parametros totales | 31B (según el nombre del modelo base; no verificado en la información proporcionada) |
| Parametros activos | No aplica (variante densa; el recuento de parámetros no está verificado) |
| Longitud de contexto | Hasta 256 000 tokens en los modelos medianos de Gemma 4 (aplicable al modelo base) |
| Tipos de cuantizacion | 6 bits (esta release); la misma serie ofrece 3, 4 y 8 bits en MLX |
| Idiomas soportados | Más de 140 idiomas según la documentación de Gemma 4; el campo de idiomas de esta ficha aparece como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (repo de 25,9 GB) |

## Arquitectura y entrenamiento

Esta release no incluye entrenamiento propio: los pesos proceden de `google/gemma-4-31B` (revisión `5bbc2fb1c1b2`) y han sido convertidos y cuantizados a 6 bits por Xylolabs. El modelo base emplea una arquitectura de atención híbrida que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE).

La familia Gemma 4 se publica en variantes preentrenadas y ajustadas por instrucciones, con tamaños E2B, E4B, 12B, 26B A4B y 31B. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni de si se aplicaron técnicas concretas de RLHF o DPO. La cuantización de Xylolabs se evalúa con `mlx-lm` en una NVIDIA H200 frente a BF16 sobre WikiText-2, datos de chat y texto reservado, reportando divergencia KL y acuerdo top-1.

## Capacidades

- Generación de texto y razonamiento, con modos de pensamiento configurables en la familia Gemma 4.
- Entrada multimodal de imagen con soporte de relación de aspecto y resolución variables; el pipeline declarado es `image-text-to-text`.
- Soporte de vídeo en el modelo base; audio nativo solo en las variantes E2B, E4B y 12B, no en la 31B.
- Capacidades de código y flujos agénticos, con llamada a funciones nativa según la documentación de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüismo en más de 140 idiomas según la documentación del modelo base.
- Contexto largo de hasta 256 000 tokens en los modelos medianos de la familia.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a la ventana de hasta 256 000 tokens del modelo base, manteniendo el historial completo sin truncar.
- Generación de código en producción: el soporte nativo de llamada a funciones permite integrarlo en pipelines de CI/CD para generar parches, resúmenes de cambios o tests a partir de descripciones y contexto del repositorio.
- Agentes autónomos multi-paso: la combinación de razonamiento configurable y function calling lo hace adecuado para orquestar herramientas externas en tareas de investigación o automatización.
- Análisis de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en una sola pasada.
- Asistente local en Apple Silicon: la cuantización de 6 bits en MLX permite ejecutar el modelo en un Mac con memoria unificada suficiente, útil para prototipado y uso personal sin depender de la nube.
- Procesamiento multilingüe: con más de 140 idiomas en el modelo base, sirve para traducción, resumen y clasificación de contenido en idiomas minoritarios.
- Razonamiento sobre textos largos: informes, contratos o documentación técnica de decenas de miles de tokens pueden analizarse en una única ventana de contexto.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16, medidas con `mlx-lm` en una NVIDIA H200:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 25,88 GB | 0,004053 | 97,15 % | 0,002018 | 98,24 % | 0,003243 | 97,22 % | 7/7 |
| Xylolabs MLX 8-bit | 32,60 GB | 0,002090 | 97,67 % | 0,001199 | 98,45 % | 0,001777 | 97,94 % | no disponible |
| Xylolabs MLX 4-bit | 17,73 GB | 0,031661 | 93,23 % | 0,021049 | 94,20 % | 0,032489 | 92,84 % | no disponible |
| Xylolabs MLX 3-bit | 15,194 GB | 0,104080 | 87,33 % | 0,056169 | 90,75 % | 0,114637 | 87,53 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantización ni para el modelo base.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 25,9 GB en disco; la inferencia requiere al menos esa cantidad de memoria más el espacio para la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (series M); la model card reporta mediciones de precisión en una NVIDIA H200, pero la ejecución con `mlx-lm` es específica de Apple.
- Cabe en GPU de consumo: en Apple Silicon, sí, en equipos con 32 GB o más de memoria unificada; en GPU NVIDIA de consumo no es el formato objetivo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-31B-MLX-6bit --prompt "Hello"`), con guía de ejecución en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-6bit | 31B (base) | 256K (base) | 6 bits MLX | Apache 2.0 | Hugging Face, 140 descargas |
| Xylolabs/gemma-4-31B-MLX-8bit | 31B (base) | 256K (base) | 8 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-31B-MLX-4bit | 31B (base) | 256K (base) | 4 bits MLX | Apache 2.0 | Hugging Face |
| google/gemma-4-31B | 31B | 256K | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma serie y al modelo base, que son las alternativas documentadas en la información disponible; no se dispone de datos de modelos de otros fabricantes para comparar.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una degradación medible frente a BF16 (KL de 0,004053 en WikiText-2), pequeña pero no nula.
- El formato MLX está orientado a Apple Silicon; no es directamente desplegable en GPU NVIDIA con vLLM o TGI sin conversión.
- El modelo base es multimodal, pero esta cuantización solo declara el pipeline `image-text-to-text`; no se confirma soporte de vídeo o audio en la variante cuantizada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de la licencia de Gemma 4 enlazados por Google para el modelo base.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento (datos, RLHF/DPO), lo que limita la evaluación de riesgos en producción.
- La ficha tiene pocas descargas (140) y cero likes, por lo que la validación comunitaria de esta cuantización es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
