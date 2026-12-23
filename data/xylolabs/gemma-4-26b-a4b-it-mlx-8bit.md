# Xylolabs/gemma-4-26B-A4B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-8bit` es una cuantizacion en 8 bits en formato MLX de `google/gemma-4-26B-A4B-it`, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple silicon. El modelo base es un modelo multimodal de tipo image-text-to-text de Google con arquitectura MoE (segun la nomenclatura A4B, 26B parametros totales y aproximadamente 4B activos), aunque la model card de esta cuantizacion indica que los pesos publicados son de texto ("Text-only MLX weights").

La relevancia de esta ficha radica en que ofrece una version cuantizada de 26,81 GB que reduce el peso del checkpoint original manteniendo una fidelidad alta frente al BF16 de referencia: KL de 0,005099 y una tasa de coincidencia top-1 del 97,60 % en texto con plantilla de chat. Esta pensada para ejecutar el modelo en equipos Apple con memoria unificada de 128 GB o superior mediante `mlx-lm`.

La licencia declarada es Apache 2.0. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura A4B del modelo base); detalles no disponibles |
| Parametros totales | 26B (segun nombre del modelo base); recuento sin verificar |
| Parametros activos | ~4B (segun nomenclatura A4B); no confirmado en la informacion disponible |
| Longitud de contexto | 32K (indicado en la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |
| Tamano del repositorio | 26,8 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Pipeline | image-text-to-text (modelo base); pesos publicados de texto |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura interna del modelo base. Por la nomenclatura `26B-A4B` se infiere una arquitectura de mezcla de expertos (MoE) con 26B parametros totales y aproximadamente 4B activos por token, pero este dato no se confirma explicitamente en la informacion disponible. El modelo base es multimodal (image-text-to-text), si bien los pesos publicados por Xylolabs son "text-only MLX weights" para `mlx-lm`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base. La contribucion de Xylolabs consiste en la conversion de los pesos a MLX y su cuantizacion a 8 bits, con evaluacion de fidelidad frente a un GGUF BF16 de llama.cpp como referencia. La cuantizacion 8-bit alcanza un KL de 0,005099 y un top-1 del 97,60 %, frente al KL de 0,076783 y top-1 del 90,142 % de la variante 4-bit del mismo autor.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `conversational`).
- El modelo base es multimodal image-text-to-text; los pesos MLX publicados son solo de texto, por lo que la vision no esta disponible en esta cuantizacion.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Ejecucion local en Apple silicon mediante `mlx-lm` (version 0.32.2 en el ejemplo de uso).

## Casos de uso

- Asistente conversacional local en Mac: ejecutar un modelo de 26B parametros en un equipo Apple con 128 GB de memoria unificada usando `mlx-lm.generate`, sin depender de la nube y con contexto de 32K tokens.
- Prototipado de aplicaciones de chat en Apple silicon: integrar el modelo en aplicaciones macOS o iOS mediante la libreria MLX, aprovechando el formato nativo de Apple para acelerar la inferencia en GPU y Neural Engine.
- Evaluacion de fidelidad de cuantizaciones: usar la tabla de KL y top-1 publicada para decidir entre la variante 8-bit (26,81 GB, top-1 97,60 %) y la 4-bit (14,47 GB, top-1 90,142 %) segun la memoria disponible y la tolerancia a perdida de calidad.
- Procesamiento de documentos largos en local: con 32K tokens de contexto, resumir o analizar contratos, informes o articulos en un entorno privado sin salida de datos a terceros.
- Generacion de texto en pipelines de investigacion: comparar el comportamiento del modelo cuantizado frente al BF16 de referencia en tareas de chat para validar que la cuantizacion 8-bit no degrada el resultado.
- Despliegue en estaciones de trabajo Apple de gama alta: servir el modelo con `mlx-lm` en equipos de 128 GB, 256 GB o 512 GB de memoria unificada, segun la tabla de hardware de la model card.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a un GGUF BF16 de llama.cpp como referencia, sobre texto con plantilla de chat:

| Cuantizacion | Tamano | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 26,81 GB | 0,005099 | 97,60 % |
| Xylolabs MLX 4-bit | 14,467865 GB | 0,076783 | 90,142 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26,8 GB de pesos en 8 bits; la model card recomienda equipos Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple silicon con memoria unificada de 128 GB o superior (segun la tabla de la model card). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no hay datos para GPU de consumo; el formato MLX esta orientado a Apple silicon.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 en el ejemplo), con `mlx_lm.generate`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B (A4B) | 32K | 8-bit | Apache 2.0 | MLX safetensors |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B (A4B) | no disponible | 4-bit | Apache 2.0 | MLX safetensors |
| google/gemma-4-26B-A4B-it | 26B (A4B) | no disponible | BF16 (base) | no disponible en esta ficha | safetensors |

No se dispone de datos de rendimiento de benchmarks estandar para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Los pesos publicados son solo de texto ("Text-only MLX weights"), por lo que las capacidades de vision del modelo base image-text-to-text no estan disponibles en esta cuantizacion.
- La cuantizacion 8-bit introduce una perdida de fidelidad medible (KL 0,005099, top-1 97,60 % frente al BF16 de referencia); para tareas sensibles a la precision conviene validar frente al modelo base.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla de los 32K indicados.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y el aviso NOTICE del autor.
- El formato MLX limita el despliegue a hardware Apple silicon; no es directamente portable a GPU NVIDIA sin reconversion.
- La model card no documenta soporte de tool calling, agentes ni modo de pensamiento; no debe asumirse su disponibilidad.
- El modelo tiene 512 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit/blob/main/BENCHMARKS.md
