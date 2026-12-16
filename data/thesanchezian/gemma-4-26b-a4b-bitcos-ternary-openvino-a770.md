# TheSanchezian/Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770

## Resumen

Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770 es una compilación optimizada del modelo Gemma 4 26B-A4B-it de Google DeepMind, creada por el usuario TheSanchezian y destinada exclusivamente a hardware Intel Arc. El modelo base es un MoE (Mixture of Experts) de 25,2 mil millones de parámetros totales con 3,8 mil millones activos por token, cuantizado aquí mediante una técnica mixta ternaria (BITCOS) que permite ejecutar el modelo completo en una única GPU Intel Arc A770 de 16 GB con contexto completo de 262.144 tokens.

Esta compilación resuelve un problema concreto: ejecutar un modelo MoE de gran tamaño con contexto ultralargo en hardware de consumo, sin recurrir a spill de memoria a RAM del sistema. Combina cuantización mixta (ternaria, INT4, INT8 y FP32 según la capa), caché KV FP16 sin pérdida y decodificación especulativa híbrida (PLD + MTP) con kernels OpenCL personalizados sobre OpenVINO 2026.4.1. El resultado es una inferencia sostenida de entre 47 y 117 tok/s según el contexto, con fidelidad medida frente al modelo BF16 original (KL entre 0,181 y 0,183) y soporte multimodal de visión y vídeo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (8 expertos enrutados de 128 + 1 experto compartido) |
| Parametros totales | 25,2 B (25.200 millones) |
| Parametros activos | 3,8 B por token |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantizacion | BITCOS v5 ternaria mixta (24 capas MoE), INT4 OSV32 (6 capas MoE sensibles), INT8 OSV32 (atención Q/K/V/O), W4G64 (MLP denso y lm_head), FP32 (residuales, routers, RMSNorm, RoPE), INT8 para ViT y proyector de visión, KV cache FP16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (con kernels OpenCL personalizados), no disponible en safetensors o GGUF |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-26B-A4B-it, es un transformer de tipo mixture-of-experts con 30 capas, de las cuales 24 son capas MoE con 8 expertos enrutados por token (de un total de 128 expertos) más 1 experto compartido. La compilación de TheSanchezian no reentrena el modelo, sino que aplica una cuantización de precisión mixta extremadamente granular: las 24 capas MoE estándar usan cuantización ternaria BITCOS v5 con LoRA de rango 4 sin fusionar para compensar el error; 6 capas MoE consideradas sensibles (L10, L12, L13, L22, L27 y L29) usan INT4 (OSV32); toda la atención Q/K/V/O de las 30 capas usa INT8 con kernels OpenCL personalizados; y el MLP denso compartido y la cabeza de salida (lm_head) usan W4G64. El stream residual, los routers, las RMSNorm y el RoPE permanecen en FP32.

La caché KV es FP16 sin cuantización en las 262.144 posiciones, con 25 capas deslizantes (ventana de 1.024 tokens) y 5 capas globales (ventana completa). La decodificación especulativa combina Prompt Lookup Decoding (PLD, un escáner O(1) con n-gramas de 5) con un asistente Multi-Token Prediction (MTP) de 302,5 MB ejecutado mediante 3 kernels Split-K=128, logrando paridad exacta con la decodificación greedy pura. No se ha publicado información sobre datos de entrenamiento adicionales ni ajuste fino con RLHF/DPO en esta compilación; el modelo base it de Google fue instruido por Google DeepMind, pero los detalles no están disponibles en la model card.

## Capacidades

- Generación de texto conversacional con contexto de hasta 262.144 tokens sin pérdida de caché KV
- Comprensión de imágenes individuales y comparación de múltiples imágenes (2 imágenes) mediante un ViT cuantizado a INT8 con proyector
- Procesamiento de vídeo .mp4 (clips de 5 segundos a 1 fps, 70 tokens por fotograma)
- Decodificación especulativa híbrida (PLD + MTP) con paridad greedy exacta respecto a la decodificación estándar
- Razonamiento y generación de texto en el nivel del modelo base Gemma 4 26B-A4B-it de Google (no se han publicado benchmarks de tareas específicas en esta compilación)
- Ejecución local completa en una GPU de consumo de 16 GB sin spill a memoria del sistema
- No se ha documentado soporte de tool calling, function calling ni capacidades de agentes en la model card de esta compilación

## Casos de uso

- Análisis de documentos muy largos en local: con 262.144 tokens de contexto y una curva de VRAM plana (12,92 GB en modo texto), se pueden procesar contratos, informes o libros completos en una sola pasada sin dividir el documento.
- Resumen de grabaciones o vídeos de vigilancia: el soporte de vídeo .mp4 a 1 fps permite describir clips de 5 segundos en 849 ms por pasada, útil para indexación visual de metraje corto.
- Chat local privado en PC con GPU Intel Arc: la compilación está optimizada específicamente para A770 de 16 GB, alcanzando más de 100 tok/s en contextos cortos, adecuada para asistentes conversacionales sin depender de la nube.
- Procesamiento por lotes de imágenes con comparación: la capacidad de comparar 2 imágenes en 318 ms facilita tareas de verificación visual, control de calidad o detección de diferencias entre versiones.
- Búsqueda de aguja en pajar (NIAH) sobre contextos extremos: la compilación ha superado pruebas NIAH a 252.067 tokens, útil para recuperar información puntual en corpus masivos.
- Prototipado de inferencia en hardware Intel sin NVIDIA: al usar OpenVINO y OpenCL en lugar de CUDA, permite desarrollar aplicaciones de IA en estaciones de trabajo con gráficas Intel Arc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta compilación. La model card sí publica mediciones de rendimiento y fidelidad propias, que se recogen a continuación.

Rendimiento de decodificación en Intel Arc A770 16 GB (OpenVINO 2026.4.1, temperatura 0):

| Contexto | Prefill (tok/s) | Hybrid PLD+MTP (tok/s) | Pure M=1 (tok/s) | VRAM (GB) | NIAH 256k |
|---|---:|---:|---:|---:|---|
| Corto (50 tokens) | — | 104,43 (108,13–117,83 warm, pico 182,45) | 80,89 | 12,909 | — |
| 32k | 358,4 | 83,10 | 69,32 | 12,919 | — |
| 64k | 312,8 | 76,28 | 64,90 | 12,919 | — |
| 128k | 248,7 | 62,62 | 57,29 | 12,919 | — |
| 192k | 206,2 | 54,72 | — | 12,919 | — |
| 252k | 180,2 | 47,58 | 45,97 | 12,919 | PASS (252.067 tokens) |

Fidelidad y visión:

| Métrica | Valor |
|---|---|
| KL divergence vs. profesor BF16 (52 GB) | 0,181–0,183 |
| Paridad greedy exacta (M=1 vs. PLD+MTP vs. Vision) | 100 % |
| Visión: 1 imagen (280 tokens) | 235 ms |
| Visión: 2 imágenes | 318 ms |
| Vídeo: clip 5 s .mp4 (1 fps, 70 tok/frame) | 849 ms |
| cos_sim visión vs. referencia | 0,9993 (f32) / 0,9959 (f16) |
| NaNs | 0 |

## Requisitos de hardware

- VRAM necesaria: 12,92 GB en modo solo texto con contexto completo de 256k (12,60 GB en modo M=1 puro); 13,07 GiB estables / 13,62 GiB de pico en modo todo en uno (MoE + KV + MTP + visión INT8) en una sola tarjeta
- GPU objetivo: Intel Arc A770 de 16 GB (compilación exclusiva para Intel; no se garantiza funcionamiento en otras arquitecturas)
- Cabe en GPU de consumo: sí, específicamente en la Intel Arc A770 de 16 GB, que es el hardware de referencia de esta compilación
- Pila de software: OpenVINO 2026.4.1 con kernels OpenCL personalizados
- Tiempo de arranque: primer arranque con compilación JIT de OpenCL de 226,2 s más 56,3 s de warmup (M=128); recargas con caché cálida en 10–15 s
- Throughput: 47,58 tok/s a contexto de 252k, hasta 117,83 tok/s sostenidos en caliente con contextos cortos; prefill de 180 tok/s a 252k y 358 tok/s a 32k
- No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue está ligado al runtime OpenVINO con los kernels personalizados del autor

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770 | 25,2 B | 3,8 B | 262.144 | Ternaria mixta BITCOS / INT4 / INT8 | Apache 2.0 | Intel Arc A770 16 GB |
| google/gemma-4-26B-A4B-it (BF16) | 25,2 B | 3,8 B | no disponible | BF16 (pesos completos, ~52 GB) | Apache 2.0 | GPU datacenter (A100/H100) |
| Qwen3-30B-A3B (referencia de categoría MoE similar) | 30,5 B | 3,3 B | no disponible | BF16 / cuantizaciones comunitarias | Apache 2.0 | Variable |

Nota: los datos de los modelos alternativos se ofrecen como referencia de categoría; para detalles verificados conviene consultar sus model cards oficiales.

## Limitaciones y advertencias

- Compilación exclusiva para Intel: los kernels OpenCL personalizados y la configuración de OpenVINO están diseñados para Intel Arc A770; no hay garantías de funcionamiento en NVIDIA, AMD u otras GPUs Intel.
- Cuantización agresiva: aunque la divergencia KL frente al profesor BF16 es baja (0,181–0,183), la cuantización ternaria en 24 capas MoE puede degradar la estabilidad del razonamiento en casos límite; la propia model card reconoce que la cuantización uniforme 1,58-bit suele causar bucles y deriva de restricciones, y esta compilación intenta mitigarlo con LoRA sin fusionar y capas sensibles en INT4.
- Sin benchmarks estándar publicados: no hay datos de MMLU, GSM8K, HumanEval u otras suites para esta compilación concreta, por lo que la calidad de generación debe verificarse caso por caso.
- Arranque lento en frío: la primera compilación JIT de OpenCL tarda más de 4 minutos, lo que puede ser un obstáculo en despliegues donde se reinicia el proceso con frecuencia.
- Ventana deslizante en 25 de las 30 capas: solo 5 capas tienen atención global completa; en tareas que exigen razonamiento sobre todo el contexto puede haber limitaciones arquitectónicas heredadas del diseño del modelo base.
- Riesgo de alucinación: no se ha documentado específicamente para esta compilación; al tratarse de un modelo de lenguaje generativo, debe asumirse el riesgo estándar de alucinaciones y verificarse en producción.
- Sesgos: hereda los sesgos del modelo base Gemma 4 de Google DeepMind; no se ha publicado auditoría de sesgos para esta compilación.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google (Gemma) por si aplican condiciones adicionales de uso.
- Dependencia de versiones concretas: el build está verificado con OpenVINO 2026.4.1-63022; actualizaciones del runtime podrían romper la compatibilidad con los kernels personalizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSanchezian/Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
