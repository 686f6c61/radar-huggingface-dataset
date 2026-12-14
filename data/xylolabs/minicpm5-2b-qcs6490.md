# Xylolabs/MiniCPM5-2B-QCS6490

## Resumen

MiniCPM5-2B-QCS6490 es una versión cuantizada y precompilada para el NPU Hexagon HTP v68 de Qualcomm (SoC QCS6490) del modelo openbmb/MiniCPM5-2B, distribuida por Xylolabs. No es un modelo nuevo: es un paquete de contexto QNN (QNN context binaries) junto con un runner en Python puro que permite ejecutar el transformer completo en el NPU del SoC, sin fallback a CPU.

El paquete resuelve un problema muy concreto de despliegue en el edge: llevar un LLM de 2B parámetros a placas embebidas con Qualcomm QCS6490 (por ejemplo, Radxa Dragon Q6A) con latencias utilizables. Según las mediciones del autor, el prefill alcanza 287 tokens/s (9,64 veces más rápido que 4 núcleos Cortex-A78 en CPU) y el decode 10,54 tokens/s, con una huella de contexto de entre 1.025 MB y 1.288 MB.

La arquitectura subyacente es un transformer de 42 capas con GQA (16 cabezas de query, 2 de KV, head_dim=128), cuantizado con QuaRot + W4A16 (INT4 por canal, con capas down_proj 7, 40 y 41 en W8), caché KV en UINT8 y LM head W8A16. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 42 capas con GQA (16 query heads / 2 KV heads, head_dim=128) |
| Parametros totales | 2B (modelo base MiniCPM5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en las mediciones publicadas (ctx_len=1024) |
| Tipos de cuantizacion | QuaRot + W4A16 (INT4 por canal, down_proj L7/L40/L41 en W8), KV en UINT8, LM head W8A16 |
| Idiomas soportados | en, zh, ko |
| Licencia | apache-2.0 |
| Formato de pesos | QNN context binaries (Hexagon HTP v68), embed_tokens en FP16 .npy, tablas RoPE en .npz, tokenizer.json |
| Libreria | onnxruntime (onnxruntime==1.27.0, onnxruntime-qnn==2.9.0) |
| Tamano del repo | 2.8 GB |
| Modelo base | openbmb/MiniCPM5-2B (commit 42433e90dad9) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una cuantización y compilación del modelo base openbmb/MiniCPM5-2B. La arquitectura del transformer es de 42 capas con atención por grupos de consultas (GQA), 16 cabezas de query y 2 de KV con dimensión de cabeza 128. El modelo se divide en 4 shards ejecutados en el Hexagon HTP v68, más un LM head separado, todos con `session.disable_cpu_ep_fallback=1`, es decir, sin fallback a CPU.

La cuantización aplica una rotación ortogonal de Hadamard para suprimir valores atípicos en el residual, plegado AWQ en las proyecciones lineales y GPTQ per-channel INT4 ponderado por Hessiano. Las capas `down_proj` 7, 40 y 41 se mantienen en INT8 por canal por ser capas con valores atípicos. La caché KV usa E/S nativa UINT8 y el LM head usa W8A16 por canal. Se generan dos variantes de contexto QNN: `AR=1` para decode y `AR=64` para prefill. Las tablas RoPE se calculan en float64 analíticamente.

## Capacidades

- Generación de texto en inglés, chino y coreano.
- Razonamiento y matemáticas básicas (el autor reporta salidas exactas como "Paris.", "391" y "대한민국의 수도는 서울입니다.").
- Ejecución 100% en NPU Hexagon HTP v68 sin fallback a CPU.
- Prefill por lotes con `AR=64` y decode con `AR=1`.
- Runner autocontenido en Python (NumPy + tokenizers + ONNX Runtime QNN).
- No se documentan tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Asistente de voz o texto en dispositivos embebidos: el modelo cabe en 12 GB de RAM con 181 MB de RSS de host y 58,3 °C de temperatura pico, adecuado para placas como la Radxa Dragon Q6A con QCS6490.
- Clasificación y resumen de texto en el edge: con 287 tokens/s de prefill se pueden procesar documentos cortos (hasta 1024 tokens de contexto) en menos de un segundo.
- Generación de respuestas en inglés, chino y coreano para interfaces multilingües en dispositivos industriales o de consumo.
- Prototipado de aplicaciones de IA en NPU Qualcomm: el runner `run_qnn_llm.py` permite validar latencias reales antes de integrar en una aplicación final.
- Benchmarking comparativo entre NPUs: el autor publica datos cruzados en el repositorio npu-benchmarks, útil para evaluar QCS6490 frente a otros SoC.
- Educación e investigación en cuantización: el paquete documenta QuaRot, AWQ y GPTQ aplicados a un transformer real, con manifiesto de hashes SHA-256 para reproducibilidad.
- Despliegue offline en entornos sin GPU: al ejecutarse en NPU con 1.025-1.288 MB de contexto, no requiere acelerador externo.

## Benchmarks y rendimiento

Mediciones del autor en Radxa Dragon Q6A (QCS6490, Hexagon HTP v68, 12 GB RAM, kernel 6.18.2-3-qcom), modo `burst`, `ctx_len=1024`, 2026-12-14:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 (INT4 por canal, L7/L40/L41 down_proj W8) + UINT8 KV + W8A16 LM head |
| Huella del contexto | 1.288,2 MB (AR=1 + head) / 1.025,2 MB (AR=64) |
| Tiempo de carga | 0,74 s (swap prefill-to-decode 3.109 ms) |
| Prefill (pp128) | 287,00 tokens/s (446,0 ms), 9,64x vs 4x Cortex-A78 CPU (29,76 tokens/s) |
| Decode (tg32) | 10,54 tokens/s (94,85 ms por token) |
| RSS de host / temperatura pico | 181 MB / 58,3 °C |
| Paridad vs PyTorch BF16 | coseno 0,9516 EN, 0,9350 math, 0,9886 KO (3/3 top-5) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (SoC QCS6490) con `/dev/fastrpc-cdsp` habilitado.
- RAM: 12 GB en la placa de referencia; RSS de host medido de 181 MB.
- No cabe en GPU consumer: el formato es QNN context binary, no safetensors ni GGUF.
- Despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`), Python 3 con NumPy y tokenizers.
- Latencia y throughput: prefill 287 tokens/s (pp128), decode 10,54 tokens/s (tg32), carga 0,74 s.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-QCS6490 | 2B | 1024 (medido) | QNN context binary | apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-2B | 2B | no disponible | safetensors (modelo base) | apache-2.0 | Hugging Face |
| Otros modelos 2B para NPU Qualcomm | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría (modelos 2B cuantizados para NPU Qualcomm) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware Qualcomm QCS6490 con Hexagon HTP v68; no es portable a GPU ni CPU sin reconversión.
- Contexto medido de 1024 tokens; no se documenta soporte para ventanas mayores.
- Idiomas limitados a inglés, chino y coreano.
- La cuantización W4A16 introduce pérdida de fidelidad: coseno de 0,9516 en inglés y 0,9350 en matemáticas frente a PyTorch BF16.
- Riesgo de alucinación propio de un modelo de 2B parámetros; no se han publicado evaluaciones de seguridad ni de sesgos.
- El modelo base no documenta tool calling ni capacidades de agente; no asumir su disponibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el paquete incluye avisos (NOTICE) del autor de la cuantización que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-QCS6490
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Benchmarks del paquete: BENCHMARKS.md (en el repositorio)
- Manifiesto: MANIFEST (en el repositorio)
- Datos cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
