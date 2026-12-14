# Xylolabs/gemma-4-31B-MLX-4bit

## Resumen

Gemma 4 31B MLX 4-bit es una cuantización de 4 bits del modelo Gemma 4 31B de Google DeepMind, preparada por Xylolabs para su ejecución con la librería `mlx-lm` en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) y está diseñada para tareas de generación de texto, razonamiento, código y comprensión multimodal. La variante 31B es la de mayor tamaño de la familia y emplea una arquitectura densa con atención híbrida.

Esta cuantización concreta conserva únicamente los pesos de texto: la torre de visión del modelo original se ha omitido, por lo que no procesa imágenes. El paquete ocupa 17,8 GB y está pensado para ejecutarse en equipos con memoria unificada de 36 GB o más, como los Mac Studio con chip M5. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos derivados.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31 000 millones de parámetros en un equipo de sobremesa de Apple con una pérdida de fidelidad respecto a los pesos BF16 medida y documentada por el autor (KL de 0,031 en WikiText-2 y un 93,3 % de coincidencia top-1). Es, por tanto, una opción práctica para desarrollo local, prototipado y despliegue en entornos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (ventana deslizante local intercalada); modelo base Gemma 4 |
| Parámetros totales | 31B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | No aplica (variante densa; la familia incluye una variante MoE de 26B A4B, no esta) |
| Longitud de contexto | 256K tokens en el modelo base; el autor documenta 32K para esta cuantización en MLX |
| Tipos de cuantización | 4-bit (esta versión); existe una variante 8-bit del mismo autor |
| Idiomas soportados | Más de 140 idiomas según el modelo base; no disponible el desglose para esta cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para `mlx-lm` (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso que emplea un mecanismo de atención híbrido: intercala capas de atención local con ventana deslizante y capas de atención global, lo que reduce el coste computacional en contextos largos manteniendo la capacidad de recuperar información distante. La familia incorpora además modos de razonamiento configurables (thinking modes), soporte nativo del rol `system` en las conversaciones y function calling nativo orientado a flujos agénticos. El modelo original es multimodal (texto, imagen, vídeo y audio en las variantes pequeñas), pero esta cuantización elimina la torre de visión y conserva solo los pesos de texto.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. El informe técnico referenciado (arXiv:2607.02770) es la fuente indicada por el autor para esos detalles. La cuantización de Xylolabs se ha validado comparando la divergencia KL y la coincidencia top-1 frente a los pesos MLX BF16 del modelo base en tres conjuntos: WikiText-2, chat sin procesar y texto reservado.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generación y comprensión de código, con mejoras notables en benchmarks de programación según el autor del modelo base.
- Function calling nativo y soporte para flujos agénticos de varios pasos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas (modelo base).
- Procesamiento de imagen, vídeo y audio en el modelo original: **no disponible en esta cuantización**, que omite la torre de visión.
- Ejecución local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de desarrollo local en Mac: un programador puede ejecutar el modelo con `mlx_lm.generate` o integrarlo vía la API de `mlx-lm` para autocompletar, explicar y refactorizar código sin enviar datos a la nube, aprovechando los 17,7 GB de pesos que caben en 36 GB de memoria unificada.
- Prototipado de agentes con function calling: el soporte nativo de herramientas y del rol `system` permite construir agentes que encadenen llamadas a APIs locales en un Mac Studio, con contexto de 32K suficiente para la mayoría de flujos de varias etapas.
- Atención al cliente automatizada en local: conversaciones multi-turno con contexto de 32K y cobertura de más de 140 idiomas, desplegables en una estación de trabajo sin coste de inferencia por token.
- Generación de documentación técnica y resúmenes: el modelo puede procesar documentos largos dentro de la ventana de 32K documentada por el autor para esta cuantización, útil para resumir informes o generar borradores.
- Análisis y razonamiento sobre código en pipelines de CI: integrado como paso de revisión que detecta patrones problemáticos o sugiere parches, ejecutándose en el propio runner con hardware Apple.
- Investigación y evaluación de cuantizaciones: sirve como referencia práctica para estudiar la degradación de un modelo de 31B a 4 bits, con métricas KL y top-1 publicadas frente a BF16.
- Educación y experimentación sin GPU: estudiantes e investigadores pueden experimentar con un modelo de gran tamaño en un portátil o sobremesa Apple, sin depender de clústeres.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo base (no benchmarks de tareas como MMLU o HumanEval):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 17,735 GB | 0,031330 | 93,275 % | 0,026509 | 93,784 % | 0,032655 | 93,255 % |
| MLX 8-bit | 32,600 GB | 0,001769 | 97,853 % | 0,002050 | 98,275 % | 0,002043 | 98,000 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 36 GB para la versión 4-bit (17,7 GB de pesos más espacio para caché KV y overhead); 48 GB o más recomendable para contextos largos.
- Hardware validado por el autor: Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- No está pensado para GPU NVIDIA: el formato es MLX y requiere Apple Silicon. Para CUDA habría que recurrir a otras cuantizaciones del modelo base (GGUF, AWQ, etc.), no disponibles en la información proporcionada.
- Despliegue: `mlx-lm` versión 0.32.2 o superior, mediante `mlx_lm.generate` o la API de Python de la librería. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicación.
- Contexto documentado en la tabla de hardware del autor: 32K tokens para esta cuantización, pese a que el modelo base admite hasta 256K.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B MLX 4-bit (esta) | 31B | 32K documentado (256K en base) | 4-bit MLX, 17,7 GB | Apache 2.0 | Hugging Face, `mlx-lm` |
| Gemma 4 31B MLX 8-bit (mismo autor) | 31B | 32K documentado | 8-bit MLX, 32,6 GB | Apache 2.0 | Hugging Face, `mlx-lm` |
| google/gemma-4-31B (base) | 31B | 256K | BF16 (sin cuantizar) | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B (variante MoE de la familia) | 26B totales, 4B activos | 256K | No disponible | Apache 2.0 | Hugging Face |

La comparación con modelos de otras familias (Llama, Qwen, Mistral) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión se ha eliminado: esta cuantización no procesa imágenes, vídeo ni audio, a diferencia del modelo base.
- El contexto documentado por el autor para esta cuantización es de 32K, muy inferior a los 256K del modelo base; no se aclara si es una limitación de memoria o de la propia cuantización.
- La degradación de la cuantización es medible: un 93,3 % de coincidencia top-1 implica que aproximadamente 1 de cada 15 tokens difiere del modelo BF16, lo que puede acumularse en generaciones largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Sesgos: no se documentan sesgos conocidos para esta cuantización; el modelo base puede reflejar sesgos de sus datos de entrenamiento, no detallados en la información disponible.
- Requiere Apple Silicon y `mlx-lm` 0.32.2; no es portable a CUDA sin reconvertir los pesos.
- El recuento de parámetros del nombre (31B) no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él; el dato fiable es el tamaño del repositorio (17,8 GB).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo `NOTICE` por las modificaciones declaradas por el autor.
- El modelo tiene pocas descargas (223) y ningún like en el momento de la consulta; no hay validación comunitaria amplia de su comportamiento en producción.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
