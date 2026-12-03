# Xylolabs/gemma-4-E2B-MLX-8bit

## Resumen

Gemma 4 E2B es un modelo de lenguaje multimodal desarrollado por Google DeepMind, perteneciente a la familia Gemma 4 publicada bajo licencia Apache 2.0. Esta ficha concreta corresponde a la version cuantizada a 8 bits en formato MLX realizada por Xylolabs, pensada para ejecucion local en hardware Apple Silicon mediante la libreria `mlx-lm`. El modelo base procesa texto e imagen (con soporte de audio en las variantes E2B, E4B y 12B) y genera texto, con una ventana de contexto de 128K tokens en los modelos pequenos de la familia.

La version de Xylolabs omite las torres de vision y audio, por lo que los pesos publicados son exclusivamente de texto. El repositorio contiene 4.628.569.379 parametros en formato safetensors y ocupa 5,0 GB. La cuantizacion a 8 bits reduce el peso a 4,918 GB manteniendo una fidelidad alta respecto a los pesos BF16 originales (KL de 0,002446 y 97,441% de acuerdo top-1 en WikiText-2).

Su relevancia radica en ofrecer una via practica para ejecutar un modelo de la familia Gemma 4 en equipos de consumo con memoria unificada, desde un Mac mini M4 de 16 GB hasta estaciones Mac Studio, sin necesidad de GPUs dedicadas. Es una opcion adecuada para prototipado local, experimentacion con agentes y despliegues de inferencia en el borde con requisitos moderados de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; variante densa segun el modelo base E2B) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K en la guia de hardware del autor; el modelo base declara 128K para modelos pequenos |
| Tipos de cuantizacion | 8 bits (esta version); 4 bits disponible en repo separado; BF16 como referencia |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura transformer de la familia Gemma 4, que combina variantes densas y Mixture-of-Experts en distintos tamanos. La variante E2B pertenece al segmento de modelos pequenos optimizados para ejecucion en dispositivo. La familia incorpora modos de razonamiento configurables (thinking modes), soporte nativo del rol `system` y capacidades multimodales (texto, imagen y audio en los modelos E2B, E4B y 12B).

Esta version concreta es una conversion de pesos a MLX con cuantizacion a 8 bits realizada por Xylolabs. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada. La model card del autor referencia el informe tecnico del modelo base (arXiv:2607.02770) para detalles de entrenamiento. La conversion elimina las torres de vision y audio, conservando unicamente los pesos de texto.

## Capacidades

- Generacion de texto en modo texto unicamente en esta version (las torres de vision y audio fueron omitidas en la conversion).
- Razonamiento con modos de pensamiento configurables, heredados del modelo base.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma, segun la model card del modelo base.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues del modelo base (mas de 140 idiomas), aunque no verificadas en esta cuantizacion concreta.
- Capacidad de ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un Mac mini M4 de 16 GB para experimentar con generacion de texto sin depender de la nube, gracias a sus 4,9 GB de pesos en 8 bits.
- Asistentes de codigo en el escritorio: integrar el modelo en flujos de autocompletado o explicacion de codigo en el entorno local del desarrollador, aprovechando el soporte de tool calling del modelo base.
- Agentes multi-paso en el borde: construir pipelines agenticos que requieran function calling y contexto moderado (hasta 32K segun la guia del autor) ejecutandose enteramente en hardware Apple.
- Procesamiento de documentos de longitud media: resumir o extraer informacion de textos que quepan en la ventana de contexto indicada por el autor (32K tokens), con la fidelidad de la cuantizacion a 8 bits.
- Evaluacion y benchmarking de cuantizaciones: usar el modelo como referencia para comparar el impacto de 8 bits frente a 4 bits en tareas de generacion, apoyandose en las metricas KL y top-1 publicadas.
- Despliegue de bajo coste en estaciones Mac Studio: servir inferencia de texto en un entorno de laboratorio o equipo interno con memoria unificada de 36-512 GB, segun la tabla de hardware del autor.
- Educacion e investigacion: estudiar el comportamiento de un modelo de la familia Gemma 4 en formato MLX sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de cuantizacion frente a los pesos MLX BF16, medidas con WikiText-2 mediante `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,918 GB | 0,002446 | 97,441% | 0,002459 | 97,902% | 6/7 |
| MLX 4-bit | 3,160 GB | 0,027355 | 92,676% | 0,025299 | 93,069% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta version cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: 4,918 GB para los pesos en 8 bits; se requiere memoria adicional para el contexto y el estado de inferencia.
- Hardware recomendado por el autor: Mac mini M4 (16 GB o 24 GB unificados), Mac Studio M5 Max (36, 48, 64 o 128 GB unificados), Mac Studio M5 Ultra (96, 256 o 512 GB unificados).
- Cabe en GPU de consumo con memoria unificada: si, en equipos Apple Silicon desde 16 GB. No se documenta soporte para GPUs NVIDIA en esta version MLX.
- Opciones de despliegue: `mlx-lm` version 0.32.2 (comando `mlx_lm.generate`). Existe una version GGUF en `Xylolabs/gemma-4-E2B-GGUF` para otros runners.
- Contexto maximo segun la guia del autor: 32K tokens.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | 4.628.569.379 | 32K (guia del autor) | MLX safetensors 8 bits | Apache 2.0 | Solo texto; optimizado para Apple Silicon |
| Xylolabs/gemma-4-E2B-MLX-4bit | no disponible | 32K (guia del autor) | MLX 4 bits | Apache 2.0 | Menor tamano (3,160 GB), mayor perdida de fidelidad (KL 0,027355) |
| google/gemma-4-E2B (base) | no disponible | 128K (familia) | safetensors BF16 | Apache 2.0 | Multimodal completo (texto, imagen, audio); pesos de referencia |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version omite las torres de vision y audio: no procesa imagenes ni audio, a diferencia del modelo base.
- Solo texto: cualquier caso de uso multimodal requiere el modelo base original.
- La ventana de contexto indicada por el autor es de 32K, inferior a los 128K declarados para los modelos pequenos de la familia; conviene verificar el comportamiento en contextos largos.
- La cuantizacion a 8 bits introduce una degradacion pequena pero medible (KL 0,002446; top-1 97,441% en WikiText-2); para tareas sensibles puede ser preferible BF16.
- No se documentan sesgos especificos ni tasas de alucinacion para esta version; el modelo base hereda los sesgos de sus datos de entrenamiento.
- Compatibilidad limitada a `mlx-lm` 0.32.2 y hardware Apple Silicon; no se garantiza funcionamiento en otras plataformas con estos pesos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base (NOTICE) y la licencia de Gemma 4 referenciada por Google.
- El repositorio tiene muy poca adopcion (40 descargas, 0 likes) y fue actualizado recientemente; no hay validacion independiente de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Version GGUF: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
