# Xylolabs/gemma-4-E2B-it-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E2B-it-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `google/gemma-4-E2B-it`, publicado por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. Parte del modelo base instructivo E2B de la familia Gemma 4 de Google DeepMind, una familia multimodal que procesa texto, imagen, video y (en los tamanos E2B, E4B y 12B) audio, con ventana de contexto de hasta 128K tokens en los modelos pequenos y soporte de mas de 140 idiomas.

La relevancia de esta variante concreta reside en su huella de memoria: el repo pesa 2,0 GB y la cuantizacion emplea una precision mixta (desde 2 bits en `embed_tokens_per_layer` hasta 8 bits en proyecciones y 6 bits en atencion) que reduce el coste de inferencia local en equipos con memoria unificada limitada. Es una opcion para desarrollo en portatiles Apple, prototipado offline y despliegues en dispositivo.

No es un modelo entrenado desde cero: es una conversion y cuantizacion OBS/GPTQ de los pesos BF16 de `google/gemma-4-E2B-it` (commit `4adf15748de9`), licenciada bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (variante E2B); arquitectura exacta del modelo base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens segun la documentacion de Gemma 4 para los modelos pequenos |
| Tipos de cuantizacion | 3 bits nominal con precision mixta: 2-bit affine (group_size=64) en `embed_tokens_per_layer`, 3-bit affine (group_size=128) en `gate_proj`/`up_proj`, 4-bit affine (group_size=128) en `down_proj`, 6-bit affine en proyecciones Q/K/V/O y `embed_tokens`, 8-bit affine en proyecciones per-layer, BF16 en RMSNorm y `layer_scalar` |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4; no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (2,0 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, perteneciente a la familia Gemma 4 de Google DeepMind, que combina variantes Dense y Mixture-of-Experts y esta disenada para ejecucion en dispositivo. La model card del modelo base cita innovaciones como modos de razonamiento configurables, multimodalidad extendida (texto, imagen con aspecto y resolucion variables, video y audio nativo en E2B/E4B/12B), soporte nativo de function calling y capacidades agenticas. Los detalles concretos de capas, atencion y composicion del dataset de entrenamiento del modelo base no estan disponibles en la informacion proporcionada; la model card remite al informe tecnico `arxiv:2607.02770` para esos datos.

La cuantizacion aplicada por Xylolabs usa OBS/GPTQ con asignacion de precision por grupo de capas, ajuste de clipping por L2-MSE y refinamiento ALS. Segun la model card, el ajuste en `embed_tokens_per_layer` reduce el MSE un 48,9 %. Los pesos resultantes estan en formato MLX y se ejecutan con `mlx-lm`.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instructivo (`-it`).
- Razonamiento con modos de pensamiento configurables (la model card menciona las etiquetas think; la evaluacion de respuestas se realizo con `enable_thinking=False`).
- Procesamiento multimodal de texto e imagen en todos los modelos Gemma 4, ademas de video y audio nativo en los tamanos E2B, E4B y 12B; la cuantizacion es de pesos y las capacidades efectivas en MLX dependen del soporte de `mlx-lm`.
- Soporte multilingue en mas de 140 idiomas.
- Function calling / tool calling nativo y flujos agenticos segun la documentacion de Gemma 4.
- Capacidades de codigo y matematicas mejoradas respecto a generaciones anteriores, segun la model card.
- Soporte de prompt de sistema nativo (la frase de la model card aparece truncada en "Native System Prompt Sup...").
- Contexto de hasta 128K tokens en los modelos pequenos de la familia.

## Casos de uso

- Asistente conversacional local en portatil Apple: ejecutado con `mlx-lm` sobre pesos de 2,0 GB, permite conversaciones multi-turno con contexto de hasta 128K tokens sin conexion a servicios externos.
- Prototipado de agentes en macOS: el modelo base soporta function calling y razonamiento multi-paso, de modo que se puede iterar sobre flujos agenticos con un coste de memoria muy bajo antes de pasar a modelos mayores o a servidores.
- Clasificacion y resumen de documentos en dispositivo: ventana de 128K tokens y soporte de mas de 140 idiomas permiten procesar informes largos localmente, util para entornos con requisitos de privacidad.
- Generacion de codigo asistida en editor local: con soporte de razonamiento y codigo del modelo base, se integra en herramientas tipo CLI sobre `mlx-lm` para autocompletado y explicacion de fragmentos.
- Enrutado y preprocesado en pipelines de IA: como modelo pequeno y barato en memoria, puede actuar como primer filtro (clasificacion de intenciones, extraccion de entidades, expansion de consultas) antes de invocar un modelo mayor.
- Educacion y demos offline: la combinacion de bajo peso (2,0 GB) y contexto largo lo hace adecuado para talleres y demos en equipos sin GPU dedicada, mostrando cuantizacion de 3 bits en la practica.
- Evaluacion de impacto de cuantizacion: la model card publica metricas de divergencia KL frente a BF16, por lo que sirve como caso de estudio para medir la perdida de calidad de una cuantizacion agresiva con precision mixta.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 en `mlx-lm` (`bos=2`) sobre WikiText-2 (80x512), chat en texto plano (38x512) y prosa reservada (40x512). No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,489960 | 73,08 % | 0,423991 | 79,16 % | 0,451081 | 77,40 % | 6/7 |
| Xylolabs MLX 4-bit | 3,160 | 0,064860 | 89,93 % | 0,056787 | 92,69 % | 0,062832 | 91,54 % | 6/7 |
| Xylolabs MLX 8-bit | 4,918 | 0,008656 | 96,49 % | 0,010666 | 97,23 % | 0,007009 | 97,31 % | no disponible |

La referencia BF16 obtiene 6/7 en el answer check. La cuantizacion de 3 bits muestra una divergencia KL aproximadamente 7 veces mayor que la de 4 bits y un acuerdo top-1 entre 73 y 79 %, por lo que la propia model card la etiqueta como opcion "para uso con memoria limitada" por debajo de 4,5 bits por peso.

## Requisitos de hardware

- Pesos en disco: 2,0 GB de repo para la variante de 3 bits. La VRAM o memoria unificada real depende de la longitud de la secuencia y del cache KV, cuyo tamano no esta detallado en la informacion proporcionada.
- GPU/equipo recomendado: Apple Silicon con `mlx-lm` (es la unica libreria soportada por el formato). No es compatible directamente con CUDA, ROCm ni backends habituales de GGUF.
- Cabe en equipos consumer: si, en Mac con memoria unificada de 8 GB o superior, siempre que se reserve margen para el sistema y el cache KV en contextos largos.
- Opciones de despliegue: `mlx_lm.generate` y utilidades de `mlx-lm`; el resto de stacks (vLLM, llama.cpp, Ollama, TGI) no consumen pesos MLX de forma nativa y no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card no publica medidas de velocidad, solo de diversion KL y acuerdo top-1.
- Comparativa de memoria dentro de la misma familia: 2,017 GB (3-bit), 3,160 GB (4-bit) y 4,918 GB (8-bit).

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs gemma-4-E2B-it MLX 3-bit | 2,017 GB | MLX safetensors | Apache 2.0 | KL 0,49 en WikiText-2; top-1 73,08 % | Hugging Face, 539 descargas |
| Xylolabs gemma-4-E2B-it MLX 4-bit | 3,160 GB | MLX safetensors | Apache 2.0 | KL 0,065 en WikiText-2; top-1 89,93 % | Hugging Face |
| Xylolabs gemma-4-E2B-it MLX 8-bit | 4,918 GB | MLX safetensors | Apache 2.0 | KL 0,0087 en WikiText-2; top-1 96,49 % | Hugging Face |
| google/gemma-4-E2B-it | No disponible | No disponible | Apache 2.0 | Referencia BF16 (6/7 en answer check) | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada notablemente la fidelidad: acuerdo top-1 del 73-79 % frente a BF16 y KL de 0,42-0,49 frente a 0,065 de la variante de 4 bits. No es recomendable para tareas sensibles a la precision sin validacion propia.
- El answer check (6/7) coincide con el del 4-bit, pero la muestra es pequena y no sustituye a una evaluacion de tareas.
- Solo funciona con `mlx-lm` sobre Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros backends.
- Las capacidades multimodales (imagen, video, audio) descritas para Gemma 4 dependen del soporte efectivo de `mlx-lm` para esta variante cuantizada; la model card no detalla pruebas multimodales de la version 3-bit.
- Riesgo de alucinacion propio de un modelo pequeno de 2 GB, acentuado por la cuantizacion agresiva.
- La informacion sobre sesgos, idiomas exactos y restricciones adicionales del modelo base no esta disponible en la documentacion proporcionada.
- La licencia es Apache 2.0 segun la model card, pero la model card de Google DeepMind enlaza a una pagina de licencia propia (`gemma_4_license`); conviene verificar la compatibilidad de ambas antes de uso comercial.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de modelo ni VRAM a partir de el.
- La model card atribuye el ajuste de `embed_tokens_per_layer` a una reduccion de MSE del 48,9 %, dato que no se acompana de metodologia detallada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind para Gemma: https://deepmind.google/models/gemma/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
