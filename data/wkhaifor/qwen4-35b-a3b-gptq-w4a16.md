# wkhaifor/Qwen4-35B-A3B-GPTQ-W4A16

## Resumen

Qwen4-35B-A3B-GPTQ-W4A16 es una cuantización comunitaria en GPTQ del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4. La publica el usuario wkhaifor bajo licencia Apache 2.0 y está orientada a inferencia de texto con vLLM sobre pesos en formato Safetensors combinados con compressed-tensors. El problema que resuelve es reducir la huella de almacenamiento del modelo original: los 33 shards en BF16 del modelo base (113,65 GB) pasan a 8 ficheros que suman 65.844.882.488 bytes (aproximadamente 61,32 GiB), una reducción del 42,06 %.

La cuantización no es uniforme: solo tres proyecciones de cada experto enrutado se cuantizan a INT4 (W4A16, activaciones en BF16), mientras que la tabla de embeddings n-gram PLE se mantiene en BF16 y ocupa unos 40,96 GB dentro del primer shard. Por eso un release "4 bits" pesa 65,84 GB. El repositorio es autocontenido: incluye la tabla PLE y `model_mtp.safetensors` para decodificación especulativa con multi-token prediction (MTP), sin necesidad de descargar el modelo base ni ficheros GGUF aparte.

Es relevante ahora porque el modelo base se distribuye con una arquitectura `Qwen4MoeForConditionalGeneration` y el autor documenta una puesta en producción completa con vLLM prerelease, validación SHA-256, verificación capa por capa de los 10.240 expertos empaquetados y mediciones reales de rendimiento en una RTX PRO 6000 Blackwell de 96 GB (48,88 tokens/s en un solo stream y 747,29 tokens/s con 32 peticiones concurrentes en modo MTP `nvfp4-3`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer; clase `Qwen4MoeForConditionalGeneration`; incluye módulo MTP para decodificación especulativa |
| Parametros totales | No disponible de forma verificada; el recuento de parámetros del repo está sin verificar (el nombre del modelo sugiere ~35B totales y ~3B activos, no confirmado en la model card) |
| Parametros activos | No disponible de forma verificada (el identificador "A3B" sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16 (pesos INT4 en tres proyecciones por experto enrutado, activaciones BF16) empaquetado con compressed-tensors (`pack-quantized`); tabla PLE en BF16; draft MTP en BF16 o NVFP4 según modo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors + compressed-tensors (7 shards numerados + `model_mtp.safetensors`, índice de pesos y configuración) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 10.240 expertos enrutados repartidos en las capas, según la verificación capa por capa descrita en la model card. La cuantización GPTQ actúa únicamente sobre tres proyecciones de cada experto enrutado, con activaciones en BF16 (W4A16), mientras que la tabla de embeddings n-gram PLE —usada para predicción basada en n-gramas— permanece en BF16 (aproximadamente 40,96 GB). El repositorio incluye `model_mtp.safetensors` para multi-token prediction, que permite decodificación especulativa con un head draft configurable (BF16 o NVFP4) mediante `--speculative-config` en vLLM.

El proceso de cuantización es comunitario y se documenta con detalle: calibración incluyendo todos los expertos enrutados y verificación de los pesos empaquetados de los 10.240 expertos después de la exportación. No se indica en la información disponible si el modelo base fue entrenado con RLHF o DPO, cuántos tokens de entrenamiento se usaron ni la composición del dataset.

## Capacidades

- Generación de texto con arquitectura MoE y activación dispersa de expertos.
- Decodificación especulativa mediante multi-token prediction (MTP), con modos `off`, `bf16-2`, `bf16-3` y `nvfp4-3` (dos o tres tokens draft y head de salida en BF16 o NVFP4).
- Uso previsto en servidores de inferencia compatibles con `compressed-tensors` y `pack-quantized` (vLLM documentado con prerelease 0.36.0rc1).
- Predicción con tabla PLE (n-gram embeddings) en BF16.
- Soporte de speculative decoding validado en el release ("Both standard and speculative decoding were tested").
- Capacidad de chat de texto validada en el entorno de pruebas ("Text chat tested").
- Tool calling, function calling, agentes, capacidades multilingües concretas, visión, audio o modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de servidor de chat en vLLM: el repositorio incluye configuración e instrucciones para arrancar `vllm serve` con `--tokenizer-mode hf` y tokenizador compatible; adecuado cuando se necesita un MoE grande en GPUs de 96 GB sin descargar el modelo base BF16 (113,65 GB).
- Servicio de inferencia con decodificación especulativa: activando MTP con `nvfp4-3` en Blackwell o `bf16-2`/`bf16-3` en otras GPUs, el modelo acelera la generación secuencial de dos a tres veces en términos de tokens por paso; útil para aplicaciones interactivas con latencia sensible.
- Atención al cliente o asistentes multi-turno: el modelo de chat con pesos cuantizados permite servir conversaciones concurrentes (el autor reporta 747,29 tokens/s agregados con 32 peticiones) en una única GPU.
- Evaluación de cuantizaciones para investigadores: el release documenta el método (calibración con todos los expertos enrutados, verificación capa por capa) y ofrece modos comparables con diferentes heads MTP, útil para medir el impacto de INT4 vs BF16 en calidad de chat.
- Integración en pipelines de texto en lote: la reducción del 42,06 % de tamaño de los pesos habilita despliegues con menos VRAM o más espacio para KV cache y mayor longitud de contexto.
- Pruebas de compatibilidad de runtimes: el modo `off` (sin MTP) sirve de baseline para comprobar que el backend (vLLM/compressed-tensors) carga correctamente el modelo antes de activar capacidades especulativas.
- Docencia y replicación: el autor publica claves SHA-256 (`SHA256SUMS`), índice de pesos y scripts de arranque, lo que facilita reproducir y auditar el despliegue en investigación.

## Benchmarks y rendimiento

Tabla de rendimiento medida por el autor en una única NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB:

| Modo MTP | Tokens/s en un stream | Tokens/s agregados (32 concurrentes) | Head de salida | Notas |
|---|---:|---:|---|---|
| `nvfp4-3` (G3) | 48,88 | 747,29 | NVFP4 | Recomendado en Blackwell, requiere kernels compatibles |
| `bf16-2` (G1) | No disponible | No disponible | BF16 | Alternativa sin kernels NVFP4 |
| `bf16-3` (G2) | No disponible | No disponible | BF16 | Alternativa |
| `off` | No disponible | No disponible | Deshabilitado | Baseline y comprobaciones de compatibilidad |

Métricas académicas (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección "accuracy on matched questions" sin cifras en el extracto disponible.

## Requisitos de hardware

- VRAM mínima: no medida según la model card ("The minimum VRAM requirement has not been measured"). Tamaño de los pesos: 8 ficheros que suman 65.844.882.488 bytes (≈61,32 GiB); la memoria de ejecución depende además de la longitud de contexto, concurrencia, KV cache y backend.
- GPU validada: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB (drivers 590.44.01, con librerías de compatibilidad CUDA 13.2). Otras GPUs, drivers y versiones de vLLM no se han probado.
- ¿Cabe en consumer GPU? No hay datos; con ~61 GiB de pesos más KV cache, no es esperable que quepa en GPUs de 24 GB como la RTX 4090 en el formato empaquetado incluido (no se han publicado versiones GGUF de este release).
- Backend documentado: vLLM 0.36.0rc1.dev419+ge57cd7a03 (prerelease), con PyTorch 2.14.0, Transformers 5.27.1, compressed-tensors 0.20.1 y tiktoken 0.14.0; entorno probado Ubuntu 22.04 x86_64 y Python 3.12.
- Carga: vLLM debe detectar `pack-quantized` desde `config.json`; no forzar `--quantization gptq` (formato legacy).
- Tokenizador: debe usarse `--tokenizer tokenizer-compat/ --tokenizer-mode hf`; se conservan el nombre y las rutas del índice de pesos.
- Modos de decodificación especulativa: `off`, `bf16-2`, `bf16-3` y `nvfp4-3`, con un servidor por GPU a la vez.
- Latencia y throughput: medidos en el entorno de prueba; ver la tabla de la sección anterior.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 33 safetensors BF16 | 113,65 GB | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| wkhaifor/Qwen4-35B-A3B-GPTQ-W4A16 (este) | 8 safetensors + compressed-tensors, GPTQ W4A16 | 65.844.882.488 bytes (≈61,32 GiB) | No disponible | Apache 2.0 | 48,88 tok/s en un stream; 747,29 tok/s con 32 concurrentes (RTX PRO 6000 96 GB) |
| Otras cuantizaciones GPTQ de Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Versiones GGUF del modelo base | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización es comunitaria y no oficial; la propia model card advierte de que el modelo base se distribuye desde ModelScope y de que este release es de la comunidad.
- El tamaño de 65,84 GB puede sorprender para un modelo "4 bits": la tabla PLE en BF16 ocupa unos 40,96 GB dentro del primer shard y no se cuantiza.
- No está medida la VRAM mínima ni el comportamiento en GPUs distintas de la RTX PRO 6000 Blackwell 96 GB.
- El entorno documentado usa vLLM prerelease (0.36.0rc1.dev419+ge57cd7a03); otras versiones de vLLM, drivers CUDA o GPUs pueden fallar (por ejemplo, errores de versión PTX).
- El modo `nvfp4-3` requiere kernels NVFP4 compatibles; si no están disponibles, hay que usar `bf16-2` o `bf16-3`, con rendimiento no documentado.
- Si se hereda la configuración INT4 del backbone para el módulo MTP puede aparecer un error de `w2_weight` al cargar `mtp.layers.40.mlp.experts`; el launcher del autor genera una configuración draft separada.
- No forzar `--quantization gptq` en vLLM; usar `pack-quantized` detectado desde `config.json`.
- Debe conservarse la carpeta `tokenizer-compat/` completa y las rutas exactas del índice de pesos; el índice incluye MTP.
- Riesgo de alucinación y sesgos: no hay información disponible en la model card.
- Idiomas soportados, longitud de contexto y cifras de calidad tras cuantizar (accuracy) no están disponibles en el extracto de la model card; la sección de "accuracy on matched questions" aparece referenciada pero sin datos.
- Licencia Apache 2.0 para este release; las condiciones del modelo base pueden variar y no se detallan en la información disponible.
- Descargas y likes del repo: 0 en el momento de la consulta; creado y actualizado el 2026-12-26.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-GPTQ-W4A16
- Modelo base (ModelScope): https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B
- Índice de pesos: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-GPTQ-W4A16/blob/main/model.safetensors.index.json
- README en chino: https://huggingface.co/wkhaifor/Qwen4-35B-A3B-GPTQ-W4A16/blob/main/README_zh.md
- Wheel de vLLM probado (build e57cd7a03): https://wheels.vllm.ai/e57cd7a03415ef27e5d8728ee89682550d66e970/vllm-0.36.0rc1.dev419%2Bge57cd7a03-cp311-abi3-manylinux_2_28_x86_64.whl
- Repositorio vLLM (commit e57cd7a03): https://github.com/vllm-project/vllm/tree/e57cd7a03415ef27e5d8728ee89682550d66e970
