# Scotland/Defender-1.0-27B-Basalt

## Resumen

Defender-1.0-27B-Basalt es un paquete de pesos cuantizados en formato NVFP4 (Basalt v2) del modelo Defender-1.0-27B, desarrollado originalmente por BLACKBOX AI para análisis de seguridad defensiva en software, reproducción de fallos y verificación de parches dentro de entornos sandbox aislados. Esta versión concreta la publica el usuario Scotland como cuantización del checkpoint base `blackboxai-org/defender-1.0-27b`, que a su vez se construye sobre `Qwen/Qwen3.8-27B`.

El modelo emplea una arquitectura híbrida denominada `qwen35`, con 64 capas que combinan Gated DeltaNet (atención lineal) y atención completa en proporción 3:1, 26,9 mil millones de parámetros y una ventana de contexto de 262.144 tokens (256K). Incorpora además un proyector de visión Qwen3-VL, por lo que admite entradas multimodales, y dispone de modo de razonamiento nativo con etiquetas think y tool calling compatible con `qwen3_coder`.

La relevancia de este paquete es fundamentalmente de despliegue: comprime el checkpoint F32 original (100,2 GiB) a 16,74 GiB mediante optimización NVFP4 de 25 pasos con mínimos cuadrados en GPU, sin truncamiento intermedio a BF16, y está orientado a GPUs NVIDIA Blackwell (sm_120) con 24–32 GB de VRAM. Es, por tanto, una opción para ejecutar un modelo de 27B con contexto largo y visión en hardware de consumo de gama alta Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen35` híbrida: 64 capas (48 Gated DeltaNet de atención lineal + 16 de atención completa, ratio 3:1) |
| Parámetros totales | 26,9 mil millones (26.9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | NVFP4 (E2M1 con tiles UE4M3 de 128×4); existe variante GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Basalt v2 (`.basalt`), contenedor propio con tokenizer y proyector de visión embebidos; no es safetensors ni GGUF |
| Dimensiones | `hidden_size=5120`, `intermediate_size=17408`, `vocab_size=248.320`, `tie_word_embeddings=false` |
| Atención completa | `n_head=24`, `n_kv=4`, `head_dim=256`, M-RoPE parcial NeoX (`n_rot=64`, `rope_theta=10000000`, `mrope_section=[11,11,10]`) |
| Gated DeltaNet | `k_heads=16`, `v_heads=48`, `state_size=128`, `conv_kernel=4`, puerta de salida Swish (`silu(z)`) |
| Tamaño del paquete | 16,74 GiB (5,26 BPW, 5,98× respecto a F32) |
| Hardware objetivo | NVIDIA Blackwell sm_120 (RTX 5090, RTX Pro Blackwell) |

## Arquitectura y entrenamiento

La arquitectura `qwen35` es un transformer híbrido que intercala 48 capas de Gated DeltaNet (atención lineal con estado recurrente de tamaño 128 y convolución de kernel 4) con 16 capas de atención completa con GQA (24 cabezas de consulta, 4 de clave/valor, dimensión de cabeza 256). Esta combinación busca reducir el coste de atención en contextos muy largos manteniendo la capacidad de atención global en una de cada cuatro capas. El modelo usa RMSNorm centrada en cero (con el desplazamiento +1,0 aplicado en la exportación), SwiGLU en el MLP, embeddings de tokens no atados y un proyector de visión de 27 bloques ViT derivado de Qwen3-VL.

Según la model card, el modelo base se entrena con SFT y DPO (etiquetas `sft`, `dpo`) para tareas de seguridad defensiva, uso de herramientas y reproducción de vulnerabilidades. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset. La innovación técnica destacable de este paquete es el pipeline de cuantización: lectura en streaming de los safetensors F32 originales, transformaciones específicas de `qwen35` (desagrupado y retilado de cabezas V de 16 a 48, GDN sin fusionar con α/β en BF16, conversión de `A_log` a `-exp(A_log)`, compresión de conv1d), optimización NVFP4 de 25 pasos por mínimos cuadrados en CUDA y empaquetado en contenedor Basalt v2 con secciones alineadas a 2 MiB, tensores alineados a 4096 bytes y digests SHA-256 por sección.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo (etiquetas think).
- Tool calling y uso de funciones con compatibilidad declarada con `qwen3_coder`.
- Comportamiento agéntico de horizonte largo: cadenas multi-paso de herramientas para análisis y verificación.
- Análisis de seguridad defensiva: reproducción de vulnerabilidades y verificación de parches en sandbox.
- Capacidades de visión gracias al proyector Qwen3-VL embebido (carga bajo demanda con `--vision`).
- Comprensión de contexto muy largo (hasta 256K tokens), adecuada para código y trazas extensas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de vulnerabilidades en sandbox: el modelo puede orquestar pasos de tool calling para reconstruir un fallo a partir de un informe y ejecutar comandos en un entorno aislado, apoyándose en su entrenamiento específico en seguridad defensiva.
- Verificación de parches: dado un diff y una prueba de concepto, el modelo razona sobre si el parche corrige el fallo y propone comprobaciones adicionales, con contexto suficiente para incluir repositorios completos.
- Triaje de alertas de seguridad: procesa informes largos (logs, trazas, salidas de analizadores) dentro de la ventana de 256K tokens y resume hallazgos accionables.
- Asistente de revisión de código en CI/CD: integrado como agente con acceso a herramientas, puede inspeccionar cambios, ejecutar linters o pruebas y comentar riesgos en pull requests.
- Análisis de capturas y diagramas: la entrada de visión permite interpretar diagramas de arquitectura, capturas de pantalla de interfaces o imágenes de tráfico para contextualizar un análisis.
- Automatización de respuesta a incidentes: el modelo puede encadenar consultas a herramientas de monitorización y proponer pasos de contención, aprovechando el razonamiento multi-paso.
- Despliegue local en estaciones de trabajo con RTX 5090: al ocupar 13,46 GiB en VRAM más 2,0–2,4 GiB de scratch y caché, permite análisis sensibles sin enviar datos a la nube.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Los únicos datos medidos son de fidelidad de cuantización:

| Métrica | NVFP4 | Q4_K_M | Q5_K_M | Q8_0 | BF16 |
|---|---:|---:|---:|---:|---:|
| SQNR global (dB) | 21,8 | no disponible | no disponible | 45,2 | 55,8 |
| RMSE relativo global | 8,13% | no disponible | no disponible | 0,55% | 0,16% |
| Similitud coseno media | 0,99669 | no disponible | no disponible | no disponible | no disponible |
| BPW | 5,26 | no disponible | no disponible | no disponible | no disponible |

Por componente, el SQNR de NVFP4 es uniforme en 21,8 dB (GDN, atención completa, MLP y LM Head), frente a 26,2 dB en GDN para Q4_K_M o 32,2 dB para Q5_K_M. No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 13,46 GiB para las 64 capas y la LM Head NVFP4 (1.203 tensores), más 2,0–2,4 GiB de scratch de prefill, estado GDN, caché KV y reserva; total aproximado de 15,5–16 GiB en GPU.
- Embedding de tokens en BF16 (2,37 GiB) alojado en RAM del host con paginación bloqueada.
- Proyector de visión: 888 MiB adicionales, cargados bajo demanda con `--vision`.
- GPU recomendada: 24–32 GB Blackwell (RTX 5090, RTX Pro Blackwell) o 2× 16 GB con `--gpu-mode split`.
- No es compatible con GPUs no Blackwell: el formato exige sm_120 y Tensor Cores FP4 nativos.
- Opciones de despliegue: motor Basalt (Rust + CUDA); para llama.cpp, Ollama o LM Studio existe la variante GGUF `Scotland/Defender-1.0-27B-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defender-1.0-27B-Basalt (este) | 26,9B | 256K | Basalt v2 NVFP4, solo Blackwell | no disponible | Hugging Face, 0 descargas |
| Defender-1.0-27B (base) | 26,9B | 256K | safetensors F32 (100,2 GiB) | no disponible | Hugging Face (blackboxai-org) |
| Defender-1.0-27B-GGUF | 26,9B | 256K | GGUF (Q4_K, Q5_K, Q6_K, Q8_0) | no disponible | Hugging Face (Scotland) |
| Qwen3.8-27B | 27B | no disponible | safetensors | no disponible | Hugging Face (Qwen) |

La comparación relevante es interna a la familia: el paquete NVFP4 ocupa 16,74 GiB frente a los 100,2 GiB del F32 y ofrece menor fidelidad que las cuantizaciones GGUF Q5_K_M o superiores, a cambio de aprovechar Tensor Cores FP4 y reducir el espacio en disco. No se dispone de datos de benchmarks que permitan comparar capacidad con modelos de la misma categoría.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no puede asumirse uso comercial sin verificar la licencia del modelo base `blackboxai-org/defender-1.0-27b`.
- El formato Basalt v2 requiere el motor Basalt y una GPU NVIDIA Blackwell sm_120; no funciona en A100, H100 ni GPUs anteriores.
- La cuantización NVFP4 presenta un RMSE relativo del 8,13% y un SQNR de 21,8 dB, inferior al de GGUF Q4_K_M en el componente GDN (26,2 dB); puede degradar tareas sensibles a precisión.
- Riesgo de alucinación inherente a modelos de 27B, especialmente en razonamiento de seguridad donde una conclusión errónea puede tener consecuencias.
- El modelo está especializado en seguridad defensiva y reproducción de vulnerabilidades; su uso ofensivo o fuera de sandbox aislado no está validado y puede ser riesgoso.
- Idiomas soportados no declarados; no hay garantía de calidad en castellano u otras lenguas distintas del inglés.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-13); no hay evidencia de validación comunitaria.
- El embedding BF16 reside en RAM del host, por lo que el rendimiento depende del ancho de banda PCIe y de la configuración de memoria paginada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scotland/Defender-1.0-27B-Basalt
- Modelo base: https://huggingface.co/blackboxai-org/defender-1.0-27b
- Variante GGUF: https://huggingface.co/Scotland/Defender-1.0-27B-GGUF
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
