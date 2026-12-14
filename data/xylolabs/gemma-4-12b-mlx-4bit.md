# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen

Gemma 4 12B MLX 4-bit es una conversión cuantizada del modelo google/gemma-4-12B, publicada por Xylolabs para su uso con la librería mlx-lm en hardware Apple Silicon. Se trata de una versión de solo texto: la model card indica explícitamente que las torres de visión y audio del modelo original han sido omitidas, por lo que el resultado es un modelo de generación de texto con pesos en formato MLX y cuantización de 4 bits, con un tamaño de repositorio de 6,9 GB.

El modelo base, Gemma 4 12B Unified, forma parte de la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). La familia se caracteriza por un enfoque multimodal sin codificadores separados, soporte de más de 140 idiomas, una ventana de contexto de hasta 256K tokens y modos de razonamiento configurables. La variante 12B es la que incorpora audio y visión de forma nativa en el modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B parámetros en equipos de consumo con memoria unificada, desde un Mac mini M4 de 16 GB hasta estaciones Mac Studio. La cuantización a 4 bits reduce el peso a 6,9 GB manteniendo, según las métricas del autor, una concordancia top-1 del 91,4 % con los pesos BF16 de referencia en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; el modelo base admite variantes densas y MoE, esta es la variante 12B) |
| Parametros totales | 12B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | 32K tokens en la configuración recomendada por el autor; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 4 bits (esta versión); existe versión 8 bits del mismo autor |
| Idiomas soportados | no disponible en esta conversión; el modelo base soporta más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm); existe versión GGUF separada |

## Arquitectura y entrenamiento

Esta publicación es una conversión de pesos, no un entrenamiento desde cero. Xylolabs tomó los pesos de google/gemma-4-12B, los convirtió al formato MLX y los cuantizó a 4 bits, eliminando las torres de visión y audio del modelo original. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que emplea arquitecturas densas y MoE según el tamaño, con un diseño multimodal sin codificadores externos (encoder-free) y modos de pensamiento configurables.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. La model card únicamente remite al informe técnico (arXiv:2607.02770) para esos detalles. La innovación técnica destacable de esta conversión concreta es la cuantización a 4 bits con preservación de calidad medida: el autor reporta una divergencia KL de 0,054240 en WikiText-2 y una concordancia top-1 del 91,422 % respecto a los pesos BF16, con 5 de 7 comprobaciones de respuesta correctas en su test interno.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generación de código y resolución de problemas matemáticos, según las capacidades declaradas de la familia Gemma 4.
- Multilingüismo: el modelo base cubre más de 140 idiomas, aunque esta conversión no documenta qué idiomas conserva tras la cuantización.
- Solo texto: las capacidades de visión, audio y vídeo del modelo base han sido eliminadas en esta conversión.
- Soporte de tool calling y function calling: no documentado en esta model card; debe verificarse contra el modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en esta conversión.
- Ejecución local en Apple Silicon mediante mlx-lm, con contexto de 32K tokens en la configuración recomendada.

## Casos de uso

- Asistente de texto local en Mac: el modelo se ejecuta en un Mac mini M4 con 16 GB de memoria unificada usando mlx-lm, lo que permite tener un asistente de 12B parámetros sin conexión a servicios externos ni costes de API.
- Generación de código en el portátil del desarrollador: con 6,9 GB de pesos, cabe en equipos de consumo y permite autocompletar funciones, explicar código o generar tests sin salir del entorno local.
- Procesamiento de documentos largos: la ventana de 32K tokens configurada permite resumir informes, contratos o hilos de documentación técnica en una sola pasada.
- Prototipado de aplicaciones de razonamiento: los modos de pensamiento configurables del modelo base permiten experimentar con cadenas de razonamiento explícitas en un entorno local antes de escalar a infraestructura mayor.
- Traducción y redacción multilingüe: el soporte de más de 140 idiomas del modelo base lo hace adecuado para borradores y traducciones internas, siempre validando la calidad tras la cuantización.
- Filtrado y clasificación de texto por lotes: al ejecutarse en local con throughput razonable en Apple Silicon, sirve para etiquetar correos, tickets o reseñas sin enviar datos a terceros.
- Educación e investigación: permite estudiar el comportamiento de un modelo de 12B cuantizado frente a su versión BF16 usando las métricas de divergencia KL y concordancia top-1 publicadas por el autor.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de fidelidad de la cuantización frente a los pesos BF16 del modelo base, medidas con WikiText-2 y un conjunto held-out:

| Metrica | MLX 4-bit (6,896 GB) | MLX 8-bit (12,652 GB) |
|---|---|---|
| WikiText-2 KL | 0,054240 | 0,004048 |
| WikiText-2 top-1 | 91,422 % | 97,451 % |
| Held-out KL | 0,053412 | 0,003660 |
| Held-out top-1 | 91,608 % | 97,873 % |
| Answer check | 5/7 | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 6,9 GB de pesos en 4 bits; con overhead de ejecución y contexto de 32K, el autor recomienda un mínimo de 16 GB de memoria unificada.
- Hardware validado por el autor: Mac mini M4 (16 y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB).
- GPU: exclusivamente Apple Silicon mediante MLX; no es compatible con CUDA sin convertir a otro formato.
- Consumer GPU: cabe en cualquier Mac con 16 GB o más de memoria unificada; para GPUs NVIDIA o AMD sería necesario usar la versión GGUF del mismo autor.
- Despliegue: mlx-lm 0.32.2 (versión fijada en la model card); para otras plataformas, la versión GGUF en Xylolabs/gemma-4-12B-GGUF permite llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B MLX 4-bit | 12B | 32K (config. recomendada) | 6,9 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs gemma-4-12B MLX 8-bit | 12B | 32K (config. recomendada) | 12,65 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs gemma-4-12B GGUF | 12B | no disponible | no disponible | Apache 2.0 | llama.cpp, Ollama y otros |
| google/gemma-4-12B (original) | 12B | hasta 256K | no disponible | Apache 2.0 | Multimodal completo (texto, imagen, audio, vídeo) |

La comparación relevante es interna a la familia de conversiones del mismo autor: la versión 4 bits sacrifica aproximadamente 6 puntos de concordancia top-1 frente a la 8 bits a cambio de reducir el peso casi a la mitad, lo que la hace viable en equipos de 16 GB. Frente al modelo original, esta conversión pierde las capacidades de visión y audio y limita el contexto práctico a 32K.

## Limitaciones y advertencias

- Solo texto: las torres de visión y audio del modelo base fueron eliminadas; no se puede usar para tareas multimodales.
- Pérdida de calidad por cuantización: la concordancia top-1 con BF16 es del 91,4 %, con una divergencia KL de 0,054; en tareas sensibles puede degradarse más que en WikiText-2.
- Contexto reducido en la práctica: aunque el modelo base soporta 256K, el autor solo valida 32K en esta conversión.
- Idiomas no verificados: la model card no documenta qué idiomas del modelo base sobreviven a la cuantización.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos de mitigación en esta conversión.
- Sesgos: no documentados en la información disponible; deben asumirse los del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base de Google antes de redistribuir.
- Dependencia de versión: la model card fija mlx-lm 0.32.2; otras versiones pueden no cargar los pesos correctamente.
- Plataforma limitada: requiere Apple Silicon; no hay soporte CUDA documentado para estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Versión 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Versión GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub: https://github.com/google-gemma
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
