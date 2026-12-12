# unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70

## Resumen

Qwen4-35B-A3B-SiOQ-7.6bpw-sm70 es una cuantización mixta del modelo Qwen/Qwen4-35B-A3B publicada por el usuario unigilby. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos en el formato propietario SiOQ0001 v0.8.0 (Silicon-Optimized Quantization), diseñado específicamente para maximizar el rendimiento en GPUs NVIDIA Tesla V100-PCIE-32GB con arquitectura Volta (sm_70). El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.9B parámetros totales y 3B parámetros activos por token, según la nomenclatura del identificador.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de ~36B parámetros en hardware de 2017 (V100) con un contexto verificado de hasta 524.288 tokens (512K) en una sola GPU de 32 GB, algo que normalmente requeriría hardware mucho más moderno. El autor reporta velocidades de decodificación de hasta 258 tok/s en modo greedy con decodificación especulativa DFlash2, y más de 4.200 tok/s en prefill.

El formato SiOQ no es compatible con safetensors ni con las librerías habituales (transformers, vLLM, llama.cpp). Requiere el runtime TensorFold, compilado específicamente para sm_70. Esto limita enormemente su portabilidad, pero ofrece un rendimiento optimizado para un hardware concreto y abundante en el mercado de segunda mano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con Per-Layer Embedding (PLE) n-gram table y MTP (Multi-Token Prediction) |
| Parámetros totales | 35.9B (incluye 10.7B de tabla PLE) |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 524.288 tokens (512K) verificado en TP1; 65K × 4 en paralelo |
| Tipos de cuantización | Mixta: FP6 E2M3 (6.25 bpw) en densas/mixer/hyper-connection/lm_head; NVFP4 (group_size=16) en 41 capas MoE enrutadas y MTP; PLE en mmap zero-copy; efectivo 7.6 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 v0.8.0 (3 shards page-aligned de 4 KiB, 31.71 GiB, 0 archivos .safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.9B parámetros totales y 3B activos, que incorpora una tabla de Per-Layer Embedding (PLE) de 10.7B parámetros para n-gramas, y pesos de Multi-Token Prediction (MTP) para decodificación especulativa integrada. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO; esa información corresponde al modelo base y no se reproduce aquí.

La innovación de esta release es el formato SiOQ (Silicon-Optimized Quantization): un empaquetado de precisión mixta con mmap zero-copy y un stack de kernels específicos para Volta sm_70. Incluye emulación de Tensor Cores mediante `mma.m8n8k4`, kernels NVFP4 MoE directos a FP32 sin shuffle, rutas fusionadas `qmmf`/`gdn_chain`/`qsa_decode`, KV cache en `fp4_e4m3_block16` y routing dinámico con 96 KiB de shared memory opt-in. El runtime TensorFold (rama `sioq`, escrito en Zig) compila con `-Dgpu=sm_70 -Doptimize=ReleaseFast`. La decodificación especulativa se verificó tanto con el MTP integrado como con el modelo compañero DFlash2-SiOQ-L0-sm70.

## Capacidades

- Generación de texto conversacional y de código (pipeline `text-generation`).
- Razonamiento multi-paso con modo thinking (desactivable mediante `thinking=off`).
- Decodificación especulativa integrada (MTP) y con draft model externo (DFlash2).
- Soporte de contexto largo verificado: needles exactos a 29.8K y 57K tokens en profundidades 10%, 50% y 90%.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Inferencia de código en producción con hardware V100 de segunda mano: el modelo alcanza 258 tok/s greedy y 204 tok/s a T=1.0 con DFlash2 en una sola V100-32GB, lo que permite servir asistentes de código en infraestructura antigua a coste reducido.
- Procesamiento de documentos largos: con 512K tokens de contexto verificado en una sola GPU, se pueden analizar contratos, informes o bases de código completas sin trocear.
- Despliegue multi-tenant con contexto largo: 4 sesiones concurrentes de 65K tokens en una V100 (27.274 MiB de VRAM) o 8 sesiones en dos V100 en DP, adecuado para plataformas de chat con contexto extenso.
- Evaluación de calidad en tareas matemáticas e instrucciones: con gsm8k 96/100 e instructions 20/20 en el quality_suite del autor, es viable como modelo de referencia para pruebas de razonamiento en entornos con V100.
- RAG con ventanas grandes: los needles verificados a 29.8K y 57K permiten usar el modelo para recuperación aumentada con muchos fragmentos en el prompt sin degradación observable.
- Sustitución de modelos propietarios en entornos con GPUs Volta heredadas: al ser Apache 2.0 y ejecutarse en V100, permite migrar cargas de trabajo de API de pago a infraestructura propia sin renovar hardware.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de precisión mixta FP6/NVFP4 en calidad y throughput sobre sm_70.

## Benchmarks y rendimiento

| Métrica | TP1 (1× V100-32GB) | 2× DP (2× V100-32GB) |
|---|---:|---:|
| Decode T=1.0 c=1 DFlash2 (Code / Chat) | 204,54 / 126,24 tok/s | 204,54 / 126,24 tok/s por GPU |
| Decode greedy T=0 c=1 DFlash2 (Code / Chat) | 258,40 / 142,72 tok/s | 258,40 / 142,72 tok/s por GPU |
| Decode plain c=1 (Code / Chat) | 86,68 / 86,49 tok/s | 86,68 / 86,49 tok/s por GPU |
| MTP standalone (Code / Chat) a 200 W | 97,37 / 71,66 tok/s | — |
| Agregado concurrente c=4 / c=8 | 146,45 tok/s (c=4) | 292,90 tok/s (c=8) |
| Needles largos (29.8K, 3 profundidades) | 3/3 PASS (4.217–4.244 tok/s) | 3/3 PASS (idéntico bit a bit) |
| Contexto máximo verificado | 65K × 4 (27.274 MiB); 262K × 1 (25.448 MiB); 512K × 1 (25.512 MiB) | 65K × 8; 512K × 2 |
| quality_suite (228 ítems) | 197/228 (86,4%) | 197/228 (86,4%) |
| Desglose quality_suite | gsm8k 96/100; mmlu 73/100; instructions 20/20; long_context 8/8 | — |

Comparativa con modelos similares: no disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 25.512 MiB para 512K de contexto en una V100-32GB; 25.448 MiB para 262K; 27.274 MiB para 4 sesiones de 65K. El draft model DFlash2 ocupa 23.984 MiB adicionales.
- GPU objetivo: NVIDIA Tesla V100-PCIE-32GB (sm_70, HBM2 a 900 GB/s, 200–250 W). El formato está compilado exclusivamente para sm_70; no funciona en Ampere, Hopper ni Ada sin recompilar kernels (no soportado por el autor).
- No cabe en GPUs de consumo: el tamaño de pesos (31,71 GiB) supera los 24 GB de una RTX 4090 y el runtime requiere sm_70.
- Despliegue: exclusivamente mediante TensorFold (rama `sioq`), compilado con Zig y CUDA 12.8. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío de 67,9 s (TP1) y 68,9 s (2× DP); prefill superior a 4.240 tok/s; decodificación de 86,68 tok/s en modo plain y hasta 258,40 tok/s con DFlash2 greedy.
- Configuración de referencia: `--context 65536 --parallel 4` con variables de entorno TF_FLASHNEXT_* para KV FP4, dense E2M3, PLE mmap y graph tail.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos comparables (por ejemplo, otras cuantizaciones del mismo Qwen4-35B-A3B o MoEs de tamaño similar en otros formatos).

## Limitaciones y advertencias

- Portabilidad nula: el formato SIOQ0001 y los kernels sm_70 solo funcionan con TensorFold en V100. No hay conversión a GGUF ni a safetensors.
- Dependencia de un runtime experimental: TensorFold es un proyecto de un único autor, sin ecosistema ni soporte comunitario amplio; la rama `sioq` puede cambiar sin aviso.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; el quality_suite reporta mmlu 73/100, lo que indica margen de error en conocimiento factual.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado (su licencia no se detalla aquí).
- Sin datos de sesgos: la model card no documenta evaluaciones de sesgo ni de seguridad.
- Contexto largo verificado solo con needles de passkey; no hay evidencia de calidad en razonamiento sobre contextos de 512K más allá de la recuperación exacta.
- Repositorio con 0 descargas y 0 likes: sin validación externa de la comunidad.
- El rendimiento reportado depende de variables de entorno concretas y de la compilación exacta; desviaciones pueden degradar throughput o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm70
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft model DFlash2: https://huggingface.co/unigilby/Qwen4-35B-A3B-DFlash2-SiOQ-L0-sm70
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
