# Xylolabs/MiniCPM5-2B-QC

## Resumen

MiniCPM5-2B-QC es una version cuantizada y precompilada de openbmb/MiniCPM5-2B, empaquetada por Xylolabs para ejecutarse integramente en la NPU Hexagon HTP v68 de Qualcomm. El paquete incluye binarios de contexto QNN precompilados (shards) y un runner en Python puro basado en ONNX Runtime QNN, de modo que tanto las capas del transformer como la LM head se ejecutan al 100 % en la NPU, sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).

El modelo base es un transformer de 42 capas con atencion GQA (16 cabezas de consulta y 2 de clave/valor, `head_dim=128`) de aproximadamente 2.000 millones de parametros. La cuantizacion combina rotacion ortogonal de Hadamard (QuaRot), plegado AWQ y GPTQ per-channel INT4 (W4A16), con capas `down_proj` de los niveles 7, 40 y 41 en INT8, caches KV en UINT8 y LM head en W8A16. El resultado ocupa 1.288,2 MB (AR=1) o 1.025,2 MB (AR=64) y esta pensado para despliegues en el borde (edge) sobre hardware Qualcomm con NPU Hexagon.

Es relevante porque demuestra inferencia LLM completamente offloaded a NPU en placas de bajo consumo como la Radxa Dragon Q6A (QCS6490), con metricas medidas en silicio real: 287 tokens/s en prefill (pp128) y 10,54 tokens/s en decode (tg32), con 181 MB de RSS en host y 58,3 °C de temperatura pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQA de 42 capas (16 query heads / 2 KV heads, head_dim=128) |
| Parametros totales | Aproximadamente 2B (modelo base MiniCPM5-2B; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens en las mediciones publicadas (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | QuaRot + W4A16 (INT4 per-channel GPTQ), W8 en down_proj de capas 7/40/41, KV cache UINT8, LM head W8A16 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68, embeddings FP16 en `.npy`, tablas RoPE en `.npz`, `tokenizer.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 42 capas con atencion de consulta agrupada (GQA) que reduce el numero de cabezas KV (2 frente a 16 de consulta) para disminuir el coste de memoria de la cache KV. La version QC no reentrena el modelo: aplica una cadena de compresion post-entrenamiento que combina rotacion ortogonal de Hadamard para suprimir valores atipicos en el residual, plegado AWQ con GPTQ ponderado por Hessian para las proyecciones lineales en INT4 per-channel, y mantiene en INT8 las capas `down_proj` de los niveles 7, 40 y 41 por su sensibilidad. La cache KV usa E/S nativas en UINT8 y la LM head se cuantiza a W8A16 per-channel.

La compilacion se reparte en 4 shards para HTP v68, con dos variantes de contexto: `AR=1` para decode y `AR=64` para prefill. El paquete incluye un runner autocontenido (`run_qnn_llm.py`) que usa NumPy, `tokenizers` y ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, chino y coreano.
- Razonamiento basico y respuestas factuales (verificado en silicio: "Paris.", "391", "대한민국의 수도는 서울입니다.").
- Aritmetica y matematicas basicas (paridad coseno 0,9350 frente a PyTorch BF16 en la prueba de math).
- Ejecucion 100 % en NPU Hexagon HTP v68 sin fallback a CPU.
- Inferencia en dos modos de contexto: decode (`AR=1`) y prefill (`AR=64`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos Qualcomm: el modelo corre integramente en la NPU Hexagon HTP v68 con 181 MB de RSS en host, lo que permite integrar un chatbot en placas embebidas como la Radxa Dragon Q6A sin depender de la nube.
- Clasificacion y resumen de texto en el borde: con 287 tokens/s de prefill (pp128), es adecuado para procesar documentos cortos o tickets en dispositivos con conectividad intermitente.
- Traduccion y atencion multilingue en ingles, chino y coreano: los tres idiomas estan soportados y verificados con paridad coseno de 0,9516 (EN), 0,9350 (math) y 0,9886 (KO) frente a PyTorch BF16.
- Prototipado de pipelines LLM sobre NPU: el runner `run_qnn_llm.py` y el manifiesto SHA-256 facilitan la validacion reproducible en CI sobre hardware Qualcomm antes de portar a produccion.
- Inferencia de bajo consumo termico: con 58,3 °C de temperatura pico y 10,54 tokens/s en decode, encaja en dispositivos sin ventilacion activa.
- Evaluacion comparativa entre NPUs: el repositorio `npu-benchmarks` de Xylolabs permite contrastar este paquete con otras aceleradoras en las mismas condiciones de medicion.

## Benchmarks y rendimiento

Mediciones publicadas en QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM) en modo QNN `burst`, `ctx_len=1024`, sin fallback a CPU:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 (INT4 per-channel, capas 7/40/41 down_proj W8) + KV UINT8 + LM head W8A16 |
| Huella del contexto | 1.288,2 MB (AR=1 + head) / 1.025,2 MB (AR=64) |
| Tiempo de carga | 0,74 s (cambio de shard prefill-decode: 3.109 ms) |
| Prefill (pp128) | 287,00 tokens/s (446,0 ms); 9,64x frente a 4 x Cortex-A78 a 29,76 tokens/s |
| Decode (tg32) | 10,54 tokens/s (94,85 ms por token) |
| RSS en host / temperatura pico | 181 MB / 58,3 °C |
| Paridad frente a PyTorch BF16 | Coseno 0,9516 (EN), 0,9350 (math), 0,9886 (KO); 3/3 top-5 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 con `/dev/fastrpc-cdsp` habilitado (placa Linux Qualcomm, p. ej. Radxa Dragon Q6A con QCS6490).
- Huella de contexto QNN: 1.288,2 MB (AR=1) y 1.025,2 MB (AR=64); el repositorio completo ocupa 2,8 GB.
- RAM del dispositivo: 12 GB en la configuracion medida; RSS en host de 181 MB.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato: los binarios son especificos de HTP v68 y no son portables a CUDA.
- Opciones de despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) con el runner incluido; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos binarios.
- Latencia y throughput: 446,0 ms para prefill de 128 tokens y 94,85 ms por token en decode (10,54 tokens/s) en QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-QC (este) | ~2B | 1024 tokens medidos | Apache 2.0 | Hugging Face, ONNX Runtime QNN | Solo NPU Hexagon HTP v68; 10,54 tok/s decode en QCS6490 |
| openbmb/MiniCPM5-2B (base) | ~2B | No disponible | Apache 2.0 | Hugging Face | Pesos BF16/FP16 para GPU/CPU; sin cuantizacion NPU |
| Alternativas de ~2B en formato GGUF/ONNX | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables directos en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia fuerte de hardware: los binarios QNN estan compilados para Hexagon HTP v68; no son ejecutables en otras NPUs, GPU o CPU sin recompilacion.
- Contexto limitado a 1024 tokens en las mediciones publicadas; el contexto maximo del modelo base no esta documentado.
- Solo tres idiomas (en, zh, ko); no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion propio de un modelo de ~2B, agravado por la cuantizacion INT4 (paridad coseno de 0,93-0,98 frente a BF16, no identidad exacta).
- La cuantizacion W4A16 puede degradar tareas de razonamiento complejo y matematicas; la paridad mas baja se observa precisamente en math (0,9350).
- Licencia Apache 2.0 permite uso comercial, pero el paquete depende de ONNX Runtime QNN y de la cadena de herramientas de Qualcomm, cuyos terminos deben revisarse por separado.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no asumir estas capacidades en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QC
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Benchmarks del paquete: BENCHMARKS.md (dentro del repositorio)
- Manifiesto de ficheros: MANIFEST (dentro del repositorio)
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la cadena de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
