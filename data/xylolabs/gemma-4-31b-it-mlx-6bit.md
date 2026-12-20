# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-31B-it-MLX-6bit` es una cuantizacion a 6 bits en formato MLX del modelo `google/gemma-4-31B-it`, desarrollado por Google DeepMind. Se trata de una conversion de los pesos originales a MLX (el framework de Apple para ejecucion en silicio propio) combinada con cuantizacion post-entrenamiento mediante OBS (Optimal Brain Surgeon) y reconstruccion por bloques, realizada por Xylolabs. El resultado es un checkpoint de 24,943 GB pensado para ejecutarse en Apple Silicon con `mlx-lm`.

El modelo base pertenece a la familia Gemma 4, que incluye variantes densas y Mixture-of-Experts (MoE) en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). Gemma 4 es multimodal (texto e imagen en todos los modelos; audio en E2B, E4B y 12B), soporta ventanas de contexto de hasta 256K tokens en los modelos medianos y mantiene soporte multilingue en mas de 140 idiomas. La variante 31B es la de mayor tamano de la familia y esta orientada a razonamiento, codigo y flujos agenticos.

La relevancia de este checkpoint concreto es practica: permite ejecutar un modelo de 31B parametros en equipos Apple con memoria unificada de 48 GB (Mac Studio M5 Max, 40 nucleos GPU) con una ventana de contexto de 96K, o de 64-512 GB con 128K-256K de contexto usando la variante de 8 bits. La cuantizacion a 6 bits conserva un 97,676% de acuerdo top-1 con BF16 y una divergencia KL de 0,007726 en plantilla de chat, un compromiso favorable frente a la perdida de calidad de las variantes de 4 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion (detalle completo no disponible); el modelo base pertenece a la familia Gemma 4, que incluye variantes densas y MoE |
| Parametros totales | 31B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta cuantizacion de 6 bits, 96K en Mac Studio M5 Max de 48 GB y 128K-256K en configuraciones de 64-512 GB |
| Tipos de cuantizacion | 6 bits (MLX); la familia Xylolabs ofrece tambien 8, 4 y 3 bits |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base); no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer multimodal de la familia Gemma 4 de Google DeepMind, disenado para procesar texto e imagen (con soporte de video y audio en las variantes E2B, E4B y 12B) y generar texto. La model card del modelo base menciona una arquitectura de atencion hibrida, aunque el detalle tecnico completo no esta disponible en la informacion proporcionada. Gemma 4 introduce razonamiento con modos de pensamiento configurables, soporte nativo del rol `system` en las conversaciones y function calling nativo.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card del modelo base remite a un informe tecnico en arXiv (`2607.02770`) para los detalles de entrenamiento.

La innovacion tecnica de este checkpoint concreto reside en el proceso de cuantizacion: Xylolabs convirtio los pesos a MLX y los cuantizo con OBS (Optimal Brain Surgeon) y reconstruccion por bloques, segun la seccion de licencia y avisos de la model card. La evaluacion se realizo en una NVIDIA H200 con `mlx-lm` comparando frente a BF16 sobre WikiText-2, conversacion y texto reservado, midiendo divergencia KL en plantilla de chat y acuerdo top-1.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables (el pipeline declarado es `image-text-to-text`).
- Soporte de video y audio en las variantes E2B, E4B y 12B del modelo base; no confirmado para la variante 31B en la informacion disponible.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Function calling nativo y soporte de agentes autonomos con razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Conversacion multi-turno con ventana de contexto de hasta 256K tokens en el modelo base (96K en esta cuantizacion con 48 GB de memoria unificada).

## Casos de uso

- Asistente de desarrollo local en Mac: ejecutar el modelo con `mlx_lm.chat` en un Mac Studio de 48 GB permite tener un asistente de codigo y razonamiento sin conexion a la nube, con 96K tokens de contexto para trabajar sobre repositorios medianos.
- Analisis de documentos e imagenes: el pipeline `image-text-to-text` permite procesar capturas, diagramas o documentos escaneados junto con texto, extrayendo informacion estructurada en un flujo local.
- Atencion al cliente automatizada: la ventana de 96K-256K tokens y el soporte nativo del rol `system` permiten mantener conversaciones multi-turno largas con instrucciones de negocio persistentes.
- Agentes autonomos con function calling: el soporte nativo de llamadas a funciones y el razonamiento multi-paso habilitan agentes que consultan APIs, ejecutan herramientas y encadenan decisiones en local.
- Generacion de codigo asistida: integrable en editores y scripts mediante `mlx-lm`, con contexto suficiente para incluir varios ficheros y documentacion en la ventana.
- Procesamiento multilingue: con mas de 140 idiomas, adecuado para traduccion, clasificacion y resumen de contenido en idiomas minoritarios sin depender de servicios externos.
- Prototipado de investigacion en MLX: el checkpoint sirve como referencia cuantizada para medir el impacto de la precision (6 bits frente a 8, 4 y 3 bits) en tareas de generacion, con datos de KL y top-1 ya publicados.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con `mlx-lm` sobre WikiText-2, conversacion y texto reservado:

| Cuantizacion | Tamano | KL en plantilla de chat | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676% | 7/7 |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card del modelo base menciona mejoras en benchmarks de codigo y capacidades agenticas, pero sin cifras concretas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,943 GB de pesos en 6 bits; con 48 GB de memoria unificada (Mac Studio M5 Max, 40 nucleos GPU) se obtiene una ventana de 96K tokens.
- Equipos recomendados por la model card: Mac Studio M5 Max de 40 nucleos GPU con 48 GB para la variante de 6 bits; Mac Studio M5 Max/Ultra con 64-512 GB para la de 8 bits (32,617 GB, 128K-256K de contexto).
- Para equipos con menos memoria: la variante de 4 bits (17,974 GB) cabe en un Mac Studio M5 Max de 36 GB con 73K de contexto; la de 3 bits (14,726 GB) cabe en Apple Silicon de 24 GB con 32K de contexto, aunque la model card la etiqueta como uso limitado por memoria.
- No cabe en GPU consumer de NVIDIA con VRAM estandar de 24 GB en la variante de 6 bits; la de 4 bits (17,974 GB) seria la opcion mas cercana, aunque el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card), con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion se realizo en NVIDIA H200 con `mlx-lm`, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-MLX-6bit | 31B (no verificado) | 96K en 48 GB; hasta 256K en el base | MLX safetensors 6 bits | Apache 2.0 | Hugging Face, 361 descargas |
| Xylolabs/gemma-4-31B-it-MLX-8bit | 31B (no verificado) | 128K-256K en 64-512 GB | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-31B-it-MLX-4bit | 31B (no verificado) | 73K en 36 GB | MLX safetensors 4 bits | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31B (no verificado) | Hasta 256K | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores (mismo tamano o misma tarea) en la informacion proporcionada. La comparativa se limita a las variantes de cuantizacion del mismo modelo base publicadas por Xylolabs.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce perdida de fidelidad frente a BF16: KL de 0,007726 y top-1 del 97,676%, frente a 0,003032 y 98,360% de la variante de 8 bits. Para tareas sensibles a la precision numerica conviene evaluar la variante de 8 bits.
- El checkpoint es solo de texto segun la model card ("Text-only MLX weights"), pese a que el pipeline declarado es `image-text-to-text` y el modelo base es multimodal. Las capacidades de vision del modelo base podrian no estar operativas en esta conversion.
- La ventana de contexto efectiva depende de la memoria disponible: 96K en 48 GB, 73K en 36 GB con 4 bits y 32K en 24 GB con 3 bits. No se alcanzan los 256K del modelo base salvo con 64-512 GB y la variante de 8 bits.
- El formato MLX y la libreria `mlx-lm` estan orientados a Apple Silicon; el despliegue en GPUs NVIDIA o en servidores Linux estandar no esta soportado por la documentacion disponible.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni limitaciones por idioma concretas; el modelo base declara soporte en mas de 140 idiomas, pero no se publica evaluacion por idioma.
- El recuento de parametros de 31B procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` del repositorio para las condiciones de la conversion y cuantizacion.
- El modelo tiene 361 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
