# sorax-ai/Qwen4-35B-A3B-Unbound-v2.0-W4A16-AutoRound-g64

## Resumen

Qwen4-35B-A3B-Unbound-v2.0-W4A16-AutoRound-g64 es una cuantización híbrida de precisión mixta publicada por sorax-ai sobre el modelo base nokeepai/Qwen4-35B-A3B-Unbound (v2.0, commit c1648b60). Se trata de un modelo de arquitectura Mixture of Experts (MoE) multimodal de la familia Qwen4 con pipeline image-text-to-text, orientado a razonamiento, generación de código y tool calling, en una variante "unbound" descrita por el autor como uncensored.

El objetivo de esta build es habilitar inferencia rápida y de alta fidelidad en GPUs NVIDIA Ampere o superiores (sm80+) que no pueden ejecutar las variantes oficiales BF16, FP8 o NVFP4. Para ello se cuantizan únicamente los 40 bloques MoE de expertos enrutados a INT4 simétrico con group_size=64 y escalas F16, manteniendo el resto de capas en BF16 bit a bit y los embeddings PLE en FP8 anclados en CPU. El resultado declarado permite cargar el modelo en 2× 24 GB con contexto completo de 393K tokens y decodificación especulativa MTP nativa.

Su relevancia radica en que elimina la barrera de hardware de las tarjetas Ampere (RTX 3090, A5000, A6000, A100) y de configuraciones de 32-48 GB, ofreciendo kernels MarlinExperts en vLLM con una degradación de precisión mínima según las métricas reportadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal con DeltaNet, expertos compartidos y MTP nativo |
| Parámetros totales | 35B según el nombre del modelo; recuento de parámetros sin verificar por Hugging Face |
| Parámetros activos | 3B según el nombre del modelo (A3B) |
| Longitud de contexto | 393.216 tokens (393K) |
| Tipos de cuantización | W4A16 INT4 simétrico (group_size=64, escalas F16) en expertos enrutados; BF16 en no-expertos; FP8 en PLE |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors (pack-quantized), kernels MarlinExperts para vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4 con bloques de atención, capas DeltaNet, expertos compartidos, torre de visión, embeddings y 31 tensores MTP (multi-token prediction) nativos. Esta build conserva los 1.258 tensores BF16 no-expertos bit a bit idénticos al modelo upstream, incluida la torre de visión y los tensores MTP, y cuantiza exclusivamente los 30.720 lineales de expertos enrutados (gate_proj, up_proj, down_proj de los 40 bloques MoE) con AutoRound de Intel usando los parámetros --group-size 64 --nsamples 512 --seqlen 2048 --iters 400 --low-gpu-mem. Los 128 tensores PLE se mantienen en FP8 anclados en memoria de CPU (19,074 GiB).

La calibración se realizó sobre 512 muestras de longitud completa (≥2.048 tokens) multi-dominio con 6.585 de 6.585 turnos de reasoning_content de agente preservados, alcanzando cobertura de 10.238 de 10.240 expertos enrutados (2 sin impactos) con una mediana de 52.594,5 impactos por experto. No se documentan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento con modo thinking activable o desactivable (reasoning_effort).
- Generación de código y tareas de programación multilingüe (validado con HumanEval y Aider Polyglot).
- Razonamiento matemático (validado con GSM8K).
- Capacidades multimodales de visión: pipeline image-text-to-text, con soporte de hasta 4 imágenes por prompt en la configuración de referencia.
- Soporte de tool calling y function calling con parser qwen4 en vLLM (--enable-auto-tool-choice).
- Soporte de agentes y razonamiento multi-paso, con turnos de reasoning_content preservados en la calibración.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Decodificación especulativa nativa mediante MTP (k=1) con index_share_for_mtp_iteration.
- Capacidad de contexto largo verificada con NIAH de 32K/64K (10/10) y ventana máxima de 393.216 tokens.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 393.216 tokens de contexto, permitiendo adjuntar historiales extensos y documentos de referencia sin truncar, con tool calling para consultar sistemas internos.
- Generación de código en producción: con soporte de tool calling y parser qwen4 en vLLM, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, aprovechando el rendimiento validado en HumanEval (97,56%).
- Agentes autónomos de múltiples pasos: el modo thinking y los 33/62 casos superados en Aider Polyglot discordant-62 lo hacen adecuado para agentes de edición de código y resolución de tareas con planificación intermedia.
- Despliegue en hardware Ampere de gama consumer: es la build diseñada específicamente para 2× RTX 3090 (48 GB) con contexto completo, por lo que encaja en laboratorios de investigación y equipos con GPUs no Blackwell que no pueden usar FP8 o NVFP4.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar hasta 4 imágenes por prompt, útil para extracción de información de capturas, formularios o diagramas combinada con razonamiento textual.
- Asistentes de razonamiento matemático y análisis cuantitativo: el rendimiento de 97,67% en GSM8K con thinking activado lo hace viable para tutoría y resolución de problemas con trazas de razonamiento.
- Evaluación de modelos descensurados en investigación: al ser una variante "unbound", sirve para estudiar el efecto de la cuantización W4A16 sobre modelos sin filtros de alineamiento en entornos controlados.
- Inferencia de alto rendimiento en vLLM con decodificación especulativa: los tensores MTP nativos permiten acelerar la generación en despliegues de producción con vLLM.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condición |
|---|---|---|
| HumanEval | 97,56% | Thinking activado, 2× RTX 3090 |
| GSM8K | 97,67% | Thinking activado, 2× RTX 3090 |
| Aider Polyglot (discordant-62) | 53,2% (33/62) | +11,3 pp sobre Unbound v1.4 W4A16 |
| Tool calling local | 55/55 casos superados | — |
| NIAH 32K/64K | 10/10 | — |
| Vision live requests | 10/10 | — |

No se han publicado resultados comparativos con otros modelos en la información disponible; los datos anteriores son los declarados por el autor de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,4 GiB por GPU en TP=2 (unos 24,8 GiB totales en GPU, con 23,632 GiB de payload estático) más 19,074 GiB de PLE FP8 anclados en CPU.
- GPU recomendadas: 2× RTX 3090 (probado, 48 GB), 2× RTX 4090 / A5000 / L4 (estimado, 48 GB), 1× RTX 5090 (estimado, 32 GB, con contexto 32K-64K plausible), 1× A6000 / 6000 Ada / L40S / A40 / A100 (estimado, 48-80 GB, alta concurrencia).
- Cabe en consumer GPU: sí, en 2× RTX 3090 (probado), 2× RTX 4090 (estimado) y 1× RTX 5090 (estimado). En 2× 16 GB (4080, 5080, 5060 Ti, A4000) es ajustado y puede requerir --enforce-eager o --language-model-only.
- RAM de sistema: se recomienda ≥32 GB, mínimo 24 GB para el PLE FP8 en CPU más el sistema operativo; verificado en un host de 128 GiB.
- No compatible con GPUs anteriores a Ampere (RTX 20xx, T4, P40), ni con llama.cpp o Apple Silicon (usar GGUF en su lugar).
- Opciones de despliegue: vLLM con kernels MarlinExperts (único entorno probado, build Qwen4, vLLM v0.1.dev26393+gf247de72b en la verificación); no probado en TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles. Se documenta una concurrencia de 1,03× en max_model_len=393216 con pool KV BF16 de 405.666 tokens y MTP (k=1) activo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sorax-ai/Qwen4-35B-A3B-Unbound-v2.0-W4A16-AutoRound-g64 | 35B totales, 3B activos | 393.216 | W4A16 INT4 en expertos, BF16 en no-expertos | Apache 2.0 | HF, solo vLLM Ampere+ |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16/FP8/NVFP4 oficial) | 35B totales, 3B activos | no disponible | BF16, FP8, NVFP4 | no disponible | HF, requiere hardware más moderno |
| Unbound v1.4 W4A16 | no disponible | no disponible | W4A16 | no disponible | HF; 11,3 pp inferior en Aider Polyglot |
| GGUF (alternativa para llama.cpp) | no disponible | no disponible | GGUF (varias) | no disponible | no disponible |

No se dispone de datos de benchmarks oficiales de nokeepai Qwen4-35B-A3B-Unbound ni de Unbound v1.4 W4A16 en la información proporcionada, salvo la referencia de mejora relativa en Aider Polyglot.

## Limitaciones y advertencias

- Requiere NVIDIA Ampere o superior (sm80+); no funciona en GPUs pre-Ampere ni en Apple Silicon. Para llama.cpp debe usarse una build GGUF distinta.
- Solo se ha probado con vLLM (build Qwen4) y kernels MarlinExperts; el soporte en TGI, Ollama u otros servidores no está validado.
- La cuantización W4A16 en expertos puede introducir degradación en tareas fuera del conjunto de calibración; los benchmarks reportados son del autor y no están verificados de forma independiente.
- El contexto máximo de 393.216 tokens consume casi toda la VRAM disponible en 2× 24 GB (concurrencia 1,03×); para concurrencia elevada hay que reducir max_model_len.
- La variante "unbound"/uncensored puede producir contenido sin filtros de seguridad; requiere evaluación de riesgo antes de uso en producción orientado al público.
- El recuento de parámetros "35B" y "3B activos" procede del nombre del modelo y no está verificado por Hugging Face; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Limitaciones de idioma derivadas del modelo base: idiomas principales en y zh; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no exonera de las obligaciones de seguridad y cumplimiento del uso concreto.
- Sesgos conocidos y riesgo de alucinación: no documentados específicamente en la información disponible; aplican los riesgos habituales de los modelos de lenguajeso.
- No se ha probado el uso de --kv-cache-dtype fp8 en Ada/Blackwell con esta cuantización, pese a ser una opción soportada por vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/sorax-ai/Qwen4-35B-A3B-Unbound-v2.0-W4A16-AutoRound-g64
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor del modelo base: https://nokeep.ai
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
