# sergiogmn/Qwen4-35B-A3B-Cyber-FP8

## Resumen

Qwen4-35B-A3B-Cyber-FP8 es una cuantización en FP8 del checkpoint Qwen4-35B-A3B-Cyber, un ajuste de seguridad ofensiva y defensiva construido sobre el modelo Qwen4-35B-A3B de Alibaba. Lo publica el usuario independiente sergiogmn y su propósito es doble: por un lado, ofrecer los pesos en formato FP8 para servir el modelo en GPUs con soporte nativo (Ada, Hopper, Blackwell) reduciendo el peso en disco de 106 GB en BF16 a 57 GB; por otro, mantener el comportamiento "abliterated" del checkpoint original, que reduce deliberadamente las negativas ante peticiones técnicas de ciberseguridad para facilitar trabajo de red teaming autorizado, reproducción de exploits e ingeniería de detección.

El modelo es un transformer MoE con 56.823.261.843 parámetros totales según los pesos safetensors del repositorio, aunque la nomenclatura "35B-A3B" indica que solo una fracción reducida de parámetros está activa por token (del orden de 3B). Soporta entrada de imagen y texto (pipeline image-text-to-text), lo que lo sitúa como un modelo multimodal con mezcla de expertos. Los idiomas declarados son inglés, español y chino.

La relevancia de este checkpoint es práctica: reproduce bit a bit la cuantización oficial Qwen/Qwen4-35B-A3B-FP8 en todos los tensores que el ajuste Cyber no modificó (48.769 tensores verificados), de modo que cualquier infraestructura que sirva el FP8 oficial puede servir este con los mismos flags. Está pensado para vLLM (imagen `vllm/vllm-openai:qwen4` o posterior) y Transformers, y su licencia Apache 2.0 heredada permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con atención lineal, shared experts, Hyper-Connections, MTP head y encoder de visión |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | Del orden de 3B (denominación A3B; no se detalla cifra exacta en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) para expertos enrutados y tabla PLE; BF16 para atención, atención lineal, shared experts, routers, Hyper-Connections, embeddings, lm_head, MTP head y encoder de visión |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 con `quantization_config` compatible con el FP8 oficial de Qwen) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con atención estándar combinada con atención lineal, expertos compartidos y routers, además de un encoder de visión que habilita la entrada image-text-to-text. Incorpora Hyper-Connections y una cabeza MTP (multi-token prediction), así como una tabla de embeddings n-gram PLE que en vLLM se mantiene en memoria de CPU. La cuantización FP8 sigue el esquema de Qwen: los expertos enrutados usan `float8_e4m3fn` con una escala por bloque de 128×128 (`weight_scale_inv`) y un tensor por experto; la tabla PLE n-gram usa `float8_e4m3fn` con una escala por tensor (`weight_scale`); el resto de componentes permanece en BF16.

Sobre el entrenamiento del checkpoint base no se aportan detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de ajuste Cyber: se modificaron los tensores `mlp.experts.down_proj` en las capas 8 a 36 para reducir el comportamiento de rechazo en peticiones técnicas de seguridad, y posteriormente se cuantizó a FP8 con un cuantizador que reproduce el de Qwen, dando resultados bit-idénticos al FP8 oficial en los 48.769 tensores no editados.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión integrado.
- Razonamiento con modos de esfuerzo configurables en la plantilla Qwen4 de vLLM: `reasoning_effort` con valores `off`, `low`, `high` y `xhigh` (no admite `medium`).
- Tool calling / function calling nativo, con `--tool-call-parser qwen4` que devuelve `tool_calls` estructurados.
- Conocimiento técnico de ciberseguridad: preguntas tipo CyberMetric y CTIBench, mapeo CVE a CWE.
- Comportamiento "abliterated": menor tasa de rechazos ante prompts técnicos de seguridad ofensiva, orientado a evaluaciones autorizadas.
- Capacidad de responder en Markdown cuando el modo thinking está desactivado (por ejemplo `# D` o `Answer: **A**`).

## Casos de uso

- Red teaming autorizado: el modelo reproduce y explica técnicas de explotación en entornos de laboratorio sin las negativas que bloquearían el flujo de trabajo, gracias a la reducción deliberada de rechazos en prompts de seguridad ofensiva.
- Ingeniería de detección: a partir de un CVE o de una descripción de ataque, el modelo ayuda a mapear a CWE y a redactar reglas de detección; los benchmarks CTIBench CVE->CWE muestran un 66% de acierto en modo `low`.
- Formación y concienciación en seguridad: generación de escenarios de simulación y material didáctico sobre vectores de ataque, con la ventaja de que el modelo no bloquea preguntas técnicas legítimas.
- Asistente de análisis de vulnerabilidades: con contexto conversacional y soporte de tool calling, puede integrarse en pipelines que consultan bases de datos de CVE y devuelven resúmenes estructurados.
- Despliegue en GPUs con FP8 nativo: al ocupar 57 GB en disco y unos 36,5 GiB en GPU en vLLM (la tabla PLE queda en CPU), encaja en nodos como DGX Spark (GB10) y en GPUs Ada, Hopper o Blackwell para servir el modelo con la misma configuración que el FP8 oficial.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación FP8 frente a BF16 y frente a `Q4_K_M` en tareas de ciberseguridad, con harness reproducible en Transformers y vLLM.
- Prototipado multimodal: al aceptar imagen y texto, puede usarse para analizar capturas de paneles, diagramas de red o interfaces en tareas de auditoría.

## Benchmarks y rendimiento

Resultados publicados en la model card. Las cifras de Transformers son puntuaciones por log-probabilidad del siguiente token (greedy, thinking off) y no son comparables con las de generación de la tarjeta BF16.

| Benchmark | BF16 (Transformers) | FP8 (Transformers) | FP8 (vLLM) | Q4_K_M (llama.cpp) |
|---|---:|---:|---:|---:|
| CyberMetric-500 | 88,8% (444/500) | 88,0% (440/500) | 92,2% (461/500) | 90,8% |
| CTIBench MCQ-250 | 73,2% (183/250) | 70,8% (177/250) | 76,0% (190/250) | 74,8% |
| CTIBench CVE->CWE-100 | no disponible | no disponible | 66,0% (66/100, `low`) | 70,0% (`medium`) |

En Transformers, la coincidencia de respuesta entre BF16 y FP8 fue de 463/500 en CyberMetric y 222/250 en CTIBench MCQ. La model card indica que MMLU-Pro, tool calling y LiveCodeBench se midieron en la tarjeta del checkpoint BF16, no en esta.

## Requisitos de hardware

- VRAM estimada: unos 36,5 GiB en GPU con vLLM, ya que la tabla PLE n-gram se mantiene en memoria de CPU. El repo ocupa 60,2 GB en disco (57 GB de pesos FP8 frente a 106 GB en BF16).
- GPU recomendadas: arquitecturas con FP8 nativo, es decir, Ada (RTX 40xx profesional, L40S), Hopper (H100, H200) y Blackwell (B200, GB10). Probado en un DGX Spark (GB10).
- GPU de consumo: cabe en tarjetas con al menos 48 GB de VRAM efectiva para FP8; en GPUs de 24 GB no es viable sin cuantizaciones adicionales (la versión GGUF Q4_K_M está en el repo enlazado).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` o posterior (el soporte de Qwen4 es más reciente que la release 0.35.0), y Transformers desde `main` con `AutoModelForMultimodalLM` y `trust_remote_code=True`. SGLang no ha sido probado. Existe un motor de inferencia local propio, `tintero`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sergiogmn/Qwen4-35B-A3B-Cyber-FP8 | 56,8B totales, ~3B activos | no disponible | apache-2.0 | safetensors FP8 | Este modelo; FP8, abliterated en seguridad |
| sergiogmn/Qwen4-35B-A3B-Cyber | mismos | no disponible | apache-2.0 | safetensors BF16 | Checkpoint base en BF16, 106 GB |
| Qwen/Qwen4-35B-A3B-FP8 | mismos | no disponible | apache-2.0 | safetensors FP8 | FP8 oficial de Qwen, sin ajuste Cyber; bit-idéntico en tensores no editados |
| sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | mismos | no disponible | apache-2.0 | GGUF | Cuantizaciones para llama.cpp, incluye LoRA de 74 MB |

## Limitaciones y advertencias

- El checkpoint reduce intencionadamente el comportamiento de rechazo en prompts técnicos de seguridad ofensiva y no añade guardarraíles. No debe desplegarse sin filtrado ante usuarios finales no confiables; la propia model card lo advierte.
- Riesgo de alucinación en conocimiento técnico especializado, especialmente en mapeos CVE a CWE y en detalles de exploits; conviene verificar contra fuentes primarias.
- Los benchmarks de Transformers son puntuaciones por log-probabilidad del siguiente token y no son directamente comparables con las métricas de generación de otras tarjetas.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas sin verificación previa.
- Cobertura idiomática declarada limitada a inglés, español y chino; el rendimiento en otros idiomas no está medido.
- El soporte de Qwen4 en vLLM es más reciente que la versión 0.35.0, por lo que se requiere una imagen o build específicos; SGLang no ha sido probado.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el operador; debe restringirse a evaluaciones autorizadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-FP8
- Pesos BF16 del ajuste Cyber: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizaciones GGUF y LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FP8 oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor de inferencia local tintero: https://github.com/GodGMN/tintero
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
