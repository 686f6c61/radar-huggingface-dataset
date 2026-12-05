# Xylolabs/gemma-4-31B-it-MLX-3bit

## Resumen

Gemma 4 31B IT MLX 3-bit es una cuantización de 3 bits del modelo instructivo google/gemma-4-31B-it, publicada por Xylolabs para su uso con la librería MLX de Apple. El modelo base es un transformer denso de Google DeepMind, parte de la familia Gemma 4, que procesa texto e imagen (la torre de visión se ha omitido en esta conversión) y genera texto, con soporte para más de 140 idiomas y una ventana de contexto de hasta 256K tokens en los modelos medianos. Esta versión concreta pesa 14,7 GB y está pensada para equipos con memoria unificada limitada, como un Mac de 24 GB.

La relevancia de esta ficha radica en que demuestra una cuantización calibrada por debajo de 4,5 bits por peso (3,84 bpw) con una precisión de precisión mixta por clase de tensor: embeddings en 8 bits, proyección de valores de atención en 6 bits y el resto de proyecciones lineales en 3 bits. Según la model card, esta build conserva el 100% de la precisión BF16 en una prueba de 7 preguntas y reduce a la mitad la divergencia KL del chat-template respecto a la cuantización estándar de mlx-lm en 3 bits (0,215754 frente a 0,436248).

El modelo resuelve el problema de ejecutar un modelo de 31B parámetros en hardware de consumo con memoria unificada, a costa de una pérdida notable de fidelidad (top-1 del 84,779% frente a BF16). Es una opción de compromiso para entornos con restricciones de memoria, no un sustituto del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, variante 31B) |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; 32K recomendados en esta build de 3 bits según la tabla de hardware |
| Tipos de cuantizacion | 3 bits afín con group_size=64 y escalas/sesgos en bfloat16; precisión mixta: embeddings 8 bits, v_proj 6 bits, q/k/o y mlp 3 bits, normas en bfloat16; 3,84 bpw |
| Idiomas soportados | Más de 140 idiomas (según la model card del modelo base); no se detalla lista en la información disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de Google DeepMind. La familia Gemma 4 incluye variantes densas y Mixture-of-Experts (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, vídeo y audio (audio nativo solo en E2B, E4B y 12B). Los modelos medianos alcanzan 256K tokens de contexto y están diseñados con modos de razonamiento configurables (thinking modes). No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo base.

Esta conversión concreta ha sido realizada por Xylolabs: se convirtieron los pesos a MLX y se cuantizaron con full-Hessian OBS (Optimal Brain Surgeon) y reconstrucción por bloques, según indica la model card. La torre de visión se ha omitido, por lo que la build es solo texto. La cuantización emplea precisión mixta por clase de tensor para preservar las capas más sensibles (embeddings y proyección de valores) a mayor precisión. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en esta build.

## Capacidades

- Generación de texto conversacional e instructivo, con plantilla de chat del modelo base.
- Razonamiento con modos de pensamiento configurables (thinking modes) heredados de Gemma 4.
- Generación de código y capacidades de agente mejoradas según la model card del modelo base.
- Multilingüe: más de 140 idiomas según la model card del modelo base.
- Capacidades multimodales del modelo base (imagen, vídeo y audio en algunas variantes): la torre de visión está omitida en esta build, por lo que no procesa imágenes.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible para esta build.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente en la información disponible para esta build.

## Casos de uso

- Asistente conversacional local en Mac de 24 GB: con 14,7 GB de pesos y contexto de 32K, el modelo cabe en memoria unificada de 24 GB y permite conversaciones multi-turno sin conexión, adecuado para prototipado y uso personal.
- Generación de texto y redacción en varios idiomas: al heredar el soporte de más de 140 idiomas del modelo base, sirve para tareas de traducción y redacción multilingüe en entornos con memoria limitada.
- Razonamiento asistido con modo thinking: para problemas de lógica o matemáticas donde el usuario puede tolerar mayor latencia a cambio de cadenas de razonamiento, activando el modo de pensamiento del modelo base.
- Prototipado de aplicaciones de código en local: generación y explicación de fragmentos de código en un portátil Apple Silicon, útil para desarrolladores que trabajan sin GPU dedicada.
- Evaluación de cuantizaciones: esta build sirve como referencia para comparar el equilibrio calidad/tamaño frente a las versiones 4, 6 y 8 bits del mismo autor, usando las métricas de KL y top-1 publicadas.
- Despliegue en pipelines de CI para pruebas de regresión de modelos: al ser un artefacto MLX reproducible con métricas documentadas (KL, top-1, answers), puede integrarse en validaciones automatizadas de calidad de cuantización.
- Educación e investigación: ejecución local de un modelo de 31B para experimentos docentes o de investigación sin infraestructura de servidor, aceptando la pérdida de fidelidad del 3 bits.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando cuantizaciones del mismo modelo base contra los pesos MLX BF16 (conversaciones en inglés y coreano con la plantilla de chat):

| Cuantizacion | Tamano | KL del chat-template | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| MLX 6-bit | 24,943 GB | 0,007726 | 97,676% | 7/7 |
| MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| MLX 3-bit (esta build) | 14,726 GB | 0,215754 | 84,779% | 7/7 |

El autor indica que la build de 3 bits reduce a la mitad la KL del chat-template frente a la cuantización estándar de mlx-lm en 3 bits (0,215754 frente a 0,436248). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 14,7 GB de pesos en esta build de 3 bits; con contexto de 32K se recomienda un equipo de 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada; la model card cita Mac de 24 GB, Mac Studio M5 Max de 32 y 40 núcleos de GPU, y Mac Studio M5 Max/Ultra con 64-512 GB para las variantes de mayor precisión.
- Cabe en GPU de consumo: sí, en Apple Silicon de 24 GB o más; no se documenta soporte para GPU NVIDIA en esta build (formato MLX).
- Opciones de despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia y throughput: no disponibles en la información proporcionada.
- Contexto por hardware según el autor: 32K en 24 GB, 73K en 36 GB, 96K en 48 GB y 128K-256K en 64-512 GB (estas últimas con las builds de 4, 6 y 8 bits).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 3-bit | 30,7B | 32K recomendado (256K en el base) | MLX safetensors | Apache 2.0 | Top-1 84,779%, KL 0,215754, 14,7 GB |
| Xylolabs gemma-4-31B-it MLX 4-bit | 30,7B | 73K recomendado | MLX safetensors | Apache 2.0 | Top-1 92,135%, KL 0,061549, 18,0 GB |
| Xylolabs gemma-4-31B-it MLX 8-bit | 30,7B | 128K-256K | MLX safetensors | Apache 2.0 | Top-1 98,360%, KL 0,003032, 32,6 GB |
| google/gemma-4-31B-it (BF16) | 30,7B | 256K | safetensors | Apache 2.0 | Referencia de precisión completa; incluye torre de visión |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de fidelidad significativa: top-1 del 84,779% frente a BF16 y KL de 0,215754, muy superior a las builds de 4, 6 y 8 bits; el autor la describe explícitamente como "for memory-limited use".
- Solo texto: la torre de visión se ha omitido, por lo que no procesa imágenes aunque el modelo base sea multimodal.
- Contexto reducido en la práctica: aunque el modelo base soporta 256K, esta build se recomienda con 32K en hardware de 24 GB.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización agresiva puede incrementarlo, aunque no se documenta una evaluación específica.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; se heredan los del modelo base, no evaluados aquí.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base de Google y la nota NOTICE del autor.
- Dependencia de ecosistema: requiere mlx-lm 0.32.2 y hardware Apple Silicon; no es portable a otras plataformas sin reconversión.
- Sin datos de benchmarks estándar ni de latencia/throughput publicados en la información disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
