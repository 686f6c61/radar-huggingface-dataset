# Xylolabs/gemma-4-31B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-31B-it-MLX-8bit` es una cuantizacion en 8 bits, en formato MLX, del modelo `google/gemma-4-31B-it` de Google DeepMind. Xylolabs convierte los pesos originales a MLX y los cuantiza para su uso con `mlx-lm`, la libreria de inferencia de Apple Silicon. El resultado ocupa 32,617 GB en disco y esta pensado para ejecutarse en equipos con memoria unificada de Apple (Mac Studio M5 Max/Ultra), no en GPU CUDA.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts, soporta entrada de texto, imagen y video (audio en las variantes E2B, E4B y 12B) y ofrece una ventana de contexto de hasta 256K tokens en los modelos medianos. La variante 31B es instruction-tuned, con modos de razonamiento configurables, soporte nativo de `system` prompt y function calling.

La relevancia de esta ficha concreta es practica: permite ejecutar un modelo de 31B parametros en local sobre Apple Silicon con una perdida de precision medida frente a BF16 de KL 0,003032 y un 98,360% de acuerdo top-1, segun la propia model card. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; el modelo base admite variantes densas y MoE) |
| Parametros totales | 31B (segun nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (segun model card del modelo base; la tabla de hardware de Xylolabs indica contexto efectivo variable segun memoria, de 73K a 256K) |
| Tipos de cuantizacion | 8-bit (MLX); el autor publica tambien variantes de 6-bit, 4-bit y 3-bit |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base, `google/gemma-4-31B-it`, es un modelo multimodal de Google DeepMind que procesa texto e imagen (con soporte de video y, en otras variantes de la familia, audio) y genera texto. La familia Gemma 4 incluye tanto arquitecturas densas como Mixture-of-Experts; el detalle de si la variante 31B es densa o MoE no se especifica en la informacion proporcionada. El modelo base declara soporte de razonamiento con modos de pensamiento configurables, ventana de contexto de 256K tokens en los modelos medianos y soporte nativo del rol `system`.

Esta ficha concreta es una conversion de pesos realizada por Xylolabs: no se ha reentrenado el modelo, solo se ha convertido a MLX y cuantizado a 8 bits. La model card indica que la cuantizacion se midio en una NVIDIA H200 con `mlx-lm` frente a BF16 sobre WikiText-2, chat y texto reservado, obteniendo una divergencia KL de 0,003032 y un 98,360% de acuerdo top-1. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think), segun la model card del modelo base.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`); el modelo base admite tambien video y, en variantes E2B/E4B/12B, audio.
- Generacion de codigo y capacidades agenticas mejoradas, segun la model card del modelo base.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Nota importante: la model card de Xylolabs describe estos pesos como "Text-only MLX weights", por lo que la capacidad de imagen del modelo base podria no estar operativa en esta conversion concreta.

## Casos de uso

- Ejecucion local en Mac Studio: el modelo cabe en memoria unificada de 64 GB o superior con contexto de hasta 149K-256K tokens, lo que permite usarlo como asistente de codigo y analisis de documentos largos sin salida a red.
- Atencion al cliente automatizada: con hasta 256K tokens de contexto y soporte nativo de `system` prompt, puede mantener conversaciones multi-turno con historial extenso y politicas de negocio inyectadas en el prompt de sistema.
- Generacion de codigo en produccion: el soporte de function calling y las mejoras agenticas permiten integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas.
- Analisis de documentos extensos: informes, contratos o bases de codigo completas dentro de una sola ventana de contexto, sin necesidad de troceado agresivo.
- Agentes autonomos multi-paso: el razonamiento configurable y el tool calling permiten construir agentes que planifican, ejecutan herramientas y verifican resultados.
- Prototipado de IA multimodal: para equipos que desarrollan en Apple Silicon y necesitan validar flujos imagen-texto antes de pasar a despliegue en servidor (sujeto a que la capacidad de imagen este operativa en esta conversion).
- Investigacion con modelos abiertos: la licencia Apache 2.0 y la disponibilidad de cuantizaciones de 3 a 8 bits permiten experimentar con distintos compromisos de precision y memoria.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | KL (chat-template) | Top-1 vs BF16 |
|---|---:|---:|---:|
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| MLX 6-bit | 24,943389 GB | 0,007726 | 97,676% |
| MLX 4-bit | 17,974028 GB | 0,061549 | 92,135% |
| MLX 3-bit | 14,726064 GB | 0,215754 | 84,779% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 32,62 GB de pesos en 8 bits; la model card indica configuraciones con 64 GB de memoria unificada (contexto 149K), 96 GB (256K), 128 GB (256K) y superiores.
- GPU recomendadas: Apple Silicon con memoria unificada (Mac Studio M5 Max de 40 nucleos GPU o M5 Ultra); la medicion de precision se realizo en NVIDIA H200, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple con 64 GB o mas de memoria unificada; para 36-48 GB se recomienda la variante 4-bit (17,97 GB, contexto 73K-181K).
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada en la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-it MLX 8-bit | 31B | hasta 256K | 8-bit | Apache 2.0 | 32,62 GB, top-1 98,36% vs BF16 |
| Xylolabs gemma-4-31B-it MLX 4-bit | 31B | hasta 181K segun memoria | 4-bit | Apache 2.0 | 17,97 GB, top-1 92,14% vs BF16 |
| Xylolabs gemma-4-31B-it MLX 6-bit | 31B | no disponible | 6-bit | Apache 2.0 | 24,94 GB, top-1 97,68% vs BF16 |
| google/gemma-4-31B-it (BF16) | 31B | 256K | BF16 | Apache 2.0 | Modelo base de referencia |

## Limitaciones y advertencias

- La model card de Xylolabs describe estos pesos como "Text-only MLX weights", aunque el pipeline declarado es `image-text-to-text`; la capacidad multimodal podria no estar disponible en esta conversion.
- El contexto efectivo depende de la memoria disponible: con 36 GB baja a 73K tokens y con 48 GB a 181K, muy por debajo de los 256K nominales.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula (KL 0,003032); para tareas sensibles a la precision conviene validar frente a BF16.
- No se dispone de informacion sobre sesgos del modelo base ni sobre tasas de alucinacion.
- La lista concreta de idiomas soportados no esta disponible; solo se indica "mas de 140 idiomas" en la model card del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo esta orientado a Apple Silicon via MLX; no es directamente desplegable en vLLM, TGI o llama.cpp sin conversion adicional.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
