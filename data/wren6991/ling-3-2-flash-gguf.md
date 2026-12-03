# wren6991/Ling-3.2-Flash-GGUF

## Resumen

Ling-3.2-Air es un modelo multimodal de tipo image-text-to-text desarrollado por inclusionAI, con 127.486.405.600 parámetros totales y una arquitectura Mixture-of-Experts (MoE) híbrida con componentes de atención lineal. La ficha que nos ocupa no es el modelo original, sino la cuantización GGUF publicada por el usuario wren6991 bajo el identificador `wren6991/Ling-3.2-Flash-GGUF`, que empaqueta el modelo base `inclusionAI/Ling-3.2-air` en un único archivo de 79,6 GB más un proyector multimodal BF16 separado de 878 MB.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamaño en hardware con recursos limitados: el recetario de cuantización mixta Q4_K_XL reduce los pesos manteniendo los expertos enrutados en Q4_K/Q5_K y el resto de matrices en Q8_0, con embeddings y proyecciones críticas en BF16 y F32. La arquitectura declarada es `bailingmoe3`, con 42 capas transformer más un bloque MTP (multi-token prediction) que suma 43 bloques GGUF, 512 expertos enrutados con 8 activos y 1 experto compartido, lo que da 5,5B parámetros activos por token.

Es relevante ahora porque permite desplegar un modelo multimodal de ~124B en `llama.cpp` con soporte para entrada de imagen y vídeo, con licencia MIT y compatibilidad con endpoints, aunque exige una versión reciente de `llama.cpp` que incluya el soporte de `bailingmoe3` (PR #29151).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (MoE híbrido con atención lineal; 42 capas transformer + 1 bloque MTP) |
| Parámetros totales | 127.486.405.600 (~127,5B) |
| Parámetros activos | 5,5B (512 expertos enrutados, 8 activos, 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_XL (receta mixta: Q4_K, Q5_K, Q8_0, BF16, F32); proyector multimodal en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (938 tensores, 79,6 GB) + proyector multimodal GGUF BF16 (878 MB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con arquitectura `bailingmoe3`, que combina capas transformer con mecanismos de atención lineal (SSM/linear attention) y capas gated-MLA. La estructura tiene 42 capas transformer más un bloque MTP (multi-token prediction) en la capa 42, que en el GGUF se materializa como 43 bloques. El enrutamiento MoE usa 512 expertos enrutados con 8 activos por token y 1 experto compartido, lo que explica la relación entre los ~127,5B parámetros totales y los 5,5B activos.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El checkpoint original usa pesos FP8 (E4M3) con escalas de bloque 128×128, que GGUF no puede representar directamente; el cuantizador los convirtió primero a BF16 GGUF y después aplicó una pasada de `llama-quantize` con Q8_0 como tipo base y sobrescrituras por tensor para los expertos enrutados (Q4_K para `ffn_gate_exps`/`ffn_up_exps`, Q5_K para `ffn_down_exps`). Los embeddings de token, la salida, `ssm_beta`, `attn_gate` de las capas 5–41 y `nextn.eh_proj` se mantienen en BF16; normas, sesgos, kernels de convolución, puertas del router y escalares SSM en F32. La capa MTP 42 tiene `attn_gate` en Q8_0 y las siete capas gated-MLA (5, 11, 17, 23, 29, 35, 41) lo tienen en BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo thinking (`enable_thinking=true` en el template del modelo base).
- Entrada multimodal de imagen y vídeo mediante el proyector `mmproj-ling-3.2-air-BF16.gguf`.
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de plantilla de chat Jinja (`--jinja` en `llama-server`), lo que habilita tool calling y function calling a través del servidor compatible con endpoints.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no detalladas en la información disponible).
- Decodificación con MTP (multi-token prediction) integrada en la arquitectura.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Asistente conversacional multimodal en local: desplegado con `llama-server` y el proyector BF16, el modelo puede mantener conversaciones multi-turno con imágenes adjuntas, útil para prototipos de atención al cliente con capturas o documentos escaneados.
- Análisis de documentos e imágenes en pipelines internos: al aceptar image-text-to-text, se puede usar para extraer información de facturas, formularios o gráficos sin enviar datos a APIs externas, con la ventaja de la licencia MIT.
- Razonamiento asistido con modo thinking: para tareas de análisis que requieren cadena de razonamiento explícita (resúmenes técnicos, diagnóstico de errores), activando `enable_thinking=true` con los parámetros de muestreo recomendados (temperature=1.0, top_p=0.95, top_k=20).
- Servicio compatible con endpoints OpenAI: al ser `endpoints_compatible`, se puede exponer vía `llama-server` en el puerto 8085 y conectar clientes que esperan la API de chat completions, incluyendo tool calling mediante la plantilla Jinja.
- Investigación sobre cuantización MoE: el repo incluye un barrido KLD frente a Q8_0 en wikitext-2, lo que lo convierte en un caso de estudio para evaluar el impacto de recetas mixtas Q4_K/Q5_K/Q8_0 en modelos con 512 expertos.
- Evaluación de modelos multimodales bilingües en/zh: adecuado para experimentos académicos que necesiten un modelo abierto con licencia permisiva y soporte de imagen, sin depender de pesos propietarios.
- Despliegue en estaciones de trabajo con GPU de gran memoria: el archivo de 79,6 GB cabe en configuraciones con 80 GB de VRAM (A100 80GB, H100) y permite servir inferencia multimodal sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica un barrido de divergencia KL frente a una conversión Q8_0 del mismo checkpoint, medido con `llama-perplexity --kl-divergence` sobre `wikitext-2-raw/wiki.test.raw` con 16 chunks por longitud de contexto:

| Contexto | KLD media ↓ | KLD mediana | PPL Q4_K_XL | PPL Q8_0 | Ratio PPL | RMS Δp |
|---:|---:|---:|---:|---:|---:|---:|
| 512 | 0,0530 ± 0,0019 | 0,0164 | 4,480 | 4,384 | 1,0220 | 7,49% |
| 1024 | 0,0495 ± 0,0020 | 0,0117 | 4,300 | 4,255 | 1,0105 | 7,18% |
| 2048 | 0,0699 ± 0,0029 | 0,0156 | 6,374 | 6,391 | 0,9973 | 8,04% |
| 4096 | 0,0961 ± 0,0037 | 0,0152 | 10,136 | 10,286 | 0,9854 | 7,46% |

El autor advierte que la KLD media sube en contextos largos por una cola de tokens de alta divergencia (percentil 99,9 de KLD llega a 11,7 en 4096) mientras la mediana se mantiene en 0,011–0,016, y que la perplejidad es prácticamente igual a 512–2048 y ligeramente inferior a la baseline Q8_0 a 4096 en esta muestra. Los propios números se declaran indicativos por el tamaño reducido de la muestra (16 chunks por contexto).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF del modelo de lenguaje pesa 79,6 GB, más 878 MB del proyector multimodal BF16; se necesita al menos ~81 GB de memoria para cargar ambos, más overhead de contexto KV.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU que sumen ≥80 GB. No cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB en una sola unidad con esta cuantización.
- Despliegue: `llama.cpp` con soporte de `bailingmoe3` (PR #29151 o posterior). El autor proporciona comandos para `llama-server` con `--jinja` y, para visión, `--mmproj mmproj-ling-3.2-air-BF16.gguf`.
- Alternativas de despliegue como vLLM, TGI u Ollama no están documentadas en la información disponible para este GGUF concreto.
- Latencia y throughput: no disponibles. La arquitectura con 5,5B parámetros activos sugiere un coste de cómputo por token relativamente bajo frente a los 127,5B totales, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para Ling-3.2-Air en la información proporcionada, por lo que la comparación se limita a características estructurales. Alternativas de la misma categoría (MoE multimodal de gran tamaño) no están documentadas en el material disponible.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-Air (esta ficha, GGUF Q4_K_XL) | ~127,5B | 5,5B | no disponible | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `inclusionAI/Ling-3.2-air` y de los pesos originales.
- Requiere una versión reciente de `llama.cpp` con soporte de `bailingmoe3`; versiones anteriores no cargarán el modelo.
- La cuantización Q4_K_XL no es un tipo nativo de `llama.cpp`: es una receta mixta del autor, por lo que las herramientas que esperen tipos estándar pueden no reconocerla.
- El barrido KLD se basa en 16 chunks por contexto y el autor lo califica de indicativo; la cola de alta divergencia a 4096 tokens es un caveat para contextos largos.
- El contexto máximo no está especificado en la información disponible, lo que impide planificar despliegues con ventanas largas.
- El repo tiene 0 likes y 4567 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de inclusionAI.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/wren6991/Ling-3.2-Flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- PR de soporte `bailingmoe3` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/29151
