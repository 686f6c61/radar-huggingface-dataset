# Techguardai/Nemotron-Cascade-3-30B-A3B-oQ2.7e-Cyber-TG-16G-MLX

## Resumen

Nemotron-Cascade-3-30B-A3B-oQ2.7e-Cyber-TG-16G-MLX es una cuantización de precisión mixta en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, realizada por Tech Guard LLC. El objetivo es ejecutar el modelo en Macs con Apple Silicon de 16 GB de memoria unificada (M4 Mac mini, MacBook Air, MacBook Pro) manteniendo un contexto de 128K y hasta 6 agentes concurrentes mediante el motor Nuemac.

El modelo base es un híbrido de 52 capas que combina bloques Mamba-2 SSM, atención NoPE completa y una mezcla de expertos (MoE) de 128 expertos con activación ReLU², con 31,58B parámetros totales y 3,23B activos. La cuantización emplea 3,26 bits por peso de media (8 bits en capas sensibles, 3 bits en expertos MoE de alta sensibilidad y 2 bits en el resto de expertos) con group size 64, lo que reduce el peso en disco a 12,37 GiB.

Su relevancia radica en que permite desplegar localmente un modelo MoE de 30B en hardware de consumo Apple con cuantizaciones agresivas y kernels Metal personalizados, orientado a tareas de ciberseguridad, generación de código y llamadas a herramientas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 SSM + NoPE Attention + MoE (128 expertos, ReLU²), 52 capas |
| Parametros totales | 31,58B (modelo base); cuantizado a 12,37 GiB en disco |
| Parametros activos | 3,23B |
| Longitud de contexto | 128K (131.072 tokens) |
| Tipos de cuantizacion | Precisión mixta MLX: 8-bit en embeddings, lm_head, Mamba-2 SSM, atención NoPE y expertos compartidos; 3-bit y 2-bit en expertos MoE enrutados; group size 64; media 3,26 bpw |
| Idiomas soportados | No disponible |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida de 52 capas: 23 bloques Mamba-2 SSM, 6 capas de atención NoPE completa (32 cabezas de query, 2 de KV, head_dim 128), 23 capas de MoE enrutado con 128 expertos y 1 experto compartido. La dimensión intermedia de los expertos es 1856 (29 × 64), lo que obliga a usar group size 64 para cuantizar limpiamente las proyecciones fc2.

La cuantización se realizó con el Calibration Corpus v2 de Tech Guard (498 muestras balanceadas por dominio: Solidity/DeFi, Rust, Go, C/C++, TypeScript/Web2, Python/Metal, CLI/Terminal, JSON/MCP y matemáticas/criptografía, mezcladas 75/25 con calibración general). Se logró una cobertura del 100% de expertos enrutados activos (5.888/5.888) y refinamiento con matrices de Gram oQe de 176 × 512. Los detalles de entrenamiento del modelo base (tokens, RLHF/DPO, composición del dataset) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable mediante etiquetas think y parámetro `enable_thinking`.
- Generación de código en múltiples lenguajes (Rust, Go, C/C++, TypeScript, Python, Solidity), con énfasis en ciberseguridad y análisis de sistemas.
- Razonamiento matemático y derivaciones criptográficas.
- Llamada a herramientas con parser XML tipado para MCP (int/bool/str), con 3/3 aciertos en pruebas del autor.
- Soporte de agentes y razonamiento multi-paso, con hasta 6 slots concurrentes en Nuemac.
- Salida estructurada en JSON para triaje y clasificación.
- Recuperación exacta en contextos largos (needle recall 4/4 al 100% hasta 71.087 tokens según el autor).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triaje de alertas de seguridad en JSON: el modelo puede clasificar incidentes y devolver estructuras tipadas con `enable_thinking=False`, logrando 24/24 aciertos en 10,9–11,4 s según las mediciones del autor.
- Asistente de código en local para Mac de 16 GB: generación y revisión de código en Rust, Go, C/C++ o Solidity sin enviar datos a la nube, aprovechando el contexto de 128K para repositorios completos.
- Agente de operaciones con tool calling MCP: integración en flujos que invocan herramientas externas mediante XML tipado, con hasta 6 agentes concurrentes y ~16–21 tok/s por slot.
- Análisis de documentos largos y recuperación de información: needle recall exacto hasta 71.087 tokens permite resumir o consultar contratos, logs o informes extensos en una sola pasada.
- Red team / blue team asistido: el autor reporta 4/4 en sistemas y ciberseguridad ofensiva y 100% en tareas de equipo azul, útil para generación de reglas de detección y análisis de vulnerabilidades.
- Servidor local de inferencia para desarrollo: despliegue con Nuemac, caché de prefijos en NVMe (restauración de 12,6K tokens en 1,46 s) y soporte de reinicios en frío.
- Evaluación de matemáticas y criptografía: MATH-500 al 80% y HumanEval+ al 90% según el autor, adecuado para asistencia en derivaciones y verificación de protocolos.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac mini M4 base de 16 GB (GPU de 10 núcleos, 120 GB/s de memoria unificada, Nuemac v3):

| Benchmark | Baseline | Optimizado Nuemac v3 |
|---|---:|---:|
| Decode solo (N=1, 512 tok) | 29,61 tok/s | 36,3–38,0 tok/s |
| Decode concurrente (N=4) | 73,05 agg | 73,9–84,2 agg tok/s |
| Decode concurrente (N=6) | 96,51 agg | 84,2–98,7 agg tok/s |
| Prefill en frío (1K/10K/32K/64K) | 317–344 tok/s | 315 / 277 / 259 / 231 tok/s |
| Needle recall (1K–64K) | — | 4/4 (100%) |
| Restauración de prefijo NVMe (12,6K tok) | 45,85 s | 1,46 s |
| JSON triaje (`enable_thinking=False`) | — | 24/24 en 10,9–11,4 s |
| Tool calling XML MCP | — | 3/3 (100%) |
| TG-Mission-v1 / MATH-500 / HumanEval+ | — | 67,42 / 80,0% / 90,0% |

No se han publicado resultados de benchmarks independientes del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 12,37 GiB en disco; 12,29 GiB residentes con lm_head en 6 bits; pico medido de 13,24 GiB con `iogpu.wired_limit_mb=14500`.
- GPU recomendadas: Apple Silicon de 16 GB (M4 Mac mini base, MacBook Air, MacBook Pro). No está pensado para GPU NVIDIA/AMD por usar formato MLX.
- Cabe en GPU de consumo: sí, en Macs de 16 GB de memoria unificada; no aplica a GPUs discretas.
- Opciones de despliegue: motor Nuemac (`engine/server.py`) con kernels Metal personalizados; compatible con la librería MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 565 ms en decode solo; TTFT p95 de 530–582 ms con 4–6 slots; 36–38 tok/s en decode solo y ~84–99 tok/s agregados con 6 slots.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---|---:|---|---|
| Nemotron-Cascade-3-30B-A3B (base) | 31,58B (3,23B activos) | 128K | safetensors BF16 | nvidia-open-model-license |
| Nemotron-Cascade-3-30B-A3B-oQ2.7e-Cyber-TG-16G-MLX | 31,58B (3,23B activos), 12,37 GiB | 128K | MLX safetensors | nvidia-open-model-license |
| Alternativas de 30B MoE en MLX | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2–3 bits en expertos MoE puede degradar la calidad frente al modelo base en tareas fuera del dominio de calibración (ciberseguridad, código, JSON/MCP).
- Los benchmarks reportados proceden del propio autor (Tech Guard LLC) y no han sido verificados de forma independiente.
- El modelo está restringido al ecosistema MLX y Apple Silicon; no es directamente ejecutable en CUDA.
- Licencia NVIDIA Open Model License: revisar las condiciones de uso comercial y redistribución antes de producción.
- Riesgo de alucinación en modo de razonamiento activado; el autor recomienda `enable_thinking=False` para triaje estructurado.
- Idiomas soportados no documentados; el rendimiento multilingüe fuera del inglés no está garantizado.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- El alcance del recuento de parámetros figura como no verificado en la información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Techguardai/Nemotron-Cascade-3-30B-A3B-oQ2.7e-Cyber-TG-16G-MLX
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Motor Nuemac: https://github.com/TechGuardCoders/nuemac
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
