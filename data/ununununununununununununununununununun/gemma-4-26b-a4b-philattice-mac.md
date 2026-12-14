# ununununununununununununununununununun/gemma-4-26B-A4B-philattice-mac

## Resumen

Gemma 4 26B-A4B Philattice gecko-4 es una re-cuantizacion del modelo Gemma 4 26B-A4B-it de Google, empaquetada junto con un runtime especifico para Macs con Apple Silicon. El autor, identificado en Hugging Face como `ununununununununununununununununununun`, ha re-cuantizado los 128 expertos de las 30 capas MoE del modelo original a un formato propio denominado gecko-4 (`phx-gecko4-v1`), que emplea un indice de codebook de 4 bits mas una escala fp16 por cada 64 pesos, resultando en 4,25 bits por peso. El objetivo es ejecutar un modelo de 26B parametros totales en un MacBook con solo 16 GB de memoria unificada, sin recurrir al swap.

La innovacion principal no es solo la cuantizacion, sino el streaming de expertos desde el SSD: el runtime mantiene aproximadamente 4,5 GB residentes en memoria y lee los packs de expertos bajo demanda, lo que permite que el modelo completo (12,14 GB de packs) funcione en un equipo de 16 GB. El repositorio incluye kernels Metal precompilados, un servidor compatible con la API de OpenAI y datos de evaluacion crudos. Es, por tanto, un artefacto muy especifico: no es un modelo entrenado desde cero ni un fine-tuning, sino una optimizacion de inferencia para hardware concreto.

El modelo base es Gemma 4 26B-A4B-it, una arquitectura MoE con 26B parametros totales y 4B activos por token, disenada para generacion de texto, razonamiento, codigo y uso de herramientas. Esta version hereda esas capacidades, pero con una calidad de cuantizacion que, segun los datos del autor, reduce la divergencia KL frente a la referencia bf16 en un 40% respecto al mxfp4 estandar, a costa de requerir hardware muy reciente (Metal 4 TensorOps, probado solo en M5) y un stack de software fijado a versiones exactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 capas MoE, 128 expertos por capa |
| Parametros totales | 26B (modelo base Gemma 4 26B-A4B-it) |
| Parametros activos | 4B (aproximado, segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible (el modelo base Gemma 4 soporta contexto largo; el autor prueba hasta 32k tokens) |
| Tipos de cuantizacion | gecko-4 (`phx-gecko4-v1`): 4 bits codebook + fp16 scale por 64 pesos = 4,25 bits/peso; prefill W8A8 (int8 pesos x int8 activaciones) o a16 (bf16); atencion, embeddings y router en mxfp4 sin cambios |
| Idiomas soportados | no disponible (evaluado en ingles, ruso y codigo) |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | Packs `.phx` propietarios (30 x 404,8 MB) + runtime Python/Metal; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: 30 capas MoE con 128 expertos cada una y aproximadamente 4B parametros activos por token sobre un total de 26B. Esta version no entrena el modelo: parte de `google/gemma-4-26B-A4B-it` y de la variante `mlx-community/gemma-4-26b-a4b-it-mxfp4`, y solo re-cuantiza los pesos de los expertos. La atencion, los embeddings y el router se mantienen sin cambios respecto al mxfp4 original.

La innovacion tecnica reside en el esquema gecko-4: cada bloque de 64 pesos se representa con un indice de codebook de 4 bits mas una escala fp16, con retroalimentacion de error estilo GPTQ sobre datos de calibracion en formato de chat. Para el prefill se usa un GEMM agrupado fusionado en Metal 4 TensorOps con cuantizacion W8A8 (pesos int8 del codebook x activaciones int8, escalas por grupo de 64); la opcion `PHI_PREFILL=a16` mantiene activaciones bf16. La decodificacion emplea un GEMV gather fusionado en Metal que lee los packs directamente desde el SSD. El runtime hace streaming de expertos, manteniendo unos 4,5 GB residentes. No hay datos sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el modo thinking desactivado por defecto en el servidor incluido.
- Razonamiento y matematicas, evaluado por el autor con secuencias de chat que incluyen matematicas.
- Generacion de codigo, con secuencias de evaluacion especificas de codigo.
- Soporte de tool calling / function calling de Gemma a traves de `mlx_lm.server` (OpenAI chat completions).
- Capacidades de agente y razonamiento multi-paso, segun las secuencias de evaluacion tipo "agent" del autor.
- Capacidades multilingues: evaluado en ingles y ruso, aunque no se detalla la lista completa de idiomas.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`, streaming), con un modelo reportado como `gemma-4-26b-philattice`.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en MacBook de 16 GB: el caso de uso central del repositorio. Permite ejecutar un modelo de 26B parametros totales en un portatil fanless gracias al streaming de expertos desde el SSD, sin swap y con unos 4,5 GB residentes en memoria.
- Asistente de codigo en local: el modelo base esta orientado a generacion de codigo y el servidor expone una API compatible con OpenAI, por lo que puede conectarse a editores o herramientas que hablen ese protocolo sin enviar datos a la nube.
- Prototipado de agentes con tool calling: al soportar function calling de Gemma y razonamiento multi-paso, sirve para probar flujos de agente en local antes de desplegarlos en infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: los packs gecko-4 y los datos de KL/top-1 frente a bf16 y mxfp4 permiten a investigadores comparar esquemas de cuantizacion con codebook en hardware Apple.
- Procesamiento de documentos de contexto medio: con decodificacion a 22,5 tok/s en prompts de ~900 tokens y 20,4 tok/s en prompts de ~8k tokens, es viable para resumenes y extraccion sobre textos de varios miles de tokens.
- Servidor personal de chat con privacidad: al ejecutarse integramente en local con una API estandar, encaja en escenarios donde no se permite salida de datos a servicios externos.
- Banco de pruebas de kernels Metal: el repositorio incluye microbenchmarks y comparativas compilado vs fuente, util para desarrolladores que trabajen con Metal 4 TensorOps.

## Benchmarks y rendimiento

Calidad (12 secuencias de chat en ingles, ruso, codigo, agente y matematicas; 4063 tokens de respuesta; referencia bf16 por capas):

| Variante | KL vs bf16 (media) | Top-1 agreement |
|---|---|---|
| mxfp4 estandar | 0,04045 | 96,04% |
| gecko-4, prefill W8A8 (por defecto) | 0,02442 | 96,26% |
| gecko-4, prefill a16 | 0,02473 | 96,36% |

Velocidad (MacBook Air M5, 16 GB, sin ventilador, corriente alterna; chunks de prefill de 4096 tokens; greedy):

| Variante | Prefill 1k (tok/s) | Decode 1k (tok/s) | Prefill 32k (tok/s) | Decode 32k (tok/s) |
|---|---|---|---|---|
| mxfp4 estandar | 375 / 429 | 16,8 / 17,1 | 423 | 10,47 |
| gecko-4 W8A8 | 365 / 489 | 22,9 / 23,2 | 385 | 10,44 |

Servidor (chunks de 2048 tokens): prompt de 927 tokens a 330 tok/s de prefill (TTFT 2,8 s) y 22,5 tok/s de decode; prompt de 8149 tokens a 697 tok/s de prefill (TTFT 11,7 s) y 20,4 tok/s de decode. En contexto largo (32k) no hay ganancia de decode porque la atencion sobre la KV cache domina con 75-82 ms/token, y el prefill es aproximadamente un 9% mas lento que el mxfp4 estandar. El autor advierte que los textos de evaluacion fueron generados por el modelo mxfp4 (lo que favorece a mxfp4) y que los tokens estan correlacionados, por lo que el intervalo de confianza bootstrap (0,0217-0,0273 para W8A8) es solo indicativo.

## Requisitos de hardware

- VRAM/memoria: unos 4,5 GB residentes en memoria unificada durante la inferencia, mas 12,1 GB de packs en disco y aproximadamente 14 GB del modelo base; en total unos 27 GB de disco.
- GPU: exclusivamente Apple Silicon con Metal 4 TensorOps; desarrollado y probado solo en M5, chips anteriores sin probar.
- No cabe en GPU consumer NVIDIA en este formato: los packs `.phx` y los kernels Metal son especificos de Apple Silicon.
- Sistema operativo: macOS 27; Python 3.12; `mlx==0.32.5` y `mlx-lm==0.32.2` exactos (el binario esta compilado contra esas versiones).
- Despliegue: servidor `mlx_lm.server` incluido (`serve.py`, `run_server.sh`, `stop_server.sh`), API compatible con OpenAI, una peticion a la vez, thinking desactivado. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1,76-2,8 s para prompts de ~900 tokens y 10,25-11,7 s para prompts de ~8k; decode de 17,7-22,5 tok/s en servidor. Advertencia del autor: el kernel de decode es varias veces mas lento si el argumento de pesos es una vista de un array mayor; el loader del repositorio siempre pasa arrays completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Philattice gecko-4 (este) | 26B totales / 4B activos | hasta 32k probado | gecko-4, 4,25 bits/peso + W8A8 | Apache 2.0 | Hugging Face, solo Apple Silicon M5 |
| mlx-community/gemma-4-26b-a4b-it-mxfp4 | 26B totales / 4B activos | no disponible | mxfp4 (4 bits) | Apache 2.0 | Hugging Face, MLX |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | bf16 | licencia Gemma 4 | Hugging Face |

Frente al mxfp4 estandar, esta variante ofrece aproximadamente un 40% menos de KL al mismo bits/peso y un +35% de decode en contexto de 1k tokens, pero exige hardware mas reciente y un stack de software fijado. Frente al modelo base en bf16, la calidad es inferior (KL 0,02442 frente a la referencia), aunque el autor reporta que la variante gecko-4 sin cuantizar activaciones alcanza KL 0,0035 y top-1 del 98,6%. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware muy restringido: solo probado en Apple M5 con Metal 4 TensorOps y macOS 27; chips anteriores quedan sin verificar.
- Dependencias fijadas: Python 3.12, `mlx==0.32.5` y `mlx-lm==0.32.2`; el binario compilado no funciona con otras versiones.
- Una sola peticion simultanea en el servidor y thinking desactivado por defecto.
- En contexto de 32k no hay ganancia de decode y el prefill es un 9% mas lento que mxfp4; la ventaja se limita a contextos cortos y medios.
- La evaluacion de calidad usa textos generados por el propio modelo mxfp4, lo que favorece a mxfp4; los intervalos de confianza son solo indicativos por correlacion entre tokens.
- El top-1 en ruso es inferior al de mxfp4 (95,0% frente a 96,6%) aunque su KL sea menor; el rendimiento multilingue no esta detallado.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Licencia Apache 2.0 en el repositorio, pero con enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de produccion.
- Formato de pesos propietario (`.phx`) y runtime especifico: no portable a otros stacks de inferencia.
- Rendimiento del kernel de decode degradado si se pasan vistas de arrays en lugar de arrays completos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-4-26B-A4B-philattice-mac
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante mxfp4 de referencia: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
