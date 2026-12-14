# Xylolabs/Qwen3-1.7B-QC

## Resumen

Qwen3-1.7B-QC es una compilación precompilada de Qwen3-1.7B (Qwen/Qwen3-1.7B, commit `70d244cc86cc`) para acelerar la inferencia en la NPU Hexagon HTP v68 de Qualcomm. El paquete lo publica Xylolabs y contiene context binaries QNN listos para ejecutar con ONNX Runtime QNN, junto con un runner en Python puro (NumPy + tokenizers + onnxruntime-qnn). No es un modelo nuevo: es una cuantización y compilación específica para hardware de borde.

La arquitectura subyacente es un transformer Qwen3 de 28 capas con GQA (16 cabezas de consulta, 8 de clave/valor) y QK-Norm, con 1.700 millones de parámetros. Los shards del transformer y la LM head se ejecutan al 100 % en Hexagon HTP v68 sin fallback a CPU (`session.disable_cpu_ep_fallback=1`), lo que permite desplegar el modelo en placas Qualcomm con NPU integrada (por ejemplo, QCS6490 DragonWing) sin depender de la CPU.

Su relevancia actual está en la inferencia local en dispositivos de borde: demuestra que un modelo de 1.7B puede ejecutarse íntegramente en NPU con cuantización W4A16 y caches KV en UINT8, con throughput medido en silicio real y paridad razonable frente a PyTorch BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con GQA (16 query heads / 8 KV heads), QK-Norm, 28 capas |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens en la configuración medida (`ctx_len=1024`); contexto nativo de Qwen3-1.7B no indicado en la ficha |
| Tipos de cuantizacion | QuaRot + W4A16 (INT4 per-channel; down_proj de capas 2 y 21-27 en W8), KV cache UINT8, LM head W8A16 per-channel |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | Context binaries QNN precompilados para Hexagon HTP v68 (`shard*_ar*_htpv68_ctx.*`), LM head W8A16 QNN, embeddings en `embed_tokens.fp16.npy`, tablas RoPE en `rope_tables.npz` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de 28 capas con atención de grupos de consulta (GQA) de 16 cabezas de consulta y 8 de clave/valor, con QK-Norm. Esta publicación no ha reentrenado el modelo: aplica una pipeline de cuantización y compilación para la NPU Hexagon HTP v68.

La cuantización combina una rotación ortogonal de Hadamard para suprimir valores atípicos en el residual, plegado AWQ en las proyecciones lineales y GPTQ per-channel INT4 ponderado por Hessian. Las capas `down_proj` con valores atípicos (capa 2 y capas 21-27) se mantienen en INT8 per-channel. Las caches KV usan E/S nativas UINT8 y la LM head usa W8A16 per-channel. El modelo se reparte en 4 shards HTP v68 y se compilan dos variantes de contexto: `AR=1` (decodificación) y `AR=64` (prefill), con un intercambio de shards prefill-a-decode de 941 ms.

No se indica en la ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos pertenecen a la model card de Qwen/Qwen3-1.7B y no se reproducen aquí.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés, chino, coreano y japonés.
- Razonamiento y matemáticas básicas (se reporta paridad frente a PyTorch BF16 en una prueba de matemáticas con coseno 0.9116).
- Ejecución íntegra en NPU Hexagon HTP v68 con ONNX Runtime QNN, sin fallback a CPU.
- Prefill y decode separados por shards (`AR=64` y `AR=1`) con conmutación en caliente.
- Runner autocontenido en Python puro (`run_qnn_llm.py`) con modo interactivo y modo benchmark (`--bench`).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en placas Qualcomm con NPU: desplegar Qwen3-1.7B en dispositivos QCS6490 o similares usando los context binaries ya compilados, evitando compilar el modelo en el dispositivo y reduciendo el tiempo de puesta en marcha (carga medida de 4,09 s).
- Asistentes conversacionales en el borde con presupuesto de memoria ajustado: el paquete ocupa 2,5 GB en disco y el host RSS medido es de 210 MB, adecuado para dispositivos con 12 GB de RAM compartida.
- Pruebas de paridad y validación de cuantización: usar el runner y los digests SHA-256 del MANIFEST para verificar que la salida cuantizada coincide con la referencia BF16 en top-1 (3/3 en las pruebas publicadas).
- Benchmarking de NPU en pipelines de CI: el modo `--bench` mide pp128 y tg32 de forma reproducible, útil para comparar placas o versiones de runtime QNN.
- Prototipado de aplicaciones multilingües en inglés, chino, coreano y japonés sobre hardware de borde, con contexto de 1024 tokens.
- Evaluación de estrategias de cuantización (QuaRot + AWQ + GPTQ + KV UINT8) como referencia para otros modelos que se quieran portar a Hexagon HTP v68.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`), modo QNN `burst`, `ctx_len=1024`, sin fallback a CPU:

| Metrica | Valor |
|---|---|
| Huella de context binary | 1.076,3 MB (`AR=1` + head) / 769,0 MB (`AR=64`) |
| Tiempo de carga del modelo | 4,09 s (intercambio de shard prefill-a-decode: 941 ms) |
| Prefill (`pp128`) | 186,50 tokens/s (686,3 ms); 2,86x frente a 4 x Cortex-A78 CPU (65,22 tokens/s) |
| Decode (`tg32`) | 6,99 tokens/s (143,12 ms por token) |
| Host RSS / temperatura pico | 210 MB / 57,7 °C |
| Paridad vs PyTorch BF16 | 3/3 coincidencia exacta top-1 (coseno 0,9326 EN; 0,9116 math; 0,9653 KO) |

Salidas en silicio real reportadas: `The capital of France is Paris.` y `대한민국의 수도는 서울입니다.`

No hay comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 obligatoria; el paquete está compilado específicamente para ese objetivo (`htp-v68`, `qnn`).
- Placa Linux Qualcomm con `/dev/fastrpc-cdsp` habilitado; el ejemplo medido es QCS6490 DragonWing con 12 GB de RAM.
- Memoria: context binaries de 1.076,3 MB (`AR=1`) y 769,0 MB (`AR=64`); host RSS medido de 210 MB.
- Dependencias de software: `onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`, `numpy`, `tokenizers`, `huggingface-hub`.
- No cabe en GPU consumer ni en CPU convencional como destino principal: el paquete está pensado para la NPU Hexagon. El rendimiento en CPU se cita solo como línea base (65,22 tokens/s de prefill en 4 x Cortex-A78).
- No se indican opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI; el único runtime soportado en la ficha es ONNX Runtime QNN con el runner `run_qnn_llm.py`.
- Throughput estimado: 186,50 tokens/s en prefill y 6,99 tokens/s en decode según las mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-QC (esta ficha) | 1,7B | 1024 en la configuración medida | QNN context binaries para Hexagon HTP v68 | Apache 2.0 | Hugging Face (Xylolabs/Qwen3-1.7B-QC) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No indicado en esta ficha | safetensors, PyTorch | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-1.7B (GGUF, AWQ, etc.) | 1,7B | Depende del runtime | GGUF / AWQ / GPTQ | Apache 2.0 (heredada) | No verificado en esta búsqueda |

La comparativa se limita al modelo base y a la categoría de cuantizaciones; no se dispone de datos de rendimiento de terceros en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en Hexagon HTP v68 con ONNX Runtime QNN; no es portable a GPU, CPU ni otras NPU sin recompilar.
- Contexto limitado a 1024 tokens en la configuración medida; no se garantiza el contexto nativo de Qwen3-1.7B en este paquete.
- La cuantización W4A16 introduce degradación: la paridad con BF16 es de coseno 0,91-0,96, no exacta salvo en los 3 casos top-1 reportados.
- Idiomas soportados limitados a en, zh, ko y ja; no se declara español.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento; no asumir esas capacidades en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-14) sin validación comunitaria amplia.
- Licencia Apache 2.0 heredada de Qwen/Qwen3-1.7B; revisar el NOTICE para atribuciones.
- Los benchmarks provienen de una única placa y una única configuración de runtime; no hay datos de latencia en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Benchmarks del paquete: BENCHMARKS.md (referenciado en la model card del repositorio)
- Manifest: MANIFEST (referenciado en la model card del repositorio)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
