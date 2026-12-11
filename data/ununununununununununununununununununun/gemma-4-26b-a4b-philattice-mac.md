# ununununununununununununununununununun/gemma-4-26B-A4B-philattice-mac

## Resumen

Gemma 4 26B-A4B Philattice gecko-4 es una redistribución del modelo Gemma 4 26B-A4B-it de Google, adaptada por el usuario `ununununununununununununununununununun` para su ejecución local en Macs con Apple Silicon. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales y 4.000 millones de parámetros activos por token, distribuidos en 30 capas MoE con 128 expertos cada una. La contribución principal de esta ficha es la recuantización de todos los expertos con el formato propietario Philattice gecko-4 (`phx-gecko4-v1`), que emplea un índice de codebook de 4 bits más una escala fp16 por cada 64 pesos, resultando en 4,25 bits por peso, idéntico tamaño al mxfp4 pero con menor error de cuantización.

El objetivo declarado es hacer viable la inferencia de un modelo de 26B en un MacBook de 16 GB de RAM unificada, mediante streaming de expertos desde el SSD (unos 4,5 GB residentes en memoria). El repositorio incluye un runtime compilado en Metal 4 TensorOps, con kernels precompilados para decodificación y prefill, y un servidor compatible con la API de OpenAI a través de `mlx_lm.server`. Está desarrollado y probado exclusivamente en un M5, con macOS 27 y Python 3.12.

La relevancia de esta ficha radica en su enfoque práctico: demuestra que es posible servir un MoE de 26B en hardware de consumo Apple con una pérdida de calidad medida (KL frente a bf16 de 0,0244, frente a 0,0405 del mxfp4 estándar) y un rendimiento de decodificación de aproximadamente 23 tok/s en contextos de 1k tokens. No obstante, es un artefacto muy específico de plataforma, sin datos de benchmarks estándar publicados y con licencia Apache 2.0 que hereda las restricciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 30 capas MoE con 128 expertos por capa |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (4B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 4 26B-A4B-it soporta contexto largo; en las pruebas se usa hasta 32k tokens) |
| Tipos de cuantizacion | Philattice gecko-4 (`phx-gecko4-v1`): 4 bits por peso + 1 escala fp16 por cada 64 pesos = 4,25 bits/peso; prefill W8A8 (int8 codebook × int8 activaciones, escalas por grupo de 64) o a16 (bf16) |
| Idiomas soportados | No disponibles (las pruebas de calidad incluyen en, ru, code, agent, math) |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | Packs `.phx` (30 × 404,8 MB = 12,14 GB) + runtime MLX/Metal compilado; el modelo base se distribuye en mxfp4 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it, un transformer MoE con 30 capas de mezcla de expertos, 128 expertos por capa y 4B parámetros activos por token sobre un total de 26B. La atención, los embeddings y el router se mantienen sin cambios respecto a `mlx-community/gemma-4-26b-a4b-it-mxfp4`. La modificación de esta ficha afecta únicamente a los pesos de los expertos, que se recuantizan con el formato gecko-4: un índice de codebook de 4 bits más una escala fp16 por cada 64 pesos, con retroalimentación de error estilo GPTQ sobre datos de calibración en formato de chat. El resultado son 30 packs `.phx` de 404,8 MB cada uno (12,14 GB totales).

El runtime implementa decodificación mediante un GEMV gather fusionado en Metal (gate/up + GeGLU, down + suma ponderada por router) que lee los packs directamente, y prefill mediante un GEMM agrupado fusionado en Metal 4 TensorOps con cuantización W8A8 (pesos int8 × activaciones int8, escalas por grupo de 64) o, alternativamente, activaciones bf16 con `PHI_PREFILL=a16`. El streaming de expertos desde el SSD mantiene unos 4,5 GB residentes en memoria, lo que permite ejecutar el modelo en 16 GB sin swapping. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF/DPO en el proceso de Google.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de etiquetas think (modo thinking desactivado por defecto en el servidor).
- Razonamiento y matemáticas: las pruebas de calidad incluyen secuencias de matemáticas y agentes.
- Generación de código: las pruebas de evaluación incluyen secuencias de código.
- Soporte multilingüe: las pruebas incluyen inglés y ruso; no hay lista oficial de idiomas disponible.
- Tool calling / function calling: el servidor `mlx_lm.server` expone compatibilidad con Gemma tool calls.
- API compatible con OpenAI: endpoint de chat completions con streaming, `/v1/models` reporta `gemma-4-26b-philattice` (o `gemma-4-26b-mxfp4` con `PHI_BACKEND=stock`), y acepta cualquier nombre de modelo solicitado.
- Ejecución local en Apple Silicon con streaming de expertos desde SSD.
- Una solicitud a la vez (sin batched inference en el servidor incluido).

## Casos de uso

- Asistente conversacional local en MacBook: el modelo puede mantener conversaciones multi-turno en un equipo de 16 GB gracias al streaming de expertos desde SSD (4,5 GB residentes), sin necesidad de GPU dedicada ni de conexión a la nube.
- Generación de código en estación de trabajo Apple: con soporte de tool calling y API compatible con OpenAI, se puede integrar en editores o scripts que consuman el endpoint local para autocompletado y generación de funciones.
- Prototipado de agentes: el soporte de tool calls y de razonamiento multi-paso permite construir agentes que consulten herramientas locales a través del servidor compatible con OpenAI, útil para pruebas de concepto sin coste de API.
- Procesamiento de documentos con contexto medio: con ventanas de 1k a 8k tokens y velocidades de prefill de 330–760 tok/s, es adecuado para resumir o extraer información de documentos de extensión moderada.
- Evaluación de técnicas de cuantización: el repositorio incluye datos de KL y acuerdos top-1 frente a bf16, lo que lo convierte en un banco de pruebas para investigadores que comparen formatos de cuantización en MoE sobre Apple Silicon.
- Servicio de inferencia personal sin conexión: al ejecutarse completamente en local con licencia Apache 2.0, puede desplegarse en entornos con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Educación e investigación: permite estudiar el comportamiento de un MoE de 26B en hardware de consumo, con métricas de latencia y throughput documentadas para contextos de 1k y 32k.

## Benchmarks y rendimiento

Calidad (12 secuencias de chat en en/ru/code/agent/math, 4063 tokens de respuesta, frente a referencia bf16 por capas):

| Variante | KL vs bf16 (media) | Acuerdo top-1 |
|---|---|---|
| mxfp4 estándar | 0,04045 | 96,04% |
| gecko-4, prefill W8A8 (por defecto) | 0,02442 | 96,26% |
| gecko-4, prefill a16 | 0,02473 | 96,36% |

Velocidad (MacBook Air M5, 16 GB, sin ventilador, corriendo con corriente; chunks de prefill de 4096 tokens, greedy):

| Variante | Prefill 1k (tok/s) | Decode 1k (tok/s) | Prefill 32k (tok/s) | Decode 32k (tok/s) |
|---|---|---|---|---|
| mxfp4 estándar | 375 / 429 | 16,8 / 17,1 | 423 | 10,47 |
| gecko-4 W8A8 | 365 / 489 | 22,9 / 23,2 | 385 | 10,44 |

Servidor (chunks de 2048 tokens): prompt de 927 tokens a 330 tok/s de prefill (TTFT 2,8 s) y 22,5 tok/s de decode; prompt de 8149 tokens a 697 tok/s de prefill (TTFT 11,7 s) y 20,4 tok/s de decode. En contexto de 32k no hay ganancia de decode porque la atención sobre la caché KV domina con 75–82 ms/token. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 16 GB de memoria unificada en Apple Silicon; el runtime mantiene unos 4,5 GB residentes y hace streaming del resto desde SSD.
- Almacenamiento: aproximadamente 27 GB de disco (12,1 GB de packs + unos 14 GB del modelo base).
- GPU recomendadas: Apple Silicon con Metal 4 TensorOps; desarrollado y probado solo en M5, chips anteriores no verificados. No aplica a GPU NVIDIA/AMD.
- ¿Cabe en GPU de consumo? Solo en Macs con Apple Silicon de 16 GB o más; no está pensado para GPUs de consumo tradicionales.
- Opciones de despliegue: runtime propio con `serve.py` sobre `mlx_lm.server` (API compatible con OpenAI), con scripts `run_server.sh` y `stop_server.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 22,9–23,2 tok/s a 1k y 10,44–10,55 tok/s a 32k; prefill de 365–489 tok/s a 1k y 385–392 tok/s a 32k; TTFT de 1,76–2,8 s para prompts de ~900 tokens y de 10,25–11,7 s para ~8000 tokens.
- Software: macOS 27, Python 3.12, `mlx==0.32.5`, `mlx-lm==0.32.2` (el binario está compilado contra estas versiones exactas).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Philattice gecko-4 (esta ficha) | 26B | 4B | No disponible (probado hasta 32k) | Apache 2.0 | Hugging Face, solo macOS/Apple Silicon |
| Gemma 4 26B-A4B-it (modelo base de Google) | 26B | 4B | No disponible | Licencia Gemma 4 | Hugging Face |
| mlx-community/gemma-4-26b-a4b-it-mxfp4 | 26B | 4B | No disponible | Apache 2.0 (según repo) | Hugging Face, MLX |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto con alternativas de la misma categoría; la comparación disponible se limita a las métricas de calidad y velocidad frente a mxfp4 dentro del propio repositorio.

## Limitaciones y advertencias

- Plataforma extremadamente restringida: solo Apple Silicon con Metal 4 TensorOps, probado únicamente en M5 y macOS 27; chips anteriores no verificados.
- Dependencia de versiones exactas de software (`mlx==0.32.5`, `mlx-lm==0.32.2`, Python 3.12); el binario está compilado contra ellas.
- Una sola solicitud a la vez en el servidor incluido, sin batched inference.
- Sin ganancia de decode en contexto de 32k: la atención sobre la caché KV domina con 75–82 ms/token, y el prefill a 32k es un 9% más lento que mxfp4 estándar.
- El kernel de decode es varias veces más lento cuando el argumento de pesos es una vista de un array mayor; el loader del repositorio siempre pasa arrays completos.
- La evaluación de calidad usó textos generados por el propio modelo mxfp4, lo que favorece a mxfp4; los tokens están correlacionados y el intervalo de confianza bootstrap (0,0217–0,0273) es solo indicativo.
- El acuerdo top-1 en ruso es inferior al de mxfp4 (95,0% frente a 96,6%), aunque su KL sea menor.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 en el repositorio, pero con enlace a la licencia de Gemma 4 de Google; conviene revisar las restricciones de uso comercial del modelo base antes de desplegarlo en producción.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento absoluto frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/ununununununununununununununununununun/gemma-4-26B-A4B-philattice-mac
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base cuantizado mxfp4: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-mxfp4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Resultados de evaluación y benchmark: carpeta `results/` del repositorio (kl_compiled_results.json, e2e_compiled_vs_source.json, server_test_clean_install.json, decode_chain_pool.json, compiled_vs_source.json)
- Licencia de binarios: `BINARIES_LICENSE.txt` en el repositorio
