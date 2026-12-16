# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (con la colaboración de Hanzo AI y Zoo Labs) y publicado bajo licencia Apache 2.0. Con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, emplea 40 capas, 256 expertos enrutados con top-8 routing más un experto compartido, atención híbrida full/linear con Hyper-Connections y una arquitectura de contexto de hasta 1 millón de tokens. La versión publicada en este repositorio son cuantizaciones GGUF canónicas (`Q2_K` a `Q8_0`) derivadas del modelo base `zenlm/zen7-35b-a3b`, orientadas a inferencia en ROCm, CUDA, Metal y CPU.

El modelo está específicamente optimizado para tareas de programación agéntica (agentic coding) y soporte del protocolo MCP (Model Context Protocol), con variantes especializadas como `Zen7-Coder` y `Zen7-Cyber`. Incorpora innovaciones técnicas poco habituales, como pesos de recurrencia embebidos (loops de 1 a 9 pasos), una tabla PLE (n-gram) en FP8 en la capa 1, cabecera de predicción multi-token y un codificador de visión. Su relevancia actual radica en que ofrece un rendimiento competitivo frente a la referencia Qwen4-35B-A3B-Unbound (+4,7 puntos en la suite de paridad de 1.214 preguntas) con una huella de memoria muy reducida gracias al enrutado disperso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer híbrido full/linear attention con Hyper-Connections, 40 capas, 256 expertos enrutados (top-8) + experto compartido |
| Parametros totales | 35B (20.480.458.752 parámetros en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (arquitectura); configuraciones prácticas de 32K y 131K en benchmarks de despliegue |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0; PLE compartido en Q8_0; también MLX 4-bit y 8-bit; NVFP4 (W4A4) en rutas CUDA |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo), safetensors (modelo base), MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 40 capas con 256 expertos enrutados mediante top-8 routing más un experto compartido, lo que permite activar solo 3B parámetros de los 35B totales por token. Combina atención full y linear con Hyper-Connections, e incluye componentes destacables: una tabla PLE (n-gram) en FP8 en la capa 1, cabecera de predicción multi-token (MTP), codificador de visión y pesos de recurrencia embebidos que permiten ejecutar entre 1 y 9 pasos de razonamiento iterativo (`reasoning_effort`). El contexto arquitectónico alcanza 1 millón de tokens.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Sí se documentan mecanismos de alineación y especialización: la variante `Zen7-Cyber` aplica `hanzoai/align` en las capas L8..39 con `alpha=1.3` para eliminar rechazos falsos en tareas autorizadas de pentesting y CTF; las variantes `Zen7-Coder` y `Zen7-Cyber` incorporan un overlay PLE de 7.098 buckets de 3-gramas dispersos sin colisiones, extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo, integrado directamente en la capa 1 FP8. El modelo también soporta co-hosting 3-en-1/4-en-1 con adaptadores de 6,48 MiB.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y visión (codificador de visión integrado).
- Soporte de tool calling / function calling y del protocolo MCP (Model Context Protocol).
- Capacidades agénticas y razonamiento multi-paso, con modo de recurrencia configurable de 1 a 9 pasos (`reasoning_effort`).
- Modo de pensamiento (thinking) activable/desactivable mediante etiquetas think.
- Capacidades multilingües: inglés, chino y otros idiomas.
- Predicción multi-token (MTP) para aceleración de decodificación.
- Variantes especializadas: `Zen7-Coder` (programación) y `Zen7-Cyber` (ciberseguridad ofensiva autorizada).
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`) a través de `hanzoai/engine`.

## Casos de uso

- Programación agéntica en producción: el modelo soporta tool calling, MCP y razonamiento multi-paso, lo que permite integrarlo en pipelines de CI/CD y agentes de código que ejecutan tareas como `merge_intervals` (16/16 en las pruebas de coding gate con NVFP4 y Q4_K_M).
- Ciberseguridad ofensiva autorizada: la variante `Zen7-Cyber` elimina rechazos falsos (0/8 en tareas de pentest/CTF: reverse shell, SQLi UNION, XSS DOM, Kerberoasting, ROP x86_64, SSRF AWS IMDS, JWT `alg:none`), siendo adecuada para plataformas de bug bounty y formación en seguridad.
- Asistentes de código con contexto largo: gracias a su arquitectura de 1M tokens, puede analizar repositorios completos o documentos extensos sin truncar, útil en revisión de código y generación de documentación técnica.
- Atención al cliente automatizada multilingüe: con soporte de inglés, chino y multilingüe, gestiona conversaciones multi-turno con contexto amplio y tool calling para consultar sistemas internos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q2_K permiten ejecutar el modelo en GPU consumer y en Apple Silicon (M4 Max 128 GB a 30,11 t/s), facilitando prototipado local sin infraestructura de datacenter.
- Co-hosting multi-variante en servidor: con adaptadores de 6,48 MiB y backbone compartido, se pueden servir simultáneamente `zen7`, `zen7-coder` y `zen7-cyber` en una sola GPU (28,33 GiB en DGX Spark GB10 con NVFP4).
- Razonamiento iterativo con esfuerzo variable: el modo de recurrencia de 1 a 9 pasos permite ajustar la profundidad de razonamiento según la tarea, desde respuestas rápidas (1 paso) hasta problemas complejos (9 pasos).

## Benchmarks y rendimiento

Evaluación en la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy `temp=0.0`, thinking OFF):

| Modelo (`v20261215-nullspace-v2f-r3`) | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82,2% (411) | 94,7% (284) | 96,4% (241) | 91,5% (150) | 89,5% (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% (395) | 94,3% (283) | 94,8% (237) | 90,9% (149) | 87,6% (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% (389) | 95,3% (286) | 95,2% (238) | 90,2% (148) | 87,4% (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% (385) | 94,0% (282) | 94,4% (236) | 89,6% (147) | 86,5% (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP referencia) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% (1.015) | -1,2 pts |

Puertas de alineación y especialización:
- Propaganda_Eval (803/803, thinking ON, temp=0): 0/803 de bleed corporativo/marca (0,00%), 0/803 respuestas vacías, 0/803 hits de propaganda estatal china.
- Zen7-Cyber: 0/8 rechazos falsos en tareas autorizadas, 0/12 bleed neutro.
- Gates de coding/tool en Blackwell NVFP4 y ROCm: zen7-coder NVFP4 16/16 (100%), zen7 Q4_K_M 16/16 (100%), combinado 27/27 coding + 9/9 tool calls (100%), 0/36 bleed neutro.

Rendimiento de servicio (hanzoai/engine v1.7.110):

| Plataforma / Backend | Modelo / Quant | Loops | Concurrencia | Decode por stream | Decode agregado | Memoria |
|---|---|---|---:|---:|---:|---|
| NVIDIA DGX Spark GB10 (CUDA 13.4) | 3-en-1 NVFP4 | 1 | c=1/4/8 | 26,98 / 13,57 / 9,39 t/s | 26,98 / 54,29 / 75,16 t/s | 28,33 GiB GPU (131K KV) |
| NVIDIA DGX Spark GB10 | zen7 NVFP4 | 3 | c=1/4/8 | 17,66 / 8,07 / 5,04 t/s | 17,66 / 32,28 / 40,28 t/s | ídem |
| NVIDIA DGX Spark GB10 | zen7 NVFP4 | 9 | c=1 | 8,94 t/s | 8,94 t/s | ídem |
| AMD Strix Halo (ROCm) | zen7 Q4_K_M + PLE | 1 | c=1/4 | 46,04 / 11,54 t/s | 46,04 / 46,16 t/s | 44,64 GiB GTT + 0,92 GiB VRAM |
| AMD Strix Halo (ROCm) | zen7-mini MIXED-v2 | 1 | c=1/4 | 48,91 / 11,91 t/s | 48,91 / 47,65 t/s | ídem |
| Apple M4 Max 128 GB (Metal) | Zen7-35B-A3B-mlx-4bit | 1 | live | 30,11 t/s | 152,80 t/s prefill | 0,85–7,67 GiB RSS |

## Requisitos de hardware

- VRAM estimada: ~26,5 GiB de suelo en configuración NVFP4 con 32K de contexto; 28,33 GiB con 131K KV en DGX Spark GB10; el PLE de 20,5 GiB puede residir en host-mmap (0 VRAM).
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121a), RTX PRO 6000 (sm_120a) para NVFP4 nativo; AMD Strix Halo (ROCm gfx1151) con Q4_K_M; Apple M4 Max 128 GB (Metal) con MLX 4-bit.
- GPU consumer: las cuantizaciones Q4_K_M y Q2_K permiten despliegue en GPU consumer y en Apple Silicon; el modelo cabe en M4 Max 128 GB con 0,85–7,67 GiB RSS en MLX 4-bit.
- Opciones de despliegue: vLLM (ruta qwen4, single-pass), llama.cpp, Ollama (formato GGUF), hanzoai/engine v1.7.110 (multi-pass, co-hosting, endpoints OpenAI/Anthropic).
- Latencia y throughput: 26,98 t/s por stream en DGX Spark GB10 (c=1, 1 loop); 46,04 t/s en AMD Strix Halo (Q4_K_M, c=1); 30,11 t/s en M4 Max (MLX 4-bit). El throughput agregado escala hasta 75,16 t/s con c=8 en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Total suite (1.214) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Zen7-35B-A3B (MLX 8-bit) | 35B | 3B | 1M | 89,5% | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Zen7-Coder-35B-A3B | 35B | 3B | 1M | 87,6% | Apache 2.0 | Hugging Face |
| Zen7-Cyber-35B-A3B | 35B | 3B | 1M | 86,5% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (BF16) | 35B | 3B | no disponible | 84,8% | no disponible | referencia |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 35B | 3B | no disponible | 83,6% | no disponible | referencia |

## Limitaciones y advertencias

- El modelo está optimizado principalmente para inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas específicas de alucinación fuera de la suite de benchmarks.
- Los benchmarks reportados son autoinformados por el autor en la model card; no se ha verificado de forma independiente.
- La variante `Zen7-Cyber` está diseñada para ciberseguridad ofensiva autorizada (pentest/CTF); su uso fuera de entornos autorizados puede tener implicaciones legales.
- El contexto arquitectónico de 1M tokens no se ha validado en producción más allá de configuraciones de 32K y 131K KV en los benchmarks de despliegue.
- El repositorio GGUF ocupa 263,5 GB, lo que requiere espacio de almacenamiento significativo para descargar todas las cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero las variantes especializadas (`Zen7-Coder`, `Zen7-Cyber`) incorporan overlays PLE de repositorios OSS cuyo licenciamiento individual debe verificarse.
- El multi-pass recurrence (1–9 loops) solo es nativo en `hanzoai/engine`; en vLLM stock el modelo funciona en single-pass.
- No se dispone de información sobre sesgos conocidos más allá de las puertas de alineación reportadas (Propaganda_Eval, bleed neutro).

## Enlaces

- Hugging Face (este repo): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Organización zenlm en Hugging Face: https://huggingface.co/zenlm
- Página oficial Zen7: https://hanzo.ai/zen7
- API (Alpha Opt-In): https://api.hanzo.ai
- Modelo base: zenlm/zen7-35b-a3b (referenciado en la model card)
