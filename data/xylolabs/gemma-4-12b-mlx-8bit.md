# Xylolabs/gemma-4-12B-MLX-8bit

## Resumen

Gemma 4 12B MLX 8-bit es una conversión cuantizada a 8 bits del modelo google/gemma-4-12B, publicada por Xylolabs para su uso con la librería mlx-lm en hardware Apple Silicon. Se trata de una extracción de los pesos de texto del modelo multimodal original de Google DeepMind, con las torres de visión y audio eliminadas deliberadamente, de modo que el resultado es un modelo de generación de texto puro optimizado para ejecución local en Mac.

El modelo base, Gemma 4 12B, forma parte de la familia Gemma 4 de Google DeepMind, que incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B) con ventanas de contexto de hasta 256K tokens y soporte para más de 140 idiomas. La variante 12B destaca por su multimodalidad nativa sin codificadores separados (texto, imagen, vídeo y audio), aunque esta conversión concreta descarta audio y visión.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 12B parámetros en 8 bits (12,65 GB) en equipos de consumo con memoria unificada de 24 GB o superior, manteniendo una fidelidad alta respecto a los pesos BF16 originales (97,45% de coincidencia top-1 en WikiText-2). Es una opción práctica para desarrolladores que trabajan en macOS y necesitan un modelo local de calidad sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), conversión MLX del modelo base |
| Parametros totales | 12B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | 32K tokens en la tabla de hardware del autor; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 8 bits (esta ficha); existe variante 4 bits del mismo autor |
| Idiomas soportados | No disponible en la model card de la conversión; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

La conversión parte de google/gemma-4-12B, un transformer denso de la familia Gemma 4. El modelo base emplea una arquitectura multimodal unificada sin codificadores independientes, con soporte nativo para texto, imagen, vídeo y audio. Esta versión de Xylolabs elimina las torres de visión y audio y conserva únicamente los pesos de texto, cuantizados a 8 bits mediante el pipeline tensix-bfp-gptq del autor y empaquetados en formato MLX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, más allá de que la familia Gemma 4 se distribuye en variantes preentrenada e instruida con modos de razonamiento configurables. La innovación técnica relevante en esta ficha es la cuantización: según las métricas del autor, la versión 8-bit mantiene una divergencia KL de 0,004048 y un 97,451% de coincidencia top-1 frente a los pesos BF16 en WikiText-2.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Capacidades de código y matemáticas propias de la familia Gemma 4, aunque no se detallan métricas específicas en la información disponible.
- Multilingüismo heredado del modelo base (más de 140 idiomas declarados), si bien la model card de la conversión no lo confirma explícitamente.
- Sin visión ni audio: esta conversión omite ambas torres, por lo que solo procesa texto.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Ejecución local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente de texto local en Mac: con 12,65 GB de pesos y una ventana de 32K tokens, el modelo cabe en un Mac mini M4 con 24 GB de memoria unificada y permite conversaciones multi-turno sin conexión a la nube.
- Generación de documentación técnica: el contexto de 32K permite procesar archivos de código o especificaciones extensas y generar resúmenes o manuales coherentes en local.
- Prototipado de aplicaciones de razonamiento: los modos de pensamiento configurables del modelo base permiten experimentar con cadenas de razonamiento en un entorno de desarrollo sobre macOS.
- Procesamiento por lotes de textos en estaciones de trabajo Apple: el formato MLX y la cuantización 8-bit ofrecen un equilibrio entre fidelidad (97,45% top-1) y huella de memoria para tareas de clasificación, extracción o reescritura.
- Sustitución de API en pruebas de integración: al ser un modelo Apache 2.0 ejecutable en local, sirve como backend de pruebas para pipelines que luego usarán modelos mayores.
- Investigación sobre cuantización: la disponibilidad de variantes 4-bit y 8-bit con métricas KL y top-1 publicadas permite estudiar el impacto de la cuantización en tareas reales.
- Educación y experimentación sin GPU dedicada: en equipos Mac Studio con memoria unificada de 36 GB o más, el modelo se ejecuta íntegramente en GPU integrada.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---|---|
| Tamano | 12,652 GB | 6,896 GB |
| WikiText-2 KL | 0,004048 | 0,054240 |
| WikiText-2 top-1 | 97,451% | 91,422% |
| Held-out KL | 0,003660 | 0,053412 |
| Held-out top-1 | 97,873% | 91,608% |
| Answer check | 6/7 | 5/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,7 GB solo para los pesos en 8 bits; se recomienda al menos 24 GB de memoria unificada para margen de contexto y overhead.
- Hardware mínimo según el autor: Mac mini M4 con 24 GB de memoria unificada para la variante 8-bit (32K de contexto).
- Hardware recomendado: Mac Studio M5 Max (36-128 GB) o M5 Ultra (96-512 GB) para mayor comodidad y contextos largos.
- La variante 4-bit (6,9 GB) es la opción para Mac mini M4 de 16 GB.
- Despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`); existe también una versión GGUF en Xylolabs/gemma-4-12B-GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-8bit | 12B | 32K (conversion); 256K en el base | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-12B-MLX-4bit | 12B | 32K | 4 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-12B-GGUF | 12B | No disponible | GGUF (varias) | Apache 2.0 | GGUF |
| google/gemma-4-12B | 12B | 256K | BF16 | Apache 2.0 | Safetensors |

No se dispone de datos de rendimiento comparativo frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión omite visión y audio; no debe usarse para tareas multimodales.
- La ventana de contexto indicada en la tabla de hardware es de 32K, inferior a los 256K del modelo base; conviene verificar la configuración real antes de usarla en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad específica para esta conversión.
- La calidad en idiomas distintos del inglés no está documentada para esta versión cuantizada.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 4 tiene sus propios términos de uso que conviene revisar antes de un despliegue comercial.
- Requiere hardware Apple Silicon y la librería mlx-lm; no es portable a CUDA sin reconversión.
- El modelo tiene solo 161 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
