# Xylolabs/MiniCPM5-1B-QCS6490

## Resumen

MiniCPM5-1B-QCS6490 es un paquete de inferencia precompilado para el modelo de lenguaje openbmb/MiniCPM5-1B (1.000 millones de parametros, arquitectura transformer con atencion GQA de 24 capas, 16 cabezas de consulta y 2 cabezas KV con head_dim=128) orientado especificamente al acelerador NPU Hexagon HTP v68 del SoC Qualcomm QCS6490. Lo publica Xylolabs Inc. (Jiyong Youn) y no es un modelo entrenado desde cero, sino una cuantizacion y compilacion del modelo base para ejecutarse integramente en la NPU, sin fallback a CPU, mediante ONNX Runtime QNN.

El problema que resuelve es la ejecucion de un LLM de ~1B en hardware edge con NPU dedicada: los binarios de contexto QNN permiten cargar el modelo en 1,22 s y obtener 611,27 tokens/s en prefill (pp128) y 22,04 tokens/s en decodificacion (tg32) sobre una Radxa Dragon Q6A con 12 GB de RAM, frente a 96,83 tokens/s de prefill en cuatro Cortex-A78. Es relevante ahora porque demuestra un flujo completo de cuantizacion W4A16 con rotacion Hadamard (QuaRot) y GPTQ por canal, compilado a HTP v68, ejecutable con un runner en Python puro.

El paquete incluye los shards de contexto compilados (AR=1 para decode y AR=64 para prefill), la cabeza LM en W8A16, la tabla de embeddings en FP16, tablas RoPE analiticas en float64, el tokenizer y un script `run_qnn_llm.py` autocontenido. El repo ocupa 1,3 GB y se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (24 capas, 16 cabezas de consulta, 2 cabezas KV, head_dim=128) |
| Parametros totales | 1.000 millones (modelo base MiniCPM5-1B; reparto exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los benchmarks se midieron con ctx_len=1024 |
| Tipos de cuantizacion | QuaRot + W4A16 (INT4 por canal, down_proj de capa 4 en W8), KV cache UINT8, LM head W8A16, embeddings FP16 |
| Idiomas soportados | Ingles (en), chino (zh), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68 (shards `shard*_ar*_htpv68_ctx.*` y `lm_head_w8a16_htpv68_ctx.*`), `embed_tokens.fp16.npy`, `rope_tables.npz`, `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de MiniCPM5-1B: 24 capas con atencion de consulta agrupada (GQA), 16 cabezas de consulta y 2 cabezas KV de dimension 128. El paquete de Xylolabs no reentrena el modelo; aplica una cadena de cuantizacion y compilacion: rotacion ortogonal de Hadamard para suprimir valores atipicos en el flujo residual, plegado AWQ en las proyecciones lineales, cuantizacion GPTQ INT4 por canal ponderada por Hessiano (manteniendo el `down_proj` de la capa 4 en INT8 por canal), caches KV con E/S nativas UINT8 y cabeza LM en W8A16 por canal.

La compilacion divide el modelo en dos shards HTP v68 (AR=1 para decode y AR=64 para prefill) y ejecuta el 100 % de los shards del transformer y la cabeza LM en la NPU Hexagon HTP v68 con `session.disable_cpu_ep_fallback=1`, usando `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`. La tabla de embeddings se mapea en memoria desde FP16 y las tablas RoPE se calculan analiticamente en float64. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y coreano.
- Razonamiento basico y respuesta a preguntas factuales (se muestran salidas exactas en silicio: "The capital of France is Paris." y "대한민국의 수도는 서울입니다.").
- Ejecucion integra en NPU Hexagon HTP v68 sin fallback a CPU, con modos separados de prefill (AR=64) y decode (AR=1).
- Inferencia con ventana de contexto de 1024 tokens segun la configuracion de los benchmarks; no se documenta soporte de contextos mayores en este paquete.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Asistentes de voz o texto en dispositivos edge con QCS6490: el modelo se ejecuta integramente en la NPU con 22,04 tokens/s de decodificacion, suficiente para respuestas conversacionales en tiempo real sin depender de la nube.
- Clasificacion y extraccion de informacion en local: prompts cortos de hasta 1024 tokens para etiquetar texto, extraer entidades o resumir notas en ingles, chino o coreano sobre hardware embebido.
- Traduccion y atencion multilingue ligera en kioscos o terminales industriales: el soporte de en/zh/ko permite atender consultas en esos tres idiomas con un unico binario de 549,6 MB en modo AR=1.
- Automatizacion de linea de comandos en Linux embebido: el runner `run_qnn_llm.py` basado en NumPy y `tokenizers` se integra en scripts de shell para generar descripciones, mensajes de log o respuestas predefinidas sin stack de servidor.
- Prototipado de pipelines de cuantizacion para NPU: el paquete sirve como referencia reproducible (QuaRot + GPTQ + QNN) para portar otros modelos de ~1B a HTP v68 y comparar paridad frente a PyTorch BF16.
- Evaluacion de rendimiento en placas QCS6490: el modo `--bench` mide pp128 y tg32 para validar latencia, temperatura (59,8 °C) y consumo de memoria (176 MB RSS) antes de desplegar en produccion.
- Generacion de texto offline en entornos sin conectividad: al cargar en 1,22 s y ocupar 176 MB de RSS, el modelo puede arrancar bajo demanda en dispositivos con 12 GB de RAM.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2 kernel 6.18.2-3-qcom), modo QNN `burst`, sin fallback a CPU, ctx_len=1024, fecha 2026-12-14:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 + KV UINT8 + LM head W8A16 |
| Huella de los binarios de contexto | 549,6 MB (AR=1 + cabeza) / 350,4 MB (AR=64) |
| Tiempo de carga | 1,22 s |
| Prefill (pp128) | 611,27 tokens/s (209,4 ms); 6,31x frente a 4 x Cortex-A78 (96,83 tokens/s) |
| Decode (tg32) | 22,04 tokens/s (45,38 ms por token) |
| RSS del host / temperatura pico | 176 MB / 59,8 °C |
| Paridad frente a PyTorch BF16 | 3/3 coincidencias exactas top-1; coseno 0,9665 (EN), 0,9929 (matematicas), 0,8942 (KO) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: Hexagon HTP v68 integrada en el SoC Qualcomm QCS6490; el paquete no esta pensado para GPU ni CPU generica.
- Memoria: 12 GB de RAM en la placa de referencia; huella de contexto de 549,6 MB (AR=1) o 350,4 MB (AR=64) y 176 MB de RSS del host.
- Almacenamiento: repo de 1,3 GB.
- Sistema: Linux con `/dev/fastrpc-cdsp` habilitado (probado en Radxa OS R2, kernel 6.18.2-3-qcom).
- Software: `onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`, `numpy`, `tokenizers`, `huggingface-hub`.
- No cabe en GPU de consumo (RTX 4090, etc.) en este formato: los binarios QNN son especificos de HTP v68.
- Despliegue: runner propio `run_qnn_llm.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 209,4 ms para prefill de 128 tokens y 45,38 ms por token en decode (22,04 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-QCS6490 (este) | ~1B | 1024 en benchmarks (maximo no disponible) | QNN HTP v68 (QCS6490) | Apache 2.0 | Hugging Face, repo de 1,3 GB |
| openbmb/MiniCPM5-1B | ~1B | No disponible | Pesos originales (safetensors, segun modelo base) | Apache 2.0 | Hugging Face |
| Alternativas de ~1B en NPU Hexagon | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de ~1B en el mismo hardware en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en Qualcomm QCS6490 con Hexagon HTP v68; no es portable a otras NPU, GPU o CPU sin recompilar.
- La cuantizacion W4A16 introduce perdida de fidelidad: la similitud coseno frente a PyTorch BF16 baja a 0,8942 en coreano, frente a 0,9929 en matematicas.
- El contexto maximo no esta documentado; los benchmarks usan 1024 tokens y no hay evidencia de ventanas mayores.
- Solo se declaran ingles, chino y coreano; no hay soporte documentado de espanol.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas funciones.
- Riesgo de alucinacion propio de un modelo de 1B, agravado por la cuantizacion INT4; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE atribuye la cuantizacion y compilacion a Xylolabs Inc. y el modelo base a openbmb; conviene conservar ambas atribuciones.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Requiere `onnxruntime-qnn==2.9.0` y `onnxruntime==1.27.0` exactos; otras versiones pueden romper la carga de los binarios de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revision del modelo base citada: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Benchmarks del paquete: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490/blob/main/BENCHMARKS.md
- Manifest: https://huggingface.co/Xylolabs/MiniCPM5-1B-QCS6490/blob/main/MANIFEST
- Benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
