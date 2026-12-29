# Xylolabs/gemma-4-26B-A4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-6bit` es una cuantizacion de 6 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es un Mixture-of-Experts multimodal de la familia Gemma 4 que acepta texto e imagen (con soporte nativo de audio en las variantes E2B, E4B y 12B) y genera texto, con una ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas.

La cuantizacion se ha realizado con OBS (Optimal Brain Quantization, segun la model card) y emplea una precision mixta: routers de atencion en 8 bits, embeddings y proyecciones de expertos en 6 bits con `group_size=64`, y torre de vision y parametros de normalizacion en BF16/FP32. El repositorio ocupa 21,7 GB y esta orientado a despliegues locales en Mac con Apple Silicon, donde el formato MLX resulta especialmente eficiente.

Su relevancia actual radica en combinar un MoE de 26B parametros totales y 4B activos con capacidad multimodal y de razonamiento, en una licencia Apache 2.0 y con pesos abiertos, lo que permite ejecutar el modelo en un portatil o estacion de trabajo Apple sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer denso en el tronco compartido + capas de expertos dispersos |
| Parametros totales | 26B (denominacion del modelo base `gemma-4-26B-A4B-it`) |
| Parametros activos | 4B (denominacion del modelo base, sufijo `A4B`) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de Gemma 4) |
| Tipos de cuantizacion | MLX 6-bit (affine, group_size=64), con routers en 8-bit y torre de vision en BF16/FP32 |
| Idiomas soportados | Mas de 140 idiomas (segun la documentacion de la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y de Mixture-of-Experts. La variante 26B-A4B activa aproximadamente 4B parametros por token mediante capas de expertos con enrutador (`experts.switch_glu` con 30 x 128 expertos, segun el mapa de precision de la cuantizacion). El componente de vision incluye un `vision_tower` y una proyeccion de embeddings (`embed_vision.embedding_projection`), lo que habilita la entrada image-text-to-text. La familia introduce modos de razonamiento configurables, soporte nativo del rol `system` y capacidad de llamada a funciones.

La cuantizacion de Xylolabs aplica OBS sobre los pesos del checkpoint `google/gemma-4-26B-A4B-it` (revision `4d7ae4984b7d`) y salvaguarda la precision de los routers (8-bit) y de la torre de vision (BF16/FP32). El detalle sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no esta disponible en la informacion proporcionada; el informe tecnico de la familia se enlaza en la model card como `arxiv:2607.02770`.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte nativo del rol `system`.
- Razonamiento configurable mediante modos de pensamiento (etiquetas think).
- Procesamiento de imagenes con soporte de relacion de aspecto y resolucion variable; la familia Gemma 4 tambien contempla video y audio (audio nativo solo en las variantes E2B, E4B y 12B).
- Generacion de codigo y tareas de programacion.
- Llamada a funciones (function calling) nativa y capacidades agenticas para razonamiento en varios pasos.
- Soporte multilingue en mas de 140 idiomas.
- Entrada image-text-to-text, lo que permite tareas de preguntas y respuestas sobre imagenes.

## Casos de uso

- Asistentes de codigo en local sobre Mac: el modelo puede integrarse en editores o agentes de programacion que se ejecuten en Apple Silicon con `mlx-lm`, aprovechando el function calling nativo y un contexto de 256K tokens para proyectos grandes.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo que permitan mantener el historial de la sesion y consultar politicas o documentacion extensa sin truncar el contexto.
- Analisis de documentos e imagenes en escritorio: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas en un flujo local sin enviar datos a la nube.
- Automatizacion agentica con herramientas: el soporte de function calling y razonamiento en varios pasos hace viable crear agentes que llamen a APIs, ejecuten scripts o consulten bases de datos locales.
- Prototipado y evaluacion de investigacion: investigadores pueden ejecutar un MoE de 26B en un portatil con MLX y comparar cuantizaciones (4, 6 y 8 bits) con datos medidos de divergencia KL y acuerdo top-1.
- Despliegue de bajo coste en produccion ligera: para picos moderados o entornos con requisitos de privacidad, un 6-bit MLX de 21,7 GB ejecutable en un Mac con memoria unificada suficiente evita el coste de GPU en la nube.
- Generacion de contenido multilingue: redaccion, traduccion y resumen en mas de 140 idiomas con un modelo unico alojado localmente.

## Benchmarks y rendimiento

La model card aporta mediciones de precision de la cuantizacion frente a BF16 en NVIDIA H200 con `mlx-lm`, sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 21,647 | 0,997255 | 71,93 % | 0,692054 | 78,81 % | 0,879581 | 75,31 % |
| Xylolabs MLX 8-bit | 26,811 | 0,743817 | 76,27 % | 0,501671 | 82,75 % | 0,634294 | 79,60 % |
| Xylolabs MLX 4-bit | 14,468 | 1,860242 | 59,86 % | 1,487521 | 66,80 % | 1,699165 | 63,73 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 21,7 GB; con sobrecarga de ejecucion y cache KV para contextos largos, se recomienda disponer de al menos 32 GB de memoria unificada en Apple Silicon, y 64 GB para contextos muy extensos (hasta 256K tokens).
- GPU recomendadas: orientado a Apple Silicon (M-series con memoria unificada); la model card indica que las mediciones de precision se realizaron en NVIDIA H200 con `mlx-lm`, pero el formato MLX esta pensado para ejecucion en Apple Silicon.
- Cabe en GPU de consumo: en Mac con 32 GB o mas de memoria unificada si; en GPUs NVIDIA consumer no es el formato nativo (requiere conversion a otro formato).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-6bit`), y el Model Zoo de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-it MLX 6-bit | 26B totales / 4B activos | 256K | MLX safetensors, 21,647 GB | Apache 2.0 | Objetivo: precision-media en Apple Silicon |
| Xylolabs gemma-4-26B-A4B-it MLX 8-bit | 26B totales / 4B activos | 256K | MLX safetensors, 26,811 GB | Apache 2.0 | Mayor precision (top-1 82,75 % en chat), mayor tamano |
| Xylolabs gemma-4-26B-A4B-it MLX 4-bit | 26B totales / 4B activos | 256K | MLX safetensors, 14,468 GB | Apache 2.0 | Menor tamano, caida notable de precision (top-1 66,80 % en chat) |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales / 4B activos | 256K | Safetensors BF16 | Apache 2.0 | Referencia de precision; mayor huella de memoria |

No se dispone de datos de comparacion frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de precision medible: el acuerdo top-1 en chat baja al 78,81 % frente al BF16 y la divergencia KL aumenta respecto al 8-bit.
- El formato MLX limita el despliegue a entornos Apple Silicon o a flujos que soporten MLX; no es directamente ejecutable en stacks basados en CUDA sin conversion.
- El soporte de audio no esta disponible en esta variante (solo en E2B, E4B y 12B); el modelo maneja texto e imagen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fiabilidad en la informacion disponible.
- Sesgos conocidos: no se detallan en la model card; deben asumirse los sesgos tipicos de modelos entrenados con datos web y multilingues.
- Licencia Apache 2.0 permitida con fines comerciales; conviene revisar los avisos de licencia de la familia Gemma 4 enlazados en la model card.
- El recuento de parametros de 26B/4B procede de la denominacion del modelo base y no ha sido verificado de forma independiente; no debe usarse para inferir el tamano de pesos ni la VRAM.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, etc.) en la informacion disponible, por lo que la evaluacion de capacidades de razonamiento y codigo queda pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Benchmark detallado: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-6bit/blob/main/BENCHMARKS.md
