# Xylolabs/Llama-3.2-1B-Instruct-QCS6490

## Resumen

Llama-3.2-1B-Instruct-QCS6490 es una version precompilada y cuantizada de meta-llama/Llama-3.2-1B-Instruct (commit 9213176726f5) empaquetada por Xylolabs para ejecutarse integramente en el NPU Hexagon HTP v68 del SoC Qualcomm QCS6490. No es un modelo nuevo: es un despliegue de inferencia listo para produccion en hardware edge, con los shards del transformer y la LM head compilados como context binaries de QNN que se ejecutan con ONNX Runtime QNN sin ningun fallback a CPU.

El paquete incluye un runner en Python puro (`run_qnn_llm.py`) basado en NumPy, `tokenizers` y `onnxruntime-qnn`, junto con tablas RoPE analiticas en float64, embeddings en FP16 mapeados en memoria y un manifiesto con digests SHA-256. El modelo base es un decoder de 16 capas con GQA (32 cabezas de query, 8 de KV, head_dim 64, hidden_size 2048, RoPE escalado estilo Llama 3) y ventana de contexto de 128K tokens en su configuracion original; en este despliegue se ha medido con `ctx_len=1024`.

Su relevancia radica en que demuestra que un LLM de 1B parametros puede correr a 14,52 tokens/s en decodificacion y 294,65 tokens/s en prefill sobre un NPU de gama edge, con 228 MB de RSS en host y 47,3 °C de temperatura maxima, abriendo la puerta a asistentes conversacionales locales en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA, 16 capas, 32 query heads, 8 KV heads, head_dim 64, hidden_size 2048, RoPE escalado Llama 3 |
| Parametros totales | 1B (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; medido con `ctx_len=1024` en este despliegue |
| Tipos de cuantizacion | QuaRot (rotacion Hadamard ortogonal offline), W4A16 per-channel en proyecciones del decoder, W8A16 per-channel en `down_proj` de capa 1 y en `lm_head`, KV cache UINT8 alineada |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (segun la model card) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Context binaries QNN precompilados para Hexagon HTP v68 (`shard*_ar*_htpv68_ctx.*`, `lm_head_w8a16_htpv68_ctx.*`), embeddings `embed_tokens.fp16.npy`, tablas `rope_tables.npz`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-1B-Instruct de Meta, un transformer decoder de 16 capas con Grouped Query Attention (32 cabezas de query y 8 de KV, ratio 4:1), dimension de cabeza 64, hidden_size 2048 y RoPE escalado introducido en Llama 3. El entrenamiento original de Meta incluye instruccion tuning y RLHF, pero la model card de Xylolabs no detalla el dataset, el numero de tokens ni la composicion del corpus.

La innovacion tecnica de este paquete es el pipeline de cuantizacion y compilacion para NPU: se aplica una rotacion Hadamard ortogonal offline (QuaRot) para suprimir outliers del residual stream en las 16 capas, se cuantizan las proyecciones a W4A16 per-channel (salvo `down_proj` de la capa 1 y `lm_head`, que quedan en W8A16), y se generan dos conjuntos de shards QNN precompilados: `AR=1` para decodificacion autorregresiva y `AR=64` para prefill. Ambos residen simultaneamente en el QCS6490 con `lazy_prefill=False` y cero swap de shards. La ejecucion usa ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) con `session.disable_cpu_ep_fallback=1`, de modo que el 100 % de los shards del transformer y la LM head corren en el Hexagon HTP v68.

## Capacidades

- Generacion de texto conversacional en modo instruct, con soporte multi-turno.
- Razonamiento basico y resolucion de problemas de matematicas sencillos (la model card reporta paridad exacta en una prueba de math frente a PyTorch BF16).
- Generacion de codigo basica, heredada del modelo base Llama-3.2-1B-Instruct.
- Capacidades multilingues en 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion 100 % en NPU Hexagon HTP v68 sin fallback a CPU, lo que permite despliegue local en dispositivos edge.
- Runner autonomo en Python puro (`run_qnn_llm.py`) con modo interactivo (`--prompt`) y modo benchmark (`--bench`).
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivos edge: el modelo corre integramente en el NPU Hexagon HTP v68 de un QCS6490 con 228 MB de RSS en host, lo que permite integrar un chatbot en paneles industriales, kioscos o dispositivos IoT sin depender de la nube.
- Clasificacion y enrutado de consultas en el borde: con prefill a 294,65 tokens/s, se pueden procesar prompts cortos y decidir la accion siguiente en menos de medio segundo, adecuado para triaje de tickets o categorizacion de mensajes en gateways locales.
- Generacion de respuestas en aplicaciones de atencion al cliente embebidas: el modelo soporta conversaciones multi-turno en 8 idiomas, util para terminales de autoservicio en comercios o aeropuertos con requisitos de privacidad de datos.
- Prototipado de pipelines de inferencia en NPU: el paquete incluye runner, manifiesto y benchmarks, por lo que sirve como referencia reproducible para validar latencias y temperaturas antes de portar modelos mayores a QCS6490.
- Educacion y demos de IA en el borde: al ejecutarse sin GPU y con huella de memoria reducida (context binaries de 504,8 MB en AR=64 y 764,1 MB en AR=1), es viable en placas como la Radxa Dragon Q6A para talleres y pruebas de concepto.
- Automatizacion de tareas de texto en robotica movil o vehiculos: el bajo consumo termico (47,3 °C pico) y la ausencia de dependencia de CPU permiten ejecutar el modelo junto a otros procesos criticos del sistema en el mismo SoC.
- Evaluacion comparativa entre NPUs: el repositorio enlaza datos cross-NPU (`XylolabsInc/npu-benchmarks`), por lo que el modelo sirve como carga de referencia para medir rendimiento de distintos aceleradores edge.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`), en modo QNN `burst` con cero fallback a CPU, `ctx_len=1024`, fecha 2026-12-14:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 + L1-W8 + UINT8 KV + W8 head |
| Huella del context binary | 764,1 MB (AR=1 + lm_head) / 504,8 MB (AR=64) |
| Tiempo de carga del modelo | 1,66 s (todos los shards residentes, 0 ms de swap) |
| Prefill (`pp128`) | 294,65 tokens/s (434,4 ms) |
| Decode (`tg32`) | 14,52 tokens/s (68,85 ms por token) |
| RSS en host / temperatura pico | 228 MB / 47,3 °C |
| Paridad frente a PyTorch BF16 | 3/3 coincidencia top-1 en CPU QDQ (0,9341 EN / 0,9707 math / 0,9601 KO); salidas exactas en EN y math sobre silicio real |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el despliegue esta disenado para el Hexagon HTP v68 integrado en el Qualcomm QCS6490; los context binaries ocupan 504,8 MB (AR=64) y 764,1 MB (AR=1), ambos residentes a la vez.
- Memoria de sistema: 12 GB de RAM en la placa de referencia (Radxa Dragon Q6A); RSS en host medido de 228 MB.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU. No se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato QNN/HTP v68 es especifico de NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) sobre Linux con `/dev/fastrpc-cdsp` habilitado, mediante el runner incluido `run_qnn_llm.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: prefill 294,65 tokens/s (434,4 ms para `pp128`), decode 14,52 tokens/s (68,85 ms por token), carga del modelo 1,66 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-1B-Instruct-QCS6490 | 1B | 128K (base); 1024 medido | QNN HTP v68 para QCS6490 | Llama 3.2 Community License | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128K | Safetensors BF16, GPU/CPU | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Llama-3.2-1B-Instruct en GGUF (cuantizaciones comunitarias) | 1B | 128K | GGUF Q4/Q5/Q8, CPU/GPU | Llama 3.2 Community License | Multiples repos en Hugging Face |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF es el destino: este paquete solo funciona en el NPU Hexagon HTP v68 del QCS6490, pero a cambio ofrece ejecucion 100 % en NPU con latencias medidas y runner reproducible. No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta acoplado al hardware: los context binaries QNN solo se ejecutan en Hexagon HTP v68 (Qualcomm QCS6490) con `/dev/fastrpc-cdsp`; no son portables a GPU, CPU ni a otros NPUs sin recompilacion.
- La cuantizacion W4A16 y la rotacion QuaRot introducen degradacion respecto al modelo BF16 original; la paridad reportada es top-1 en 3 de 3 pruebas QDQ y salidas exactas en EN y math sobre silicio, pero no se documenta una evaluacion exhaustiva de calidad.
- El contexto medido en este despliegue es `ctx_len=1024`, muy inferior a los 128K tokens del modelo base; no se documenta si el paquete soporta ventanas mayores.
- Riesgo de alucinacion propio de un modelo de 1B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos conocidos del modelo base Llama-3.2-1B-Instruct no detallados en la model card; se recomienda evaluacion propia antes de uso en produccion.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (politica de uso aceptable y umbral de 700 millones de usuarios mensuales); es obligatorio revisar `LICENSE.txt` y `USE_POLICY.md` antes de desplegar.
- El modelo no documenta soporte de tool calling, function calling ni modo thinking; no debe asumirse en integraciones de agentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- El rendimiento medido (14,52 tokens/s en decode) puede variar con la carga termica, la version del kernel y la version de ONNX Runtime QNN.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-QCS6490
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct (commit 9213176726f574b556790deb65791e0c5aa438b6)
- Benchmarks del paquete: BENCHMARKS.md (referenciado en la model card del repositorio)
- Manifiesto de ficheros: MANIFEST (referenciado en la model card del repositorio)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.txt (Llama 3.2 Community License, en el repositorio)
- Politica de uso: USE_POLICY.md (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
