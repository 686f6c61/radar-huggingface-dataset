# Xylolabs/granite-4.2-8b-MLX-8bit

## Resumen

`Xylolabs/granite-4.2-8b-MLX-8bit` es una cuantizacion en 8 bits del modelo `ibm-granite/granite-4.2-8b` de IBM, publicada por Xylolabs y empaquetada en formato MLX para ejecucion nativa en Apple Silicon. El modelo base es un transformer de tipo decoder-only orientado a generacion de texto y conversacion, con aproximadamente 8.000 millones de parametros segun la nomenclatura del identificador.

La ficha resulta relevante para desarrolladores que trabajan en macOS y necesitan ejecutar un modelo de 8B en local con perdida de calidad muy reducida respecto a la referencia BF16: la cuantizacion 8-bit afin con grupo de 64 y normas/escalas/sesgos en BF16 reporta una divergencia KL media de 0,009481 y un 97,12 % de acuerdo top-1 frente al BF16 en WikiText-2, y 0,004258 / 97,50 % en prosa reservada. El repositorio ocupa 9,3 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `ibm-granite/granite-4.2-8b`) |
| Parametros totales | 8B (segun nomenclatura del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (8K con 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16; existe tambien una variante 4-bit OBS de Xylolabs |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `ibm-granite/granite-4.2-8b` (revision `a7042144`) de IBM. La cuantizacion aplica pesos de 8 bits en modo affine con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica en las capas mas sensibles. No se dispone de informacion sobre la arquitectura interna del modelo base (atencion, numero de capas, dimensiones de cabeza) ni sobre el proceso de entrenamiento del original: numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de decodificacion especulativa no estan documentados en la informacion proporcionada.

La model card documenta unicamente el proceso de cuantizacion y la evaluacion de fidelidad frente a la referencia BF16, junto con una variante 4-bit OBS (optimizacion por seleccion de bloques) publicada como modelo hermano `Xylolabs/granite-4.2-8b-MLX-4bit`.

## Capacidades

- Generacion de texto autoregresiva en modo `text-generation`, con soporte para uso conversacional segun los tags del repositorio.
- Ejecucion nativa en Apple Silicon mediante MLX, con el comando `mlx_lm.generate`.
- Cuantizacion 8-bit de alta fidelidad: 97,12 % de acuerdo top-1 con el BF16 en WikiText-2 y 97,50 % en prosa reservada.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada; no se documentan en la model card.
- Soporte multilingue: no disponible; el campo de idiomas del repositorio figura como no disponible.
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente local en macOS: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 24 GB o superior permite disponer de un asistente de 8B en local sin conexion, con hasta 32K de contexto y una perdida de calidad frente a BF16 inferior al 3 % en acuerdo top-1.
- Prototipado de aplicaciones de chat en Apple Silicon: el formato MLX y la API de `ml-explore/mlx-lm` permiten integrar el modelo en aplicaciones Swift o Python para pruebas de concepto de conversacion multi-turno antes de migrar a despliegues en servidor.
- Generacion de texto en portatiles con 16 GB de memoria unificada: la model card indica que el modelo cabe en un MacBook Air o Mac mini de 16 GB con 8K de contexto, lo que habilita tareas de redaccion, resumen o clasificacion en equipos de gama de entrada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16 y un modelo 4-bit hermano, lo que lo convierte en una referencia practica para medir el compromiso entre tamano (9,34 GB frente a 6,55 GB) y fidelidad antes de elegir una cuantizacion para produccion.
- Pipelines de procesamiento de documentos en local: con 32K de contexto en equipos de 24 GB o mas, el modelo puede resumir, extraer informacion o reescribir documentos largos sin enviar datos a servicios externos, lo que resulta util en entornos con requisitos de privacidad.
- Base para ajuste fino o destilacion en Mac: al estar bajo Apache 2.0 y en formato safetensors compatible con MLX, el checkpoint puede servir como punto de partida para experimentos de adaptacion (LoRA) o como referencia cuantizada para validar tecnicas de compresion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,34 GB | 0,009481 | 97,12 % | 0,004258 | 97,50 % |
| Xylolabs MLX 4-bit (OBS) | 6,55 GB | 0,081666 | 90,02 % | 0,044837 | 91,72 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada necesaria: el repositorio ocupa 9,3 GB; la model card indica que el modelo cabe en equipos Apple Silicon desde 16 GB de memoria unificada (con contexto de 8K) y recomienda 24 GB o mas para contexto de 32K.
- Equipos validados en la model card: MacBook Air y Mac mini de 16 GB (8K de contexto); MacBook Pro y Mac mini de 24, 36 y 48 GB; MacBook Pro y Mac Studio de 64 GB; Mac Studio de 128 GB; Mac Studio Ultra de 256 GB (todos con 32K de contexto).
- GPU recomendadas: Apple Silicon con memoria unificada; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) porque el formato MLX es especifico de Apple.
- Despliegue: `mlx_lm` (comando `mlx_lm.generate`) y la guia de Model Zoo de Xylolabs. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-8bit | 8B (base) | 32K (8K con 16 GB) | MLX, 8-bit, 9,34 GB | Apache 2.0 | 97,12 % top-1 vs BF16 en WikiText-2 |
| Xylolabs/granite-4.2-8b-MLX-4bit (OBS) | 8B (base) | no disponible | MLX, 4-bit, 6,55 GB | Apache 2.0 | 90,02 % top-1 vs BF16 en WikiText-2 |
| ibm-granite/granite-4.2-8b | 8B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base de referencia |

No se dispone de datos de rendimiento en tareas ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una divergencia pequena pero no nula frente al BF16 (KL 0,009481 en WikiText-2); para tareas sensibles a la precision numerica conviene validar contra el modelo base.
- El formato MLX es especifico de Apple Silicon: no es directamente desplegable en GPU NVIDIA ni en servidores x86 sin conversion previa.
- Con 16 GB de memoria unificada el contexto queda limitado a 8K, muy por debajo de los 32K disponibles en equipos con 24 GB o mas.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El repositorio tiene 201 descargas y 0 likes, por lo que la validacion comunitaria es muy limitada; conviene realizar pruebas propias antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y aviso de licencia deben respetarse al redistribuir el modelo o sus derivados.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 8B se infiere de la nomenclatura del modelo base y no de un recuento de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-4.2-8b-mlx-8bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
