# V3sr/Ling-3.3-flash-chonk-GGUF

## Resumen
Ling-3.3-flash-chonk-GGUF es una cuantización en formato GGUF del modelo Ling-3.3-flash, desarrollado originalmente por inclusionAI. Esta variante, publicada por V3sr el 25 de diciembre de 2026, aplica una estrategia de cuantización mixta (IQ2_XS o IQ2_M con un tronco en Q6p) pensada para ejecutar un modelo MoE de 564.000 millones de parámetros totales en hardware de consumo, como una única GPU RTX 3090 o 4090 de 24 GB.

El modelo base emplea la arquitectura bailingmoe3, descrita en la model card como MoE con 560B de parámetros totales y 25B activos por token, e incorpora mecanismos KDA, MLA y un indexador CSA k-pool. La cuantización reduce el tronco (attention densa, SSM, expertos compartidos, capas densas, embeddings y lm_head) de 30,56 GiB en BF16p a unos 12,9 GiB, reservando expertos en IQ2 para que el runtime pueda cachearlos dinámicamente.

Es relevante ahora porque demuestra que un MoE de escala frontier, bajo licencia MIT, puede desplegarse localmente con chonk.cpp usando volcado parcial de expertos a RAM o NVMe, con un rendimiento medido de hasta ~14 t/s en decodificación y ~107 t/s en prefill sobre una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE) con KDA, MLA y CSA k-pool indexer |
| Parametros totales | 564.013.730.368 (560B según model card) |
| Parametros activos | 25B (según model card) |
| Longitud de contexto | No especificado en la model card; el comando de ejemplo usa -c 32768 |
| Tipos de cuantizacion | IQ2_XS-Q6p, IQ2_M-Q6p (tronco Q6_K/Q8_0/F32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento
El modelo base Ling-3.3-flash utiliza la arquitectura bailingmoe3, un transformer con mezcla de expertos (MoE) de 560B de parámetros totales y 25B activos. Según la model card, incorpora mecanismos KDA (atención con decodificación/atención específica del autor), MLA (multi-head latent attention) y un indexador CSA k-pool. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La cuantización de V3sr emplea una estrategia mixta: IQ2_XS o IQ2_M para los expertos y un tronco en Q6p (mezcla de Q6_K, Q8_0 y F32). El tronco incluye atención densa, ssm_f_a, ssm_g_a, expertos compartidos, capas densas 0..3, embeddings y lm_head en Q6_K; attn_k_b y attn_v_b en Q8_0; y normas, routers, indexer.*, indexer_compressor_*, ssm_beta, attn_gate, ssm_conv1d_*, ssm_dt y ssm_a en F32. Incluye una imatrix de calibración (4 fragmentos de 512 tokens) y los pesos se distribuyen en 14 ficheros por cuantización.

## Capacidades
- Generación de texto conversacional (tag "conversational"), orientada a uso en chat e interfaces de texto.
- Razonamiento y matemáticas: no hay confirmación explícita en la información disponible.
- Generación de código: no confirmada explícitamente; las capacidades de tool calling y function calling no están documentadas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidad especial: decodificación con volcado de expertos a RAM/NVMe mediante chonk.cpp (modo HostTier y pinned RAM), y modo MoE puro con caché configurable (--moe-cache-mib).

## Casos de uso
- Inferencia local de un MoE de 560B en una RTX 3090 o 4090 de 24 GB: con -cmoe y --moe-cache-mib 7168, el modelo cabe con 23,2 GiB de VRAM y sin uso de NVMe en pinned RAM, permitiendo ejecutar un modelo de escala frontier en un equipo de sobremesa.
- Servidor de chat autoalojado para desarrolladores: usar llama-server con -ngl 99 y -c 32768 para atender conversaciones de hasta 32K tokens en local, con licencia MIT que permite uso comercial sin restricciones de redistribución.
- Investigación sobre cuantización extrema de MoE: el repo proporciona dos niveles IQ2_XS y IQ2_M con checksums SHA-256, útil para medir degradación de perplejidad frente a FP8 (pendiente de publicar por el autor).
- Despliegue con memoria híbrida en estaciones de 64 GB de RAM: el modo HostTier con --moe-cache-host-mib 49152 usa 53,7 GiB de RSS y NVMe Gen4, adecuado para entornos sin GPU de gran VRAM.
- Evaluación de estrategias de offload single-GPU: los datos de throughput del README permiten comparar pinned RAM (-ot) y decodificación con caché de expertos.
- Prototipado de pipelines de generación con endpoints compatibles: el repo tiene la tag endpoints_compatible, lo que facilita integrarlo en servicios HTTP locales tipo API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. El README solo incluye medidas de sistema:

| Setup | Prompt | Prefill (t/s) | Decode (t/s) |
|---|---|---:|---:|
| Pinned RAM | pp512 | 79,93 / 82,36 | 13,33 / 14,27 |
| -ot | pp512 | 14,36 | 8,95 |
| Pinned RAM | pp4096 | 107,25 | 13,43 |
| -ot | pp4096 | 54,75 | 10,57 |
| HostTier cold | pp512 | 32,39 | 7,32 |
| HostTier warm | pp512 | 33,40 | 9,12 |

Hardware: 1x RTX 3090 (24 GB, PCIe 4.0 x16) con chonk.cpp build 1fba03f; HostTier en escritorio con 64 GB de RAM y NVMe Gen4.

## Requisitos de hardware
- VRAM en inferencia: ~23,2 GiB para IQ2_XS-Q6p en modo pinned RAM; el tronco ocupa unos 12,9 GiB, dejando más de 10 GiB para caché de expertos, contexto y runtime.
- GPUs recomendadas: RTX 3090 o RTX 4090 (24 GB) en configuración single-GPU; para HostTier, PC con 64 GB de RAM y NVMe Gen4.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantización IQ2_XS-Q6p o IQ2_M-Q6p (no se garantiza en GPUs de menos de 24 GB).
- Opciones de despliegue: chonk.cpp (llama-server) con -cmoe, -lm none, --moe-cache-mib 7168 y -ngl 99. Otros motores GGUF (llama.cpp, Ollama, vLLM, TGI) no están confirmados en la información disponible.
- Latencia y throughput: aproximadamente 14 t/s de decodificación y 107 t/s de prefill en pinned RAM con pp4096 sobre RTX 3090; ~9 t/s de decodificación y ~33 t/s de prefill en HostTier warm.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de información sobre modelos alternativos de la misma familia o categoría en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.3-flash-chonk-GGUF (IQ2_XS-Q6p) | 564B totales / 25B activos | no disponible (ej. -c 32768) | hasta 14,27 t/s decode; 107,25 t/s prefill (RTX 3090) | MIT | GGUF |
| inclusionAI/Ling-3.3-flash (base) | 564B totales / 25B activos | no disponible | no disponible | MIT | no disponible |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Cuantización IQ2 extrema: la precisión se reduce a 2 bits por peso en los expertos; el propio autor indica que aún no ha medido el KLD medio de IQ2_XS-Q6p frente a FP8, por lo que la degradación de calidad no está cuantificada.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), lo que impide validar el rendimiento cognitivo real del modelo.
- La calibración de la imatrix se realizó con solo 4 fragmentos de 512 tokens (2048 tokens en total), una muestra reducida que puede sesgar la cuantización.
- Idiomas soportados no declarados: el comportamiento multilingüe no está garantizado.
- Riesgo de alucinación inherente a modelos generativos no cuantificado; no hay advertencias específicas del autor.
- El modelo DSpark asociado presenta una tasa de aceptación baja según el autor, pendiente de corrección, aunque no afecta directamente a esta cuantización.
- Licencia MIT: permite uso comercial y redistribución sin restricciones, pero conviene conservar el aviso de copyright y la licencia en derivados.
- Requiere hardware de al menos 24 GB de VRAM o un sistema con 64 GB de RAM y NVMe Gen4 para el modo HostTier; no funciona en GPUs consumer de menor capacidad.
- Los 14 splits deben descargarse completos en la misma carpeta y abrirse por 00001; los checksums SHA-256 permiten verificar la integridad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/V3sr/Ling-3.3-flash-chonk-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Colección de packs verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Variante DSpark: https://huggingface.co/V3sr/Ling-3.3-flash-dspark-chonk-GGUF
