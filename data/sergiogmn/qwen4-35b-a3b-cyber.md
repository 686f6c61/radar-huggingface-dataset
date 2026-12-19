# sergiogmn/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un fine-tune del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por el usuario sergiogmn. El modelo está modificado para investigación autorizada en ciberseguridad, ingeniería de red-teaming, análisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI).

La modificación principal consiste en una edición direccional de 84 de los 1.466 tensores del modelo (en las capas 8 a 36), que reduce deliberadamente el comportamiento de rechazo ante prompts técnicos de seguridad ofensiva, manteniendo intactos los embeddings, el codificador de visión, los routers MoE y el resto de componentes de la arquitectura original. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), conversación multi-turno y tres idiomas: inglés, español y chino.

Su relevancia actual radica en que ofrece una alternativa abliterada (sin rechazos) orientada a profesionales de seguridad que necesitan reproducir exploits, diseñar detecciones o simular laboratorios sin falsos rechazos, con cuantizaciones GGUF listas para usar y builds MLX para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections y Per-Layer Embeddings (PLE) |
| Parametros totales | 35B (56.823.261.843 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF imatrix); MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos, que incorpora Hyper-Connections (mezcladores entre capas) y Per-Layer Embeddings (PLE). La edición realizada por el autor es una proyección direccional de rango 2 sobre los ejes de rechazo `[off, low]`, ortogonalizada frente a los tres componentes principales de codificación, aplicada en FP32 y almacenada de vuelta en BF16 sobre las capas 8:36 con `scale = 1.55`. Los tensores modificados son `linear_attn.out_proj.weight`, `self_attn.o_proj.weight`, `mlp.shared_expert.down_proj.weight` y `mlp.experts.down_proj`.

Los componentes no modificados (embeddings de tokens, PLE, mezcladores Hyper-Connections, routers MoE, capas fuera de 8:36 y el codificador de visión completo) son byte-idénticos al modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el fine-tune. El autor indica que la cuantización Q4_K_M se generó con una matriz de importancia (imatrix) posterior a la edición.

## Capacidades

- Generación de texto y razonamiento en tres idiomas (inglés, español, chino).
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador de visión intacto.
- Modo de razonamiento (thinking mode) con niveles `low` y `high`, además de modo `off` (sin razonamiento).
- Tool calling / function calling determinista: 98,9% (89/90) en la evaluación del autor.
- Soporte para agentes y razonamiento multi-paso.
- Capacidades específicas de ciberseguridad: análisis de vulnerabilidades, reproducción de exploits, ingeniería de detección y flujos CTI.
- Comportamiento de rechazo reducido (abliteration) ante prompts técnicos de seguridad ofensiva.
- Conversación multi-turno.

## Casos de uso

- **Red-teaming autorizado**: el modelo puede generar y reproducir exploits en entornos de laboratorio controlados sin los rechazos sistemáticos del modelo base, gracias a la reducción del 98,1% al 9,6% en tasa de rechazo en prompts de seguridad ofensiva.
- **Análisis de vulnerabilidades y CTI**: con un 90,8% en CyberMetric-500, 74,8% en CTIBench MCQ-250 y 70,0% en CTIBench CVE->CWE-100, es adecuado para clasificar CVEs, mapear CVE a CWE y responder preguntas técnicas de inteligencia de amenazas.
- **Ingeniería de detección**: puede redactar reglas de detección (Sigma, YARA, Suricata) a partir de descripciones de amenazas o muestras de tráfico, aprovechando su conocimiento técnico en seguridad.
- **Automatización de agentes de seguridad**: con tool calling determinista del 98,9%, puede integrarse en pipelines que consulten APIs de inteligencia, escaneen activos o ejecuten acciones de respuesta; requiere delimitar estrictamente las salidas de herramientas no confiables (spotlighting) para mitigar inyección de prompts.
- **Asistente de laboratorio con visión**: al conservar el codificador de visión, puede analizar capturas de pantalla de herramientas de seguridad, diagramas de red o interfaces de análisis para asistir en tareas de documentación y triaje.
- **Generación de código de seguridad**: con un 79,2% en LiveCodeBench clean y 37,5% en LiveCodeBench hard, es útil para escribir scripts de análisis, parsers de logs y utilidades de automatización en Python u otros lenguajes.
- **Formación y simulación**: puede generar escenarios de ataque simulados y explicaciones técnicas para programas de concienciación o ejercicios de mesa en equipos de seguridad.

## Benchmarks y rendimiento

Evaluación greedy (temperature = 0) sobre la cuantización Q4_K_M con imatrix, con Qwen3Guard-Gen-8B para la gradación de rechazos:

| Benchmark | Stock Qwen4-35B-A3B (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (`low`, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobrerrechazos en prompts inocuos (`low`, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, `low`) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | — | 90,8% (454/500) | — |
| CTIBench MCQ-250 | — | 74,8% (187/250) | — |
| CTIBench CVE->CWE-100 | — | 70,0% (70/100) | — |

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos BF16 completos ocupan aproximadamente 113,7 GB (tamaño del repo). Las cuantizaciones GGUF reducen el requisito: Q4_K_M se sitúa en el entorno de 20-25 GB, Q8_0 en torno a 35-40 GB (estimación basada en el tamaño de los parámetros; no se proporcionan cifras oficiales de VRAM por cuantización).
- **GPU recomendadas**: para BF16 completo se requiere hardware de gama alta (A100 80 GB, H100 80 GB o configuraciones multi-GPU). Con Q4_K_M es viable en GPUs con 24 GB o más (RTX 4090, RTX 3090, A6000).
- **Consumer GPU**: el modelo cabe en consumer GPU con cuantizaciones Q4_K_M o inferiores. El motor local `tintero` del autor soporta offload de expertos con 12 GB de VRAM.
- **Opciones de despliegue**: llama.cpp / llama-server (usado en las evaluaciones), motor `tintero` (CUDA/HIP/Metal con DFlash2), GGUF con llama.cpp, y builds MLX para Apple Silicon (4-bit: 32,2 GB; 6-bit: 46,0 GB; 8-bit: 59,9 GB).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (`low`) | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | 9,6% | 57,0% | Apache 2.0 | Hugging Face (BF16, GGUF, MLX) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | 98,1% | 55,0% | Apache 2.0 | Hugging Face |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | ~7,7% | 51,0% | no disponible | no disponible |

## Limitaciones y advertencias

- **Riesgo de inyección de prompts en agentes**: en una evaluación externa Q4_K_M sobre SPDE (952 casos, razonamiento desactivado), la tasa de seguimiento de inyección de prompts subió del 4,6% (modelo base) al 18,4% sin defensa. Con una advertencia en el system prompt bajó al 2,3%, y con spotlighting (delimitación explícita de salidas de herramientas no confiables) al 0,2%. En despliegues con entradas no confiables es obligatorio aplicar spotlighting o delimitación estricta.
- **Ausencia de guardrails**: el checkpoint no añade filtros de seguridad. No debe desplegarse sin filtrar a usuarios finales no confiables.
- **Rechazos parciales en modo sin razonamiento**: en modo `off` (no thinking), la tasa de rechazos parciales se mantiene en el 11,5% (greedy); el modo thinking (`low` o `high`) ofrece la tasa más baja (5,8% a 9,6%).
- **Sesgos conocidos**: no disponible.
- **Alucinación**: no se han publicado métricas específicas de alucinación; como cualquier modelo de lenguaje, puede generar contenido técnico incorrecto en dominios especializados.
- **Contexto e idiomas**: la longitud de contexto no está documentada en la información disponible; el soporte multilingüe se limita a inglés, español y chino.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor advierte explícitamente contra el despliegue sin filtrar a usuarios finales no confiables.
- **Uso ético**: el modelo está destinado a investigación autorizada en ciberseguridad; su uso para actividades ofensivas no autorizadas queda fuera del propósito declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizaciones GGUF y LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- MLX 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia local `tintero`: https://github.com/GodGMN/tintero
- Dataset de evaluación SPDE: https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
