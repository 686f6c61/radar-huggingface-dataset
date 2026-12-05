# Xylolabs/Qwen3.5-2B-MLX-4bit

## Resumen

Qwen3.5-2B-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen3.5-2B de Alibaba Qwen, publicada por Xylolabs y empaquetada en el formato MLX para su ejecucion en hardware de Apple Silicon. El repositorio contiene unicamente los pesos de texto del modelo base: la torre de vision y el bloque MTP (multi-token prediction) han sido eliminados, de modo que se trata de un modelo estrictamente de generacion de texto y conversacion.

El modelo base pertenece a la familia Qwen3.5, con 1.881.825.088 parametros reales segun los pesos en safetensors (aproximadamente 1,88 mil millones). La cuantizacion a 4 bits reduce el peso en disco de los 3,78 GB del BF16 de referencia a 1,08 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta. La model card declara una ventana de contexto de 32K tokens en la tabla de recomendacion de hardware.

Su relevancia practica esta en la eficiencia: segun las metricas de la propia model card, esta cuantizacion de 4 bits mantiene una divergencia KL de 0,044418 en WikiText-2 y un 87,91% de acuerdo top-1 con la referencia BF16, cifras notablemente mejores que las de otras cuantizaciones de 4 bits de la comunidad (KL en torno a 0,103 y top-1 en torno al 83%). Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); pesos de texto, sin torre de vision ni bloque MTP |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (esta publicacion); la model card compara tambien con 8 bits y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer de la familia Qwen3.5 de Alibaba Qwen. Esta publicacion concreta no entrena ni ajusta el modelo: es una cuantizacion post-entrenamiento a 4 bits realizada por Xylolabs, orientada al runtime MLX de Apple. El repositorio elimina explicitamente la torre de vision y el bloque MTP presentes en el modelo base, por lo que la arquitectura efectiva queda reducida al stack de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta publicacion; esos datos corresponden al modelo base y no se detallan en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es el propio proceso de cuantizacion: la model card documenta una actualizacion el 2026-12-01 que reemplazo los pesos de 4 bits y mejoro sustancialmente la fidelidad respecto a la referencia BF16 (KL en WikiText-2 de 0,097054 a 0,044418; KL en chat de 0,130638 a 0,044917; KL en held-out de 0,136542 a 0,056776).

## Capacidades

- Generacion de texto y conversacion multi-turno en el runtime MLX.
- Razonamiento general y generacion de codigo heredados del modelo base Qwen3.5-2B (no verificados de forma independiente en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada; la torre de vision fue eliminada en esta publicacion.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar generacion de texto y chat directamente en Apple Silicon con `mlx-lm`, aprovechando el peso de 1,1 GB para mantener baja la presion de memoria.
- Prototipado rapido de asistentes conversacionales: el modelo soporta generacion conversacional y un contexto de 32K, suficiente para mantener historiales de dialogo largos en pruebas de concepto.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo en apps nativas de macOS mediante MLX sin depender de servicios en la nube.
- Tareas de resumen y reescritura de documentos de longitud media: el contexto de 32K permite procesar articulos o informes completos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: usar las metricas de KL y top-1 de la model card como referencia para decidir entre 4 bits y 8 bits segun el equilibrio entre calidad y memoria.
- Educacion e investigacion: estudiar el impacto de la cuantizacion en la calidad de un modelo de ~1,9B parametros con datos de divergencia publicados.
- Filtrado y clasificacion de texto ligera: tareas de extraccion o etiquetado donde el coste computacional por token es un factor critico.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta publicacion) | 1,08 GB | 0,044418 | 87,91% | 0,044917 | 88,22% | 0,056776 | 86,12% |
| MLX 8-bit | 2,00 GB | 0,000400 | 98,76% | 0,000457 | 98,88% | 0,000563 | 98,22% |
| lmstudio-community 8-bit | 2,00 GB | 0,001259 | 97,24% | 0,001297 | 97,69% | 0,001457 | 97,06% |
| mlx-community 8-bit | 2,00 GB | 0,001236 | 97,13% | 0,001294 | 97,82% | 0,001455 | 97,33% |
| lmstudio-community 4-bit | 1,06 GB | 0,103918 | 82,89% | 0,141331 | 82,29% | 0,150942 | 76,37% |
| mlx-community 4-bit | 1,06 GB | 0,103452 | 83,21% | 0,140350 | 81,92% | 0,151857 | 76,22% |
| BF16 | 3,78 GB | referencia | referencia | referencia | referencia | referencia | referencia |

## Requisitos de hardware

- VRAM/memoria estimada: 1,1 GB de pesos en 4 bits; con contexto de 32K la memoria total depende del cache KV y del runtime MLX.
- Hardware objetivo: Apple Silicon con memoria unificada; la model card lista configuraciones de 128 GB, 256 GB y 512 GB con contexto de 32K.
- GPU consumer: no aplica de forma nativa; MLX esta disenado para Apple Silicon. No se documenta soporte para GPU NVIDIA o AMD en esta publicacion.
- Despliegue: `mlx-lm` (version 0.32.2 en el ejemplo de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-4bit | 1,88B | 32K | 1,08 GB | Apache 2.0 | MLX safetensors |
| mlx-community Qwen3.5-2B 4-bit | 1,88B (base) | no disponible | 1,06 GB | Apache 2.0 (base) | MLX |
| lmstudio-community Qwen3.5-2B 4-bit | 1,88B (base) | no disponible | 1,06 GB | Apache 2.0 (base) | MLX |
| mlx-community Qwen3.5-2B 8-bit | 1,88B (base) | no disponible | 2,00 GB | Apache 2.0 (base) | MLX |

En fidelidad frente a BF16, la cuantizacion de Xylolabs muestra una KL de 0,044418 en WikiText-2 frente a 0,103452 de mlx-community 4-bit y 0,103918 de lmstudio-community 4-bit, con un top-1 de 87,91% frente a 83,21% y 82,89% respectivamente. La version de 8 bits de MLX alcanza una KL mucho menor (0,000400) a costa de duplicar el tamano.

## Limitaciones y advertencias

- Solo texto: la torre de vision y el bloque MTP fueron eliminados, por lo que no admite entradas de imagen ni decodificacion especulativa multi-token.
- Dependencia de MLX: no es portable a otros runtimes sin conversion; requiere `mlx-lm` y hardware Apple Silicon.
- Perdida de calidad por cuantizacion: aunque mejor que otras alternativas de 4 bits, la KL de 0,044418 y el top-1 de 87,91% implican divergencia respecto al BF16; para tareas sensibles a la precision conviene valorar la version de 8 bits.
- Idiomas soportados no documentados: no se puede confirmar el rendimiento multilingue de esta cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se documentan mitigaciones especificas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si anaden condiciones.
- Contexto de 32K: la tabla de la model card lo asocia a configuraciones de memoria unificada muy alta (128 GB o mas), lo que sugiere que el contexto completo puede no ser viable en equipos con menos memoria.
- Popularidad baja: 159 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- MLX: https://github.com/ml-explore/mlx
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
