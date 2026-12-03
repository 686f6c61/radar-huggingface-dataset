# TheSanchezian/Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770

## Resumen

Gemma 4 26B-A4B BITCOS Ternary OpenVINO A770 es una compilación cuantizada del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario TheSanchezian. El objetivo es ejecutar un modelo MoE de 25,2 mil millones de parámetros totales (3,8 mil millones activos por token) dentro de una única GPU de consumo Intel Arc A770 con 16 GB de VRAM, manteniendo la ventana de contexto completa de 262.144 tokens con caché KV en FP16 sin cuantizar.

La compilación combina cuantización ternaria mixta BITCOS v5 con capas sensibles en INT4, atención en INT8 y capas densas en W4G64, todo implementado mediante kernels OpenCL personalizados sobre OpenVINO 2026.4.1. El autor reporta una divergencia KL de 0,181-0,183 frente al modelo BF16 de referencia de 52 GB, lo que sitúa la pérdida de fidelidad en un rango cercano al lossless.

El interés de esta ficha radica en que demuestra que un MoE de 26B puede servirse localmente a velocidades de 47-108 tok/s a lo largo de todo el contexto de 256k en hardware de consumo, con decodificación especulativa híbrida (PLD + MTP con Split-K=128) y sin desbordamiento a memoria compartida del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (8/128 expertos enrutados + 1 experto compartido), 30 capas |
| Parametros totales | 25,2B |
| Parametros activos | 3,8B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BITCOS v5 ternario mixto + LoRA rango 4 (24 capas MoE); INT4 OSV32 + LoRA rango 4 (6 capas MoE sensibles: L10, L12, L13, L22, L27, L29); INT8 OSV32 (Q/K/V/O en 30 capas); W4G64 (MLP compartido y lm_head); FP32 (residual, routers, RMSNorm, RoPE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR con kernels OpenCL personalizados (repo de 29,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas, 128 expertos enrutados de los que se activan 8 por token, más un experto compartido denso. La atención es híbrida: 25 capas con ventana deslizante de 1.024 tokens (ring-1280 para verificación con M=4) y 5 capas globales con ventana completa de 262.144 tokens. La caché KV se mantiene íntegramente en FP16 sin cuantización, lo que el autor denomina "Unified FP16 KV".

El proceso de cuantización no es un esquema uniforme: el autor aplica BITCOS v5 ternario mixto a 24 capas MoE y reserva INT4 con LoRA rango 4 sin fusionar para 6 capas identificadas como sensibles, además de INT8 para las proyecciones de atención y W4G64 para el MLP compartido y el `lm_head`. Sobre esta base se implementa decodificación especulativa híbrida que combina Prompt Lookup Decoding (PLD, complejidad O(1)) con un asistente Multi-Token Prediction de 302,5 MB, usando tres kernels OpenCL Split-K=128 sin derrame de registros. El autor reporta paridad greedy exacta entre la decodificación pura M=1 y la híbrida PLD+MTP.

No se dispone de información sobre la composición del dataset de entrenamiento ni sobre las fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, heredadas del modelo base `gemma-4-26B-A4B-it`.
- Ventana de contexto efectiva de 262.144 tokens con caché KV FP16 sin pérdida, validada mediante prueba NIAH (needle-in-a-haystack) a 252.067 tokens con ~50% de profundidad.
- Decodificación especulativa híbrida PLD + MTP con 3,37-3,64 tokens por paso, manteniendo paridad greedy exacta con la decodificación pura.
- Inferencia íntegramente local en GPU Intel Arc mediante OpenVINO y kernels OpenCL personalizados.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local con contexto largo: el modelo puede mantener diálogos multi-turno sobre documentos extensos gracias a los 262.144 tokens de ventana y a la caché KV FP16 sin cuantizar, sin degradación de VRAM a medida que crece el contexto.
- Análisis de repositorios de código completos: con 252k tokens efectivos y velocidades de 47-62 tok/s en contextos largos, es viable cargar un proyecto entero y hacer preguntas sobre su estructura sin fragmentar el contexto.
- Despliegue en estaciones de trabajo con GPU Intel Arc: equipos con una A770 de 16 GB pueden servir el modelo con un techo de VRAM plano de 12,92 GB, sin desbordamiento a memoria compartida durante todo el contexto.
- Procesamiento de documentación técnica y legal: la prueba NIAH superada a 252k tokens respalda tareas de extracción de información en corpus largos, como contratos o manuales.
- Prototipado de agentes con razonamiento multi-paso: la decodificación especulativa híbrida mantiene un rendimiento de 54-83 tok/s en contextos de 32k a 192k, adecuado para bucles de razonamiento con verificación.
- Investigación en cuantización extrema: la compilación sirve como referencia reproducible para estudiar el impacto de esquemas ternarios mixtos (KL 0,181-0,183 frente a BF16) en modelos MoE.
- Inferencia de coste cero frente a APIs en la nube: el autor compara el despliegue local (0 USD por millón de tokens) con APIs de frontera para cargas de trabajo que toleren la menor capacidad del modelo local.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una única Intel Arc A770 16 GB (OpenVINO 2026.4.1, temperatura 0, contexto 262.144):

| Contexto | Tokens de prompt | Prefill | Híbrido PLD+MTP | M=1 puro | Tok/step | VRAM dedicada |
|---|---:|---:|---:|---:|---:|---:|
| Corto (`binary_search`) | 50 | — | 104,43 tok/s (108,13 en caliente; pico 182,45) | 80,89 tok/s | 3,61 | 12,909 GB |
| 32k | 32.811 | 358,4 tok/s | 83,10 tok/s | 69,32 tok/s | 3,56 | 12,919 GB |
| 64k | 65.588 | 312,8 tok/s | 76,28 tok/s | 64,90 tok/s | 3,64 | 12,919 GB |
| 128k | 131.130 | 248,7 tok/s | 62,62 tok/s | 57,29 tok/s | 3,40 | 12,919 GB |
| 192k | 196.665 | 206,2 tok/s | 54,72 tok/s | — | 3,48 | 12,919 GB |
| 252k | 252.067 | 180,2 tok/s | 47,58 tok/s | 45,97 tok/s | 3,37 | 12,919 GB |

Otras métricas reportadas: precisión MTP del 79,9-96,3%, precisión PLD del 34,5-72,5%, KL de 0,181-0,183 frente al profesor BF16 de 52 GB, 0 NaN, y prueba NIAH superada a 252.067 tokens. El tiempo de compilación JIT inicial en frío es de 226,2 s más 56,3 s de calentamiento M=128; las recargas en caliente tardan 10-15 s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,92 GB dedicados (12,60 GB en modo M=1 puro), con 0,000 GB de desbordamiento del modelo a memoria compartida en todo el contexto de 256k.
- GPU objetivo: Intel Arc A770 de 16 GB. El autor indica que la compilación es "Intel-only" (OpenVINO 2026.4.1 + kernels OpenCL personalizados); no se menciona compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, específicamente en la Arc A770 de 16 GB citada; no se documentan otros modelos de consumo.
- Opciones de despliegue: OpenVINO con kernels OpenCL personalizados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 180,2-358,4 tok/s según contexto; decodificación de 47,58-108,13 tok/s (híbrida) y 45,97-80,89 tok/s (M=1) según contexto.
- Almacenamiento: repositorio de 29,8 GB; se recomienda conservar la caché de OpenVINO para evitar los 226 s de compilación JIT en frío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Gemma 4 26B-A4B BITCOS) | 25,2B totales / 3,8B activos | 262.144 | 47,58-108,13 tok/s en Arc A770 16 GB | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base BF16) | 25,2B totales / 3,8B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Gemini 3.8 Flash (referencia del autor) | no disponible | 1M | no disponible | propietaria | API en la nube |

La única comparación cuantitativa publicada por el autor es de velocidad de decodificación y coste frente a APIs en la nube, no de calidad. No hay datos de benchmarks que permitan comparar la calidad de esta compilación con alternativas cuantizadas de otros formatos (GGUF, AWQ, GPTQ).

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible: KL de 0,181-0,183 frente al modelo BF16, lo que implica una pérdida de fidelidad no nula aunque el autor la califique de "near-lossless".
- La compilación está diseñada exclusivamente para Intel Arc con OpenVINO 2026.4.1 y kernels OpenCL personalizados; no es portable a otras GPUs ni a otros runtimes sin trabajo adicional.
- El tiempo de compilación JIT en frío es elevado (226,2 s más 56,3 s de calentamiento); la primera ejecución no es apta para despliegues efímeros.
- Las métricas de rendimiento proceden de un único entorno de prueba reportado por el autor (una A770, Windows, OpenVINO 2026.4.1); no hay validación independiente.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni capacidades de tool calling del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it` de forma independiente.
- El repositorio tiene 1 like y 2.759 descargas en el momento de la consulta; es una compilación de un tercero, no una publicación oficial de Google DeepMind.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSanchezian/Gemma-4-26B-A4B-BITCOS-Ternary-OpenVINO-A770
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- OpenVINO: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
