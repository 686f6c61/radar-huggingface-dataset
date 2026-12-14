# Xylolabs/Llama-3.2-1B-Instruct-QC

## Resumen

Llama-3.2-1B-Instruct-QC es una distribucion precompilada y cuantizada de meta-llama/Llama-3.2-1B-Instruct, empaquetada por Xylolabs para ejecutarse integramente en la NPU Hexagon HTP v68 de Qualcomm mediante ONNX Runtime QNN. No es un modelo nuevo: es el mismo decoder de 16 capas con GQA (32 cabezas de consulta, 8 de clave/valor, head_dim 64, hidden_size 2048, RoPE escalado de Llama 3) del modelo base, pero con los pesos transformados a formatos que el acelerador Hexagon puede ejecutar sin intervencion de la CPU.

La relevancia de esta ficha radica en su enfoque: lleva un LLM conversacional de 1.000 millones de parametros a hardware edge con NPU dedicada (QCS6490 DragonWing), logrando 14,52 tokens por segundo en decodificacion y 294,65 tokens por segundo en prefill con una huella de contexto de 764,1 MB en modo AR=1 y 504,8 MB en AR=64. El modelo se distribuye en shards de contexto QNN precompilados, no en safetensors ni GGUF, lo que condiciona por completo su despliegue.

La cuantizacion combina rotacion ortogonal Hadamard offline (QuaRot) para suprimir valores atipicos del residual stream, W4A16 por canal en la mayoria de proyecciones del decoder, W8A16 por canal en la capa 1 del down_proj y en el lm_head (vocab=128.256), y cache KV en UINT8 alineado. La licencia es Llama 3.2 Community License, con las obligaciones de atribucion y politica de uso que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Llama 3.2, 16 capas, GQA (32 query heads, 8 KV heads, head_dim 64, hidden_size 2048), RoPE escalado Llama-3 |
| Parametros totales | 1.000 millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en la configuracion medida (ctx_len=1024); no se especifica el maximo soportado en la model card |
| Tipos de cuantizacion | QuaRot + W4A16 + L1-W8 + UINT8 KV + W8 head (per-channel) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | Shards de contexto QNN precompilados para Hexagon HTP v68 (`shard*_ar*_htpv68_ctx.*`), lm_head W8A16 QNN, embeddings en `embed_tokens.fp16.npy` (FP16, memory-mapped), tablas RoPE en `rope_tables.npz` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama-3.2-1B-Instruct: un decoder transformer de 16 capas con atencion de consultas agrupadas (GQA), 32 cabezas de consulta y 8 de clave/valor con dimension de cabeza 64, hidden_size 2048 y RoPE escalado de Llama 3. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) corresponden al modelo base de Meta y no se detallan en la model card de esta distribucion; no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta version es el pipeline de cuantizacion y compilacion: rotacion ortogonal Hadamard offline (QuaRot) aplicada sobre el residual stream para suprimir valores atipicos, cuantizacion per-channel W4A16 en todas las proyecciones del decoder salvo la capa 1 del down_proj, que usa W8A16, lm_head en W8A16 con vocabulario de 128.256 tokens y cache KV en UINT8 alineado. Los shards AR=1 (decodificacion) y AR=64 (prefill) se compilan para Hexagon HTP v68 y permanecen residentes simultaneamente (`lazy_prefill=False`, cero intercambio de shards). La ejecucion se hace con ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) con `session.disable_cpu_ep_fallback=1`, es decir, sin fallback a CPU.

## Capacidades

- Generacion de texto conversacional en modo instruct, con soporte de plantilla de chat del modelo base.
- Razonamiento y matematicas basicas: la model card reporta coincidencia top-1 frente a PyTorch BF16 en un prompt de matematicas (0,9707) y salidas exactas en ingles y matematicas sobre silicio real.
- Generacion de codigo: capacidad heredada del modelo base Llama-3.2-1B-Instruct; no se documentan benchmarks especificos de codigo en esta distribucion.
- Soporte multilingue en 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion integra en NPU Hexagon HTP v68 sin fallback a CPU, con prefill y decodificacion acelerados.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional embebido en dispositivos edge con NPU Qualcomm: el modelo corre integramente en Hexagon HTP v68 con 228 MB de RSS en host, adecuado para dispositivos con 12 GB de RAM como el Radxa Dragon Q6A.
- Clasificacion y enrutado de consultas en el dispositivo: con 14,52 tokens/s en decodificacion y 294,65 tokens/s en prefill, es viable para tareas de respuesta corta y baja latencia sin depender de la nube.
- Generacion de texto en ingles, espanol, frances, aleman, italiano, portugues, hindi y tailandes para aplicaciones locales de accesibilidad o traduccion asistida.
- Prototipado de pipelines de IA en el borde: el runner `run_qnn_llm.py` (NumPy + tokenizers + ONNX Runtime QNN) permite validar cargas y latencias antes de integrar en una aplicacion mayor.
- Evaluacion de cuantizacion QuaRot + W4A16 en hardware real: la model card reporta paridad 3/3 frente a PyTorch BF16 en top-1, util para estudios de compresion de LLM en NPU.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente con pesos precompilados y sin dependencias de red, encaja en escenarios industriales o de campo.
- Benchmarking comparativo entre NPUs: el repositorio `npu-benchmarks` de Xylolabs permite contrastar throughput y latencia con otras plataformas.

## Benchmarks y rendimiento

Mediciones reportadas en la model card sobre QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`), modo QNN `burst`, sin fallback a CPU, `ctx_len=1024`, fecha 2026-12-14:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 + L1-W8 + UINT8 KV + W8 head |
| Huella del contexto binario | 764,1 MB (AR=1 + lm_head) / 504,8 MB (AR=64) |
| Tiempo de carga | 1,66 s (todos los shards residentes, 0 ms de swap) |
| Prefill (pp128) | 294,65 tokens/s (434,4 ms) |
| Decodificacion (tg32) | 14,52 tokens/s (68,85 ms por token) |
| RSS en host / temperatura pico | 228 MB / 47,3 °C |
| Paridad vs PyTorch BF16 | 3/3 coincidencia top-1 en CPU QDQ (0,9341 EN / 0,9707 math / 0,9601 KO); salidas exactas en EN y math sobre silicio real |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: Qualcomm Hexagon HTP v68 (plataforma QCS6490 DragonWing, p. ej. Radxa Dragon Q6A). No es ejecutable en GPU ni CPU convencionales con este paquete.
- Memoria: 12 GB de RAM en la plataforma de referencia; huella de host de 228 MB y 764,1 MB de contexto binario en AR=1 (504,8 MB en AR=64).
- Almacenamiento: repositorio de 1,8 GB.
- Sistema: Linux Qualcomm con `/dev/fastrpc-cdsp` habilitado; kernel de referencia `6.18.2-3-qcom` en Radxa OS R2.
- Software: `onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`, `numpy`, `tokenizers`, `huggingface-hub`.
- No cabe en GPU consumer (RTX 4090, etc.) con este formato: los shards QNN son especificos de Hexagon HTP v68.
- Opciones de despliegue: runner `run_qnn_llm.py` incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput medidos: 434,4 ms por prefill de 128 tokens y 68,85 ms por token en decodificacion (14,52 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-QC (este) | 1.000 M | 1024 medidos (no se especifica maximo) | Shards QNN Hexagon HTP v68, ONNX Runtime QNN | llama3.2 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| meta-llama/Llama-3.2-1B-Instruct | 1.000 M | 128.000 tokens (segun model card de Meta; no verificado en esta informacion) | Safetensors, PyTorch | llama3.2 | Hugging Face, modelo base oficial |
| Llama-3.2-1B-Instruct en GGUF (p. ej. cuantizaciones Q4_K_M) | 1.000 M | Depende del runtime (llama.cpp) | GGUF | llama3.2 | Amplia disponibilidad en Hugging Face |

La comparativa con otras distribuciones cuantizadas para NPU Qualcomm no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware Qualcomm Hexagon HTP v68: no es portable a GPU, CPU ni otras NPUs sin recompilar.
- Contexto medido de 1024 tokens; no se especifica en la model card el maximo soportado, por lo que no debe asumirse la ventana de 128.000 tokens del modelo base.
- Cuantizacion agresiva (W4A16 en la mayoria de proyecciones): puede degradar tareas de razonamiento complejo o generacion de codigo frente al modelo base en BF16; solo se reporta paridad en 3 prompts.
- Riesgo de alucinacion propio de un modelo de 1.000 millones de parametros, agravado por la cuantizacion.
- Sesgos conocidos del modelo base Llama-3.2-1B-Instruct no documentados en esta distribucion.
- Licencia Llama 3.2 Community License: restricciones de uso comercial, obligacion de atribucion ("Built with Llama") y cumplimiento de la politica de uso aceptable; revisar `LICENSE.txt` y `USE_POLICY.md`.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- El runner es un script Python de referencia (`run_qnn_llm.py`), no una integracion de servidor lista para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QC
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Repositorio de benchmarks entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del modelo (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Manifest de integridad (referenciado en la model card): MANIFEST dentro del repositorio de Hugging Face
