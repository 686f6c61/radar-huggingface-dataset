# Xylolabs/Qwen3-1.7B-QCS6490

## Resumen

Qwen3-1.7B-QCS6490 es una compilación optimizada del modelo Qwen3-1.7B de Alibaba para ejecutarse íntegramente en la NPU Hexagon HTP v68 del SoC Qualcomm QCS6490. El paquete, publicado por Xylolabs, incluye context binaries QNN precompilados divididos en cuatro shards, la cabeza LM en W8A16 y un runner autocontenido en Python basado en ONNX Runtime QNN, de modo que todas las capas del transformer se ejecutan en la NPU sin fallback a CPU.

El modelo resuelve el problema de desplegar un LLM de 1,7 mil millones de parámetros en hardware de borde con recursos limitados: 12 GB de RAM y una NPU dedicada. Con cuantización W4A16 (INT4 por canal con rotación Hadamard y GPTQ ponderado por Hessian), el footprint del contexto QNN es de 1.076,3 MB para decodificación autoregresiva (AR=1) y 769,0 MB para prefilling (AR=64), con un tiempo de carga de 4,09 s y un consumo de 210 MB de RSS en el host.

Es relevante porque demuestra que un transformer Qwen3 completo puede ejecutarse en silicio de borde con paridad funcional frente a PyTorch BF16 (3/3 coincidencias top-1 exactas) y velocidades de 186,5 tokens/s en prefill y 6,99 tokens/s en decode, lo que lo hace adecuado para asistentes locales, automatización industrial y aplicaciones con requisitos de privacidad o latencia estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 GQA de 28 capas (16 cabeceras query / 8 KV, QK-Norm) |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens medidos en los benchmarks; el contexto nativo de Qwen3-1.7B no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | QuaRot + W4A16 (INT4 por canal, capas down_proj L2 y L21-L27 en W8), KV cache UINT8, LM head W8A16 |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN context binaries (Hexagon HTP v68), embed_tokens en FP16 (.npy), tablas RoPE en float64 (.npz) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de 28 capas con atención de consulta agrupada (GQA: 16 cabeceras query frente a 8 de clave/valor) y QK-Norm. La compilación de Xylolabs mantiene esa arquitectura y la divide en cuatro shards HTP v68 más una cabeza LM independiente, todos ejecutados en la NPU Hexagon mediante ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) con `session.disable_cpu_ep_fallback=1`, lo que garantiza cero ejecución en CPU.

El proceso de cuantización aplica una rotación ortogonal de Hadamard para suprimir valores atípicos en el residual, plegado AWQ en las proyecciones lineales y GPTQ por canal ponderado por Hessian a INT4; las capas `down_proj` de las capas 2 y 21 a 27, más sensibles, se conservan en INT8. Las cachés KV usan E/S nativas UINT8 y la cabeza LM emplea W8A16 por canal. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no se especifican en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, chino, coreano y japonés.
- Razonamiento y matemáticas básicas, con paridad verificada frente a PyTorch BF16 (coseno 0,9116 en tareas matemáticas).
- Ejecución 100 % en NPU Hexagon HTP v68, sin fallback a CPU.
- Modo de etiquetas think heredado de Qwen3 (el modelo base soporta razonamiento explícito; la model card no detalla su comportamiento tras la cuantización).
- Inferencia en dos modos compilados: AR=1 para decodificación y AR=64 para prefill.
- Soporte multilingüe verificado en silicio con salidas exactas en inglés y coreano.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistentes conversacionales locales en dispositivos de borde: el modelo gestiona diálogos multi-turno con un contexto medido de 1024 tokens y 6,99 tokens/s de decode, suficiente para interfaces de voz o chat en tiempo real sin conexión a la nube.
- Automatización industrial en controladores QCS6490: integración en paneles HMI o gateways donde se requiere procesamiento local de lenguaje natural con privacidad de datos y sin dependencia de red.
- Traducción y resumen multilingüe en inglés, chino, coreano y japonés: útil en entornos fabriles o logísticos con personal multilingüe, aprovechando el prefill a 186,5 tokens/s para procesar documentos cortos.
- Clasificación y extracción de información en pipelines de documentos: el bajo footprint de 210 MB de RSS permite ejecutar el modelo junto a otros servicios en un SoC de 12 GB de RAM.
- Prototipado de aplicaciones de IA en NPU: el runner `run_qnn_llm.py` y los context binaries permiten validar flujos de inferencia en Hexagon sin recompilar el grafo ONNX.
- Investigación en cuantización y despliegue en hardware heterogéneo: la combinación QuaRot + AWQ + GPTQ + W8A16 sobre HTP v68 sirve como referencia reproducible para estudiar técnicas de compresión en NPU de borde.
- Asistencia embebida en robótica o vehículos autónomos ligeros: la latencia de 143 ms por token y la temperatura máxima de 57,7 °C permiten respuestas en tiempo real con margen térmico.

## Benchmarks y rendimiento

Medidos en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel 6.18.2-3-qcom) en modo QNN `burst` con cero fallback a CPU y `ctx_len=1024`:

| Metrica | Valor |
|---|---|
| Precision | QuaRot + W4A16 (INT4 por canal, down_proj L2 y L21-L27 en W8) + KV UINT8 + LM head W8A16 |
| Footprint del context binary | 1.076,3 MB (AR=1 + head) / 769,0 MB (AR=64) |
| Tiempo de carga | 4,09 s (swap de shard prefill-decode: 941 ms) |
| Prefill (pp128) | 186,50 tokens/s (686,3 ms); 2,86x frente a 4 x Cortex-A78 CPU (65,22 tokens/s) |
| Decode (tg32) | 6,99 tokens/s (143,12 ms por token) |
| RSS del host / temperatura pico | 210 MB / 57,7 °C |
| Paridad vs PyTorch BF16 | 3/3 coincidencias top-1 exactas (coseno 0,9326 EN, 0,9116 math, 0,9653 KO) |
| Salidas en silicio | "The capital of France is Paris." y "대한민국의 수도는 서울입니다." exactas |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1.076,3 MB de footprint QNN para decode (AR=1) y 769,0 MB para prefill (AR=64); 210 MB de RSS en el host.
- Hardware objetivo: Qualcomm QCS6490 con Hexagon HTP v68 y `/dev/fastrpc-cdsp` habilitado; probado en Radxa Dragon Q6A con 12 GB de RAM.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato: los context binaries QNN son específicos de la NPU Hexagon HTP v68 y no son portables a CUDA.
- Despliegue: ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`), NumPy, `tokenizers` y `huggingface-hub`; el runner incluido `run_qnn_llm.py` gestiona la inferencia.
- Latencia y throughput: 143,12 ms por token en decode, 686,3 ms para un prefill de 128 tokens; carga del modelo en 4,09 s.
- Temperatura pico medida: 57,7 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-QCS6490 (este) | 1,7B | 1024 medidos | QCS6490 / HTP v68 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | GPU/CPU genéricos | Apache 2.0 | Hugging Face |
| Alternativas de borde en NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables compilados para la misma NPU en la información proporcionada.

## Limitaciones y advertencias

- El formato QNN context binary está acoplado al Hexagon HTP v68 del QCS6490; no es portable a otras NPU, GPU o CPU sin recompilación.
- El contexto medido es de 1024 tokens; no se documenta el comportamiento con contextos más largos tras la cuantización.
- La cuantización W4A16 puede degradar tareas sensibles a la precisión; la paridad verificada se limita a 3 prompts de prueba.
- Los idiomas soportados son inglés, chino, coreano y japonés; no se garantiza rendimiento en castellano.
- Riesgo de alucinación inherente a modelos de 1,7B; no se han publicado evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE de Xylolabs.
- Dependencia de versiones concretas de ONNX Runtime y ONNX Runtime QNN (1.27.0 y 2.9.0); cambios de versión pueden romper la compatibilidad de los context binaries.
- La model card no documenta soporte de tool calling, agentes ni modo thinking tras la compilación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490/blob/main/BENCHMARKS.md
- Manifest de ficheros: https://huggingface.co/Xylolabs/Qwen3-1.7B-QCS6490/blob/main/MANIFEST
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
