# Xylolabs/granite-4.2-30b-MLX-4bit

## Resumen

Xylolabs/granite-4.2-30b-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo base ibm-granite/granite-4.2-30b de IBM, publicada en formato MLX y distribuida con licencia Apache 2.0. El repositorio ocupa 21,5 GB en safetensors y esta pensado para ejecutarse con la libreria mlx-lm de Apple en equipos con memoria unificada, sin necesidad de GPUs dedicadas ni de CUDA.

El modelo resuelve el problema de desplegar un LLM de 30.000 millones de parametros, orientado a generacion de texto y conversacion, en portatiles y equipos de sobremesa Mac con 36 GB o mas de memoria unificada. La cuantizacion emplea una mezcla de precisiones (4 bits, 6 bits y 8 bits con escala afin g=64 y normas, escalas y sesgos en BF16) y se acompana de una medicion de divergencia KL frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

Su relevancia actual reside en que permite inferencia local de un modelo de 30B en hardware de consumo Apple, con un compromiso medido de calidad: KL media de 0,053661 y 90,90 % de acuerdo top-1 en WikiText-2 frente al BF16 de referencia. La ficha se publica en diciembre de 2026 y cuenta con 301 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-30b; detalles concretos no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mezcla 4/6/8 bits con afin g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base ibm-granite/granite-4.2-30b de IBM, sobre el que se aplica una cuantizacion post-entrenamiento para MLX. La model card no documenta detalles sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni datos de entrenamiento del modelo base, por lo que no se pueden detallar en esta ficha.

En cuanto al proceso de cuantizacion, Xylolabs aplica una mezcla de precisiones de 4, 6 y 8 bits con grupo de afinidad g=64, manteniendo normas, escalas y sesgos en BF16. La model card reporta la fidelidad frente a la referencia BF16: divergencia KL media de 0,053661 y 90,90 % de acuerdo top-1 en WikiText-2, y 0,031955 de KL y 93,08 % de acuerdo top-1 en prosa reservada. Se ofrece tambien una variante de 8 bits (Xylolabs/granite-4.2-30b-MLX-8bit) de 31,11 GB con KL de 0,0043 y 97,45 % de acuerdo top-1 en WikiText-2.

## Capacidades

- Generacion de texto y conversacion, segun los tags del repositorio (text-generation, conversational).
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm.
- Inferencia compatible con un flujo de arranque rapido (`mlx_lm.generate`) y con agentes de codigo que sigan la guia de la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de LLM en Mac: usar el modelo con mlx-lm en un MacBook Pro de 36 GB o mas para evaluar un modelo de 30B sin GPU dedicada, con un contexto de 32K.
- Asistente conversacional en el escritorio: atender conversaciones multi-turno en aplicaciones locales de escritorio con la ventana de 32K que indica la model card.
- Generacion de codigo en editor local: integrar el modelo como asistente de autocompletado o chat en un IDE que hable con un servidor MLX local; no se confirma soporte de tool calling.
- Analisis y resumen de documentos extensos: procesar documentos de hasta 32K tokens en un Mac Studio de 64 GB o mas, aprovechando la ventana de contexto documentada.
- Investigacion y evaluacion de cuantizaciones: usar el paquete junto con BENCHMARKS.md para comparar KL y acuerdo top-1 de la cuantizacion 4-bit frente a la variante de 8 bits y la referencia BF16.
- Pruebas de agentes de codigo: emplear el prompt de "Quickstart with agents" de la model card para que un agente descargue y ejecute el modelo en mlx-lm, como base para pipelines de desarrollo asistido.
- Despliegue en entornos sin CUDA: escenarios donde las GPUs NVIDIA no estan disponibles y se requiere un LLM de 30B en hardware Apple con 48 GB o 64 GB de memoria unificada.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 21,52 GB | 0,053661 | 90,90 % | 0,031955 | 93,08 % |
| Xylolabs MLX 8-bit | 31,11 GB | 0,004315 | 97,45 % | 0,002718 | 97,95 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 21,52 GB en disco; en la tabla de hardware de la model card se indica que cabe en Mac con 36 GB, 48 GB, 64 GB, 128 GB y 256 GB de memoria unificada.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 36 GB o superior (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra), segun la model card. No se documenta soporte para GPUs NVIDIA.
- Compatibilidad con consumer GPU: si, con GPUs de Apple integradas en Mac de 36 GB o mas; no disponible para GPUs consumer de NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (libreria MLX), con el comando de arranque rapido `mlx_lm.generate --model Xylolabs/granite-4.2-30b-MLX-4bit --prompt "Hello"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-4bit | 30B | 32K | KL WikiText-2 0,0537; top-1 90,90 % | Apache 2.0 | MLX, safetensors |
| Xylolabs/granite-4.2-30b-MLX-8bit | 30B | 32K | KL WikiText-2 0,0043; top-1 97,45 %; 31,11 GB | Apache 2.0 | MLX, safetensors |
| ibm-granite/granite-4.2-30b (base BF16) | 30B | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de 30B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida medible de fidelidad frente al modelo base: 90,90 % de acuerdo top-1 en WikiText-2 y KL de 0,0537, frente al 97,45 % y 0,0043 de la variante de 8 bits.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- El riesgo de alucinacion no esta evaluado en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero no se acompana de clausulas adicionales ni de una politica de uso aceptable en la model card.
- El modelo esta empaquetado en formato MLX y orientado a hardware Apple Silicon; no se garantiza su ejecucion en otros entornos sin conversion adicional.
- La arquitectura concreta, el proceso de entrenamiento del modelo base y los parametros activos no estan documentados en la informacion proporcionada, por lo que las decisiones en produccion deberian verificarse contra la model card del modelo base de IBM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-30b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md): no disponible como URL directa; se referencia en la model card del repositorio.
