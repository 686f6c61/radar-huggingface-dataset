# ununununununununununununununununununun/gemma-4-26B-A4B-philattice-mac

## Resumen

Gemma 4 26B-A4B Philattice gecko-4 es una cuantizacion especializada del modelo Gemma 4 26B-A4B-it de Google, empaquetada por el usuario `ununununununununununununununununununun` para ejecutarse en Macs con Apple Silicon de 16 GB de memoria unificada. Se trata de un modelo MoE (Mixture of Experts) de 26.000 millones de parametros totales con 4.000 millones activos, cuantizado a 4,25 bits por peso mediante el esquema propietario gecko-4 (`phx-gecko4-v1`), que combina indices de codebook de 4 bits con una escala fp16 por cada 64 pesos.

La relevancia de este repositorio radica en que implementa un runtime de streaming de expertos desde SSD: los 128 expertos de las 30 capas MoE se cuantizan y se cargan dinamicamente desde disco (unos 4,5 GB residentes en memoria), lo que permite ejecutar un modelo de 26B en un MacBook de 16 GB sin swapping. Incluye un servidor compatible con la API de OpenAI (`mlx_lm.server`) con kernels Metal precompilados para Apple Silicon.

El modelo esta pensado exclusivamente para macOS con Apple Silicon y Metal 4 TensorOps, y el autor reporta mejoras de calidad (KL un 40% inferior a mxfp4 estandar) y de velocidad de decodificacion (hasta +35% en contextos de 1k tokens) frente a la cuantizacion mxfp4 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 30 capas MoE con 128 expertos por capa |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 4B (4.000 millones) |
| Longitud de contexto | No disponible explicitamente; se reportan pruebas con prompts de hasta 32k tokens |
| Tipos de cuantizacion | gecko-4 (`phx-gecko4-v1`): 4 bits de indice de codebook + 1 escala fp16 por cada 64 pesos = 4,25 bits/peso; prefill W8A8 (int8 codebook x int8 activaciones) o a16 (bf16) |
| Idiomas soportados | No disponible (la evaluacion incluye ingles, ruso, codigo, agente y matematicas) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Packs propietarios `.phx` (12,14 GB en 30 ficheros de 404,8 MB) + runtime Python MLX y kernels Metal precompilados |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it de Google, un transformer MoE con 30 capas de mezcla de expertos, 128 expertos por capa y 4B parametros activos de 26B totales. La cuantizacion gecko-4 re-cuantiza exclusivamente los 128 expertos de las 30 capas MoE; la atencion, los embeddings y el router se mantienen sin cambios respecto a `mlx-community/gemma-4-26b-a4b-it-mxfp4`. El esquema emplea un codebook de 4 bits con una escala fp16 por grupo de 64 pesos y retroalimentacion de error estilo GPTQ sobre datos de calibracion enmarcados en formato de chat.

La innovacion tecnica principal es el streaming de expertos desde SSD: los packs gecko-4 (30 x 404,8 MB = 12,14 GB) se leen directamente desde disco durante la inferencia, manteniendo unos 4,5 GB residentes en memoria. La decodificacion usa un kernel Metal fusionado de gather-GEMV (gate/up + GeGLU, down + suma ponderada por router) que lee los packs directamente. El prefill usa un GEMM agrupado fusionado sobre Metal 4 TensorOps en modo W8A8 (pesos int8 del codebook x activaciones int8, escalas por grupo de 64), con opcion `PHI_PREFILL=a16` para mantener activaciones bf16. El runtime incluye kernels precompilados (`gecko4rt.cpython-312-darwin.so` y `gecko4rt.metallib`).

## Capacidades

- Generacion de texto en modo chat con formato Gemma, incluyendo soporte de tool calling y function calling via `mlx_lm.server`.
- Razonamiento y matematicas: la evaluacion del autor incluye secuencias de chat de matematicas y agente.
- Generacion de codigo: la evaluacion incluye secuencias de codigo.
- Capacidades multilingues: se evalua en ingles y ruso (aunque el ruso muestra un top-1 ligeramente inferior a mxfp4: 95,0% vs 96,6%).
- Servidor compatible con OpenAI chat completions con streaming, una peticion cada vez y modo thinking desactivado.
- Endpoint `/v1/models` que reporta `gemma-4-26b-philattice` (o `gemma-4-26b-mxfp4` con `PHI_BACKEND=stock`); acepta cualquier nombre de modelo solicitado.
- No se mencionan capacidades de vision, audio ni thinking mode activo en la informacion disponible.

## Casos de uso

- Asistente local en MacBook Air de 16 GB: el modelo cabe en memoria unificada gracias al streaming de expertos desde SSD (4,5 GB residentes), permitiendo ejecutar un MoE de 26B en un portatil fanless sin swapping.
- Desarrollo de agentes y tool calling en local: el servidor `mlx_lm.server` expone la API de OpenAI con soporte de tool calls de Gemma, adecuado para prototipar agentes que necesitan privacidad y no dependen de la nube.
- Generacion de codigo en entornos sin conexion: con 22,5 tok/s de decodificacion en contextos cortos, es viable para autocompletado y generacion de codigo en un flujo de trabajo local.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye datos brutos de evaluacion (KL vs bf16, top-1 agreement, comparativa compilado vs fuente), util para estudiar el impacto de esquemas de cuantizacion en modelos MoE.
- Chat multilingue (ingles/ruso) con contexto medio: el modelo mantiene calidad cercana a bf16 (KL 0,024 vs 0,040 de mxfp4) en contextos de 1k a 8k tokens.
- Servicio de inferencia local para prototipos: el servidor compatible con OpenAI permite sustituir llamadas a APIs externas por inferencia local en pruebas de integracion y demos.

## Benchmarks y rendimiento

Calidad (12 secuencias de chat en ingles, ruso, codigo, agente y matematicas; 4063 tokens de respuesta; referencia bf16 capa por capa):

| Variante | KL vs bf16 (media) | Top-1 agreement |
|---|---|---|
| mxfp4 estandar | 0,04045 | 96,04% |
| gecko-4 W8A8 prefill (por defecto) | 0,02442 | 96,26% |
| gecko-4 a16 prefill | 0,02473 | 96,36% |

Velocidad (MacBook Air M5, 16 GB, fanless, con corriente; chunks de prefill de 4096 tokens, greedy):

| Variante | Prefill 1k (tok/s) | Decode 1k (tok/s) | Prefill 32k (tok/s) | Decode 32k (tok/s) |
|---|---|---|---|---|
| mxfp4 estandar | 375 / 429 | 16,8 / 17,1 | 423 | 10,47 |
| gecko-4 W8A8 | 365 / 489 | 22,9 / 23,2 | 385 | 10,44 |

Servidor (chunks de 2048 tokens): prompt de 927 tokens a 330 tok/s de prefill (TTFT 2,8 s) y 22,5 tok/s de decode; prompt de 8149 tokens a 697 tok/s de prefill (TTFT 11,7 s) y 20,4 tok/s de decode. En contexto de 32k no hay ganancia de decode porque la atencion sobre la KV cache cuesta 75-82 ms/token en todas las variantes.

## Requisitos de hardware

- Memoria: 16 GB de memoria unificada en Apple Silicon (unos 4,5 GB residentes gracias al streaming de expertos desde SSD).
- Disco: aproximadamente 27 GB (12,1 GB de packs + unos 14 GB del modelo base).
- GPU recomendadas: Apple Silicon con Metal 4 TensorOps; desarrollado y probado solo en M5, chips anteriores sin probar.
- Sistema operativo: macOS 27, Python 3.12, `mlx==0.32.5` y `mlx-lm==0.32.2` (el binario esta compilado contra exactamente estas versiones).
- Despliegue: runtime MLX propio con kernels Metal precompilados y servidor `mlx_lm.server` (compatible con OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,5-23,2 tok/s de decode a 1k y 10,44-10,55 tok/s a 32k; prefill de 365-489 tok/s a 1k y 385-392 tok/s a 32k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Philattice gecko-4 (este) | 26B totales / 4B activos | Hasta 32k probado | 0,02442 | Apache 2.0 | Hugging Face, solo macOS Apple Silicon |
| Gemma 4 26B-A4B-it mxfp4 | 26B totales / 4B activos | Hasta 32k probado | 0,04045 | Apache 2.0 | Hugging Face, MLX |
| Gemma 4 26B-A4B-it bf16 | 26B totales / 4B activos | No disponible | 0 (referencia) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en macOS con Apple Silicon y Metal 4 TensorOps; probado unicamente en M5, chips anteriores sin verificar.
- Depende de versiones exactas de Python (3.12), `mlx==0.32.5` y `mlx-lm==0.32.2`; el binario compilado esta ligado a esas versiones.
- La evaluacion de calidad uso textos generados por el modelo mxfp4 (favorece a mxfp4) y los tokens estan correlacionados, por lo que el intervalo de confianza bootstrap (0,0217-0,0273) es solo indicativo.
- El ruso muestra un top-1 inferior a mxfp4 (95,0% vs 96,6%) aunque su KL sea menor.
- En contextos largos (32k) no hay ganancia de decode: la atencion sobre la KV cache domina con 75-82 ms/token.
- El kernel de decode es varias veces mas lento cuando el argumento de pesos es una vista (slice) de un array mayor; el loader del repositorio siempre pasa arrays completos.
- El servidor procesa una peticion cada vez y el modo thinking esta desactivado.
- Riesgo de alucinacion y sesgos: no se reportan evaluaciones de sesgo ni de tasas de alucinacion en la informacion disponible.
- Restricciones de licencia: Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google, que puede imponer condiciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-4-26B-A4B-philattice-mac
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4
