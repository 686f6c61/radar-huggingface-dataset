# Xylolabs/gemma-4-26B-A4B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-4bit` es una cuantizacion en 4 bits y formato MLX de `google/gemma-4-26B-A4B-it`, un modelo multimodal de Google orientado a conversacion image-text-to-text. La variante ha sido producida por Xylolabs para su ejecucion con `mlx-lm` sobre Apple Silicon, con un peso total de repositorio de 14,5 GB y un contexto declarado de 32K tokens en la guia de hardware del autor.

El interes practico de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 de 26B parametros nominales en equipos Apple con memoria unificada de 128 GB o superior, sin necesidad de GPUs CUDA ni de infraestructura de servidor. El autor reporta una fidelidad de top-1 del 90,14 % y una divergencia KL de 0,076783 frente a una referencia GGUF BF16 de llama.cpp, lo que cuantifica la perdida introducida por la cuantizacion a 4 bits.

La model card aclara que se trata de pesos solo de texto ("text-only MLX weights"), pese a que la etiqueta de pipeline sea `image-text-to-text` heredada del modelo base. El recuento de parametros no esta verificado y el propio autor advierte de que no debe inferirse el tamano de pesos ni el consumo de VRAM a partir del identificador `26B-A4B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el autor no detalla si es denso o MoE) |
| Parametros totales | no disponible (el identificador indica 26B, recuento no verificado) |
| Parametros activos | no disponible (el sufijo A4B sugiere 4B activos, sin confirmar por el autor) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX (existe tambien una variante MLX 8-bit del mismo autor) |
| Idiomas soportados | no disponible (campo de idiomas vacio en Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`), repo de 14,5 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos o una combinacion hibrida, ni el numero de capas, cabezas o dimension de embedding. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Lo que si consta es el proceso de la variante publicada: Xylolabs convirtio los pesos de `google/gemma-4-26B-A4B-it` a MLX y los cuantizo a 4 bits, con una recuantizacion registrada el 2 de diciembre de 2026. La evaluacion de fidelidad se realizo sobre texto con plantilla de chat, tomando como referencia el GGUF BF16 de llama.cpp, y se publican graficas de divergencia KL y de acuerdo top-1 tanto para plantilla de chat como para texto plano.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat soportada por `mlx-lm`.
- Capacidad multimodal declarada en la etiqueta de pipeline (`image-text-to-text`), aunque la propia model card indica que estos pesos son solo de texto; no hay confirmacion de que las capacidades de vision funcionen con esta conversion.
- Razonamiento y generacion de codigo: no hay documentacion especifica en la informacion disponible, solo la herencia del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilinguismo: no disponible; el campo de idiomas del repositorio esta vacio.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse integramente en Apple Silicon con 128 GB de memoria unificada y 32K de contexto, lo que permite mantener sesiones largas sin salida a red ni coste por token en la nube.
- Prototipado de aplicaciones de chat sobre `mlx-lm`: la integracion con `mlx_lm.generate` y la API de `mlx-lm` permite incorporar el modelo a scripts de Python para pruebas de prompts, evaluacion de plantillas y comparativas de calidad frente a la variante 8-bit.
- Investigacion sobre efectos de la cuantizacion: el par 4-bit / 8-bit del mismo autor, con metricas KL y top-1 publicadas, sirve para estudiar la relacion entre tamano de archivo y fidelidad en un modelo de 26B nominales.
- Clasificacion y extraccion de informacion sobre documentos largos: con 32K de contexto se pueden procesar contratos, informes o articulos completos en una sola pasada para tareas de resumen, extraccion de entidades o preguntas y respuestas.
- Generacion de texto asistida en entornos sin GPU: equipos con solo Apple Silicon pueden usar el modelo para redaccion tecnica, reescritura o generacion de borradores en lotes, sin depender de CUDA.
- Evaluacion comparativa de cuantizaciones MLX: los scripts y graficas publicados por el autor permiten reproducir la metodologia de medicion de KL y acuerdo top-1 en otros modelos convertidos a MLX.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de la cuantizacion frente a una referencia GGUF BF16 de llama.cpp sobre texto con plantilla de chat:

| Variante | Tamano | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 14,47 GB | 0,076783 | 90,14 % |
| Xylolabs MLX 8-bit | 26,811045 GB | 0,005099 | 97,603 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 128 GB o superior en Apple Silicon, segun la tabla de la model card, con 32K de contexto.
- Tamano en disco: 14,5 GB para los pesos en 4 bits MLX.
- GPU: el formato MLX esta pensado para Apple Silicon (series M); no se documenta soporte para GPUs NVIDIA o AMD con esta variante concreta.
- Cabe en consumer GPU: no disponible; no hay datos de ejecucion en GPUs de consumo con CUDA.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 indicada en el ejemplo del autor) mediante `mlx_lm.generate`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B nominales (no verificado) | 32K | Apache 2.0 | MLX safetensors 4-bit | Top-1 90,14 % frente a GGUF BF16 |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B nominales (no verificado) | no disponible | Apache 2.0 | MLX safetensors 8-bit | Top-1 97,603 %, 26,81 GB |
| google/gemma-4-26B-A4B-it | 26B nominales (no verificado) | no disponible | Apache 2.0 (segun el repositorio derivado) | no disponible | Modelo base original de Google |

No hay datos de terceros comparables en la informacion disponible.

## Limitaciones y advertencias

- La etiqueta de pipeline indica `image-text-to-text`, pero la model card afirma explicitamente que los pesos son solo de texto; no asumir capacidades de vision sin verificarlas.
- El recuento de parametros no esta verificado y el autor advierte de que no debe deducirse el tamano de pesos ni la VRAM del identificador `26B-A4B`.
- La cuantizacion a 4 bits degrada la fidelidad: el acuerdo top-1 baja al 90,14 % y la KL sube a 0,076783 frente a la variante 8-bit (97,603 % y 0,005099). Para tareas sensibles a la precision conviene usar la variante 8-bit.
- No hay informacion sobre idiomas, sesgos, tasas de alucinacion ni comportamiento fuera del ingles; el campo de idiomas del repositorio esta vacio.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos del archivo NOTICE y las condiciones del modelo base de Google.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento extendido en esta variante.
- La variante depende de `mlx-lm` y de hardware Apple Silicon; no es portable a infraestructura CUDA sin reconversion.
- El repositorio registra 507 descargas y 0 likes en el momento de la consulta, por lo que existe poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
