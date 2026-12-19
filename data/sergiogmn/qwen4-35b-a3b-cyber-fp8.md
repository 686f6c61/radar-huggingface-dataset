# sergiogmn/Qwen4-35B-A3B-Cyber-FP8

## Resumen

Qwen4-35B-A3B-Cyber-FP8 es la version cuantizada en FP8 del modelo Qwen4-35B-A3B-Cyber, un checkpoint derivado del Qwen4-35B-A3B de Qwen con edicion de comportamiento (abliteration) orientada a ciberseguridad y red-teaming. El modelo original es un transformer MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento y vision.

Esta variante FP8 reduce el peso en disco de 106 GB (BF16) a 57 GB, manteniendo el mismo layout de tensores, nombres y `quantization_config` que el checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, por lo que es compatible con las mismas herramientas de despliegue (vLLM, SGLang, Transformers). La cuantizacion solo afecta a los expertos enrutados y a la tabla de embeddings n-gram (PLE); el resto de componentes permanece en BF16.

Su relevancia radica en que ofrece un modelo de ciberseguridad con rechazo reducido para evaluaciones autorizadas, reproducible con el mismo pipeline que el modelo oficial y desplegable en GPUs con soporte nativo FP8 (Ada, Hopper, Blackwell) con una huella de memoria notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atencion lineal y Hyper-Connections |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub) |
| Parametros activos | aproximadamente 3B (por la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) en expertos enrutados y tabla PLE; BF16 en el resto. Existen GGUF (Q4_K_M) en el repo hermano |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE del checkpoint base Qwen/Qwen4-35B-A3B, con expertos enrutados, expertos compartidos, routers, atencion lineal, Hyper-Connections, embeddings, `lm_head`, cabeza MTP y encoder de vision. La variante Cyber aplica abliteration sobre el modelo base para reducir el comportamiento de rechazo en prompts tecnicos de seguridad ofensiva, sin anadir guardrails adicionales.

La cuantizacion FP8 reproduce el esquema del checkpoint oficial: los expertos enrutados se almacenan en `float8_e4m3fn` con una escala por bloque de 128x128 (`weight_scale_inv`), y la tabla PLE n-gram en `float8_e4m3fn` con una escala por tensor (`weight_scale`). El resto de tensores permanece en BF16. Segun el autor, en los tensores no editados por la modificacion Cyber la salida es bit-identica a Qwen/Qwen4-35B-A3B-FP8 (48.769 tensores verificados); solo difieren los `mlp.experts.down_proj` de las capas 8:36, cuantizados con el mismo metodo. No se dispone de datos sobre el numero de tokens de entrenamiento ni de la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (con `reasoning_effort` configurable: off, low, high, xhigh en vLLM).
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Conocimiento tecnico de ciberseguridad: CyberMetric, CTIBench, mapeo CVE a CWE.
- Soporte de tool calling / function calling con `--tool-call-parser qwen4` en vLLM.
- Capacidad para agentes y razonamiento multi-paso, con la advertencia de que el rechazo reducido aumenta la susceptibilidad a inyeccion de prompts en salidas de herramientas no confiables.
- Multilingue en ingles, espanol y chino.
- Comportamiento de rechazo reducido en prompts tecnicos de seguridad ofensiva para evaluaciones autorizadas.

## Casos de uso

- Evaluaciones de seguridad autorizadas: el modelo responde a prompts tecnicos de explotacion y reproduccion de vulnerabilidades sin rechazos falsos, adecuado para laboratorios y pentesting con alcance definido.
- Ingenieria de deteccion: generacion y refinado de reglas, firmas y consultas de deteccion a partir de descripciones de tecnicas de ataque, apoyandose en su conocimiento de CTIBench y CVE/CWE.
- Analisis de vulnerabilidades: clasificacion de CVE a CWE y resumen tecnico de avisos de seguridad, con soporte multilingue (en, es, zh) para equipos internacionales.
- Simulaciones de laboratorio: generacion de escenarios de ataque controlados y material de formacion para equipos de red team, con la advertencia de no exponerlo a usuarios finales no confiables.
- Asistentes agenticos con tool calling: integracion en harnesses que invocan herramientas mediante `tool_calls`, siempre que se aplique delimitacion estricta (spotlighting) de las salidas no confiables para mitigar la inyeccion de prompts.
- Analisis multimodal de capturas y diagramas: interpretacion de imagenes tecnicas (diagramas de red, capturas de paneles) junto con texto, gracias a su pipeline image-text-to-text.
- Despliegue en infraestructura con FP8 nativo: servir el modelo en GPUs Ada/Hopper/Blackwell con vLLM o SGLang reutilizando los mismos flags que el checkpoint oficial, con menor huella de memoria (36,5 GiB en GPU con vLLM).

## Benchmarks y rendimiento

Resultados publicados por el autor (Transformers, greedy, thinking off, respuesta A-D por log-probabilidad):

| Benchmark | BF16 | FP8 | Misma respuesta |
|---|---:|---:|---:|
| CyberMetric-500 | 88,8% (444/500) | 88,0% (440/500) | 463/500 |
| CTIBench MCQ-250 | 73,2% (183/250) | 70,8% (177/250) | 222/250 |

Resultados con vLLM (DGX Spark GB10, greedy):

| Benchmark | FP8 (vLLM) | Q4_K_M (llama.cpp, tarjeta BF16) |
|---|---:|---:|
| CyberMetric-500 (thinking off) | 92,2% (461/500) | 90,8% |
| CTIBench MCQ-250 (thinking off) | 76,0% (190/250) | 74,8% |
| CTIBench CVE->CWE-100 | 66,0% (66/100, low) | 70,0% (medium) |

Evaluacion de inyeccion de prompts en SPDE (952 casos, reasoning off, Q4_K_M): tasa de seguimiento de inyeccion del 18,4% sin defensa frente al 4,6% del base Qwen4-35B-A3B; con aviso en system prompt baja al 2,3%; con spotlighting baja al 0,2%, igualando al modelo base. Los resultados de MMLU-Pro, tool calling y LiveCodeBench se midieron en la tarjeta BF16 y no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada: 36,5 GiB en GPU con vLLM (la tabla PLE n-gram se mantiene en memoria CPU); el repo completo ocupa 60,2 GB en disco.
- GPU recomendadas: GPUs con FP8 nativo (Ada, Hopper, Blackwell), como L40S, H100 o B200; el autor probo en DGX Spark (GB10).
- No cabe en GPUs de consumo con 24 GB en FP8; para ese rango existen las cuantizaciones GGUF (Q4_K_M) del repo hermano.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o build posterior, con `--reasoning-parser qwen4` y `--tool-call-parser qwen4`), Transformers desde `main` (`AutoModelForMultimodalLM`, `trust_remote_code=True`). SGLang no ha sido probado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CyberMetric-500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-FP8 | 56,8B totales / ~3B activos | no disponible | 88,0% (Transformers) / 92,2% (vLLM) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Cyber (BF16) | 56,8B totales / ~3B activos | no disponible | 88,8% (Transformers) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

El checkpoint oficial Qwen4-35B-A3B-FP8 comparte layout y configuracion de cuantizacion, pero no incorpora la edicion Cyber de reduccion de rechazos. Las cuantizaciones GGUF del modelo Cyber se ofrecen en un repo separado para entornos sin FP8 nativo.

## Limitaciones y advertencias

- El rechazo reducido (abliteration) aumenta la tasa de seguimiento de inyeccion de prompts en salidas de herramientas no confiables (18,4% sin defensa frente al 4,6% del base); es obligatorio aplicar spotlighting o delimitacion estricta de entradas no confiables en harnesses agenticos.
- No debe desplegarse sin filtrado a usuarios finales no confiables.
- Riesgo de alucinacion y de respuestas erroneas en conocimiento tecnico especializado; los benchmarks publicados son de opcion multiple y no cubren generacion abierta.
- La cuantizacion FP8 introduce una ligera perdida de precision frente a BF16 (por ejemplo, 70,8% frente a 73,2% en CTIBench MCQ-250 en Transformers).
- El soporte en vLLM requiere una version posterior a 0.35.0 (imagen `vllm/vllm-openai:qwen4` o build posterior); SGLang no ha sido probado.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base; no se detallan restricciones adicionales de uso comercial en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-FP8
- Pesos BF16: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizaciones GGUF y LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Motor de inferencia local (tintero): https://github.com/GodGMN/tintero
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Dataset SPDE: https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
