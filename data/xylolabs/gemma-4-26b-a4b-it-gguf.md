# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

Xylolabs/gemma-4-26B-A4B-it-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo google/gemma-4-26B-A4B-it, desarrollado por Google DeepMind, publicada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo base es un Mixture-of-Experts multimodal de 26B parametros totales con aproximadamente 4B parametros activos ("A4B"), disenado para procesar texto e imagen y generar texto, con soporte de razonamiento configurable y function calling nativo.

La relevancia de esta publicacion radica en que permite desplegar un modelo de la familia Gemma 4 en hardware de consumo: las cuantizaciones van desde 10.013 GB (IQ2_M) hasta 26.860 GB (Q8_0), con ficheros sidecar `mmproj` para la torre de vision. El repositorio incluye un `imatrix` de 113,89 MB y una tabla de fidelidad frente a la referencia BF16 medida en 8 conversaciones (4 en ingles, 4 en coreano, 8x1024 tokens), con KL medio y acuerdo top-1 por cuantizacion.

El modelo base forma parte de la familia Gemma 4, con ventana de contexto de hasta 256K tokens en los modelos medianos, soporte multilingue en mas de 140 idiomas y arquitectura de atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (sliding window local + atencion global completa; ultima capa siempre global) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de la familia Gemma 4 |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; sidecars mmproj en Q8_0 y BF16 |
| Idiomas soportados | Mas de 140 idiomas en la familia Gemma 4; la model card de la cuantizacion lista en y ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con atencion hibrida: intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la capa final sea siempre global. Este diseno busca el coste de memoria y la velocidad de un modelo ligero sin perder la capacidad de atencion de largo alcance. Con 26B parametros totales y unos 4B activos por token, el coste de inferencia se aproxima al de un modelo denso de 4B.

La familia Gemma 4 se publica en variantes preentrenada e instruction-tuned, con cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B). Incluye razonamiento con modos de pensamiento configurables, soporte nativo del rol `system` y function calling nativo. La model card del modelo base no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

La cuantizacion de Xylolabs se ha generado con un fichero `imatrix` propio (113,89 MB) y se evalua frente a la referencia BF16 en GPU completa (`-ngl 99`) sobre 8 conversaciones de chat (4 en ingles, 4 en coreano, 8x1024 tokens), reportando divergencia KL media y acuerdo top-1.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modos de pensamiento configurables.
- Entrada multimodal de texto e imagen con soporte de relacion de aspecto y resolucion variables (via sidecar `mmproj`).
- Entrada de video en la familia Gemma 4; audio nativo solo en E2B, E4B y 12B, no en el 26B A4B.
- Function calling y tool calling nativos, orientados a agentes autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues: mas de 140 idiomas en la familia; la cuantizacion documenta evaluacion en ingles y coreano.
- Conversacional multi-turno con plantilla de chat (`--jinja` en llama.cpp).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite arrastrar historial extenso y documentacion de producto sin truncar.
- Asistente multimodal en escritorio: analisis de capturas, documentos escaneados o graficos mediante el sidecar `mmproj`, ejecutado en local con llama.cpp sobre Metal o CUDA.
- Generacion de codigo asistida en IDE: el function calling nativo permite integrar el modelo en pipelines que invocan herramientas (ejecucion de tests, consulta de repositorio) en flujos de varios pasos.
- Agentes autonomos de automatizacion: con 4B parametros activos, el coste por paso es bajo, adecuado para bucles de razonamiento multi-paso con llamadas a herramientas.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos o informes que superan la ventana de modelos de 32K-128K.
- Despliegue en estacion de trabajo con GPU de consumo: la variante Q4_K_M (17,725 GB) cabe en GPUs de 24 GB y mantiene un 95,57% de acuerdo top-1 con BF16.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL medio y top-1 por fichero, util para elegir el compromiso tamano/fidelidad antes de desplegar.

## Benchmarks y rendimiento

Fidelidad de las cuantizaciones frente a la referencia BF16 (8 conversaciones, 4 en ingles y 4 en coreano, 8x1024 tokens):

| Cuantizacion | Tamano | KL medio | Top-1 |
|---|---:|---:|---:|
| IQ2_M | 10.013 GB | 0.279313 | 83.32% |
| IQ3_XXS | 11.326 GB | 0.290664 | 82.17% |
| Q2_K | 11.872 GB | 0.169775 | 86.84% |
| Q3_K_M | 14.386 GB | 0.061478 | 92.49% |
| IQ4_XS | 14.965 GB | 0.030095 | 94.15% |
| Q4_K_S | 16.440 GB | 0.021641 | 95.38% |
| Q4_K_M | 17.725 GB | 0.020625 | 95.57% |
| Q5_K_M | 19.882 GB | 0.012776 | 96.67% |
| Q6_K | 23.172 GB | 0.008201 | 97.06% |
| Q8_0 | 26.860 GB | 0.007752 | 96.99% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio remite a un fichero BENCHMARKS.md con los 18 ficheros y comparativas entre cuantizadores.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~10 GB (IQ2_M) hasta ~27 GB (Q8_0) solo para pesos; anadir margen para la cache KV, que crece con la longitud de contexto.
- GPU recomendadas: A100 o H100 para contexto completo de 256K y lote alto; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M (17,725 GB) y en GPUs de 16 GB con Q3_K_M (14,386 GB) o IQ4_XS (14,965 GB).
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli para multimodal), con soporte CUDA, Metal y CPU. Requiere llama.cpp `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Comando de referencia: `llama-server -m gemma-4-26B-A4B-it-Q4_K_M.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B A4B IT (esta cuantizacion) | 26B totales, ~4B activos | Hasta 256K | Apache 2.0 | GGUF | Multimodal texto+imagen, thinking configurable, function calling |
| Gemma 4 31B | 31B (denso) | Hasta 256K | Apache 2.0 | Safetensors y GGUF | Mismo contexto y licencia; mayor coste de inferencia al ser denso |
| Gemma 4 12B | 12B | Hasta 256K | Apache 2.0 | Safetensors y GGUF | Incluye audio nativo; menor capacidad que el 26B A4B |
| Gemma 4 E4B | ~4B efectivos | 128K | Apache 2.0 | Safetensors y GGUF | Orientado a dispositivo; contexto reducido a 128K |

Los datos de rendimiento comparado de tareas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible de fidelidad: IQ2_M e IQ3_XXS presentan KL medio de 0,279 y 0,291 con acuerdo top-1 de 83,32% y 82,17%, insuficientes para tareas sensibles.
- La evaluacion de fidelidad se limita a 8 conversaciones de 1024 tokens en ingles y coreano; no cubre contextos largos ni multimodalidad.
- El audio nativo de la familia Gemma 4 no esta disponible en el 26B A4B, solo en E2B, E4B y 12B.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- La model card de la cuantizacion solo lista en y ko como idiomas; el soporte de mas de 140 idiomas proviene de la familia base y no esta verificado en esta cuantizacion.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio y la licencia del modelo base.
- El repositorio ocupa 252,0 GB por incluir 18 ficheros; descargar solo la cuantizacion necesaria.
- Requiere una version concreta de llama.cpp o posterior; versiones antiguas pueden no cargar la arquitectura Gemma 4.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
