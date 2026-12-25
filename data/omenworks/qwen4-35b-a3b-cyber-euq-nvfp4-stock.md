# OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock

## Resumen

OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock es una cuantización NVFP4 de 4,50 bpw del modelo sergiogmn/Qwen4-35B-A3B-Cyber, un modelo MoE de la familia Qwen4 orientado a ciberseguridad, red-teaming y tareas de texto e imagen. La publicación corre a cargo de OmenWorks y se ha construido con Eureka Quant (EUQ v2.1) en formato compressed-tensors W4A16 con layout vLLM de expertos sin fusionar.

El modelo base tiene 35B parámetros totales y 3B activos (Moe de 40 expertos por capa, gate_proj/up_proj compartidos en grupos de fusión). La cuantización preserva en BF16 las capas sensibles (PLE, mtp, visual, embeddings, lm_head, gates de router e in_proj_a/b) y deja 30.970 matrices cuantizadas con un SQNR ponderado de 22,325 dB. Está pensado para desplegarse en vLLM sobre GPUs de 32–80 GiB con 64+ GiB de RAM de host.

Es relevante porque permite ejecutar un MoE de 35B con ventana de contexto larga en hardware de gama alta de consumo o servidor medio, manteniendo el pipeline image-text-to-text y la capacidad de red-teaming del modelo original, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), 40 expertos por capa, con capas PLE, MTP, vision y hyper_connection |
| Parametros totales | 35B (según nombre del modelo; 33,62B parámetros en matrices cuantizadas) |
| Parametros activos | 3B (según nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 compressed-tensors (4,50 bpw), con capas sensibles en BF16 |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, compressed-tensors, 65,4 GB en repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 40 expertos por capa, proyecciones gate_proj/up_proj compartidas por grupos de fusión (10.290 escalas globales compartidas) y atención completa con QKV fusionado. Incluye módulos PLE (38,19 GiB en BF16 para lookup en CPU), MTP (1,60 GiB), vision (0,83 GiB) e hyper_connection, que se mantienen en precisión completa para evitar degradación.

La cuantización la realiza Eureka Quant v2.1 calibrada con estadísticas RMS de activación por canal en BF16 completo a partir de Qwen4-35B-A3B-Cyber-imatrix.gguf (66.048 tokens, 20.634 vectores RMS). Se cuantizaron 30.970 matrices con SQNR ponderado de 22,325 dB y no ponderado de 21,557 dB; se verificó la dequantización por SHA-256 con error máximo absoluto de 2,38e-07. No se dispone de datos sobre el proceso de entrenamiento del modelo base (composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto, razonamiento, código y matemáticas.
- Entrada de imagen y texto (pipeline image-text-to-text), con módulo de visión habilitado.
- Modo de razonamiento con etiquetas think.
- Soporte de tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües en inglés, español y chino.
- Orientación a ciberseguridad, red-teaming y evaluación de seguridad ofensiva.
- Variante abliterated (sin rechazo de contenido), útil para auditoría de seguridad.

## Casos de uso

- Auditoría de seguridad en pipelines CI/CD: ejecutar el modelo en modo abliterated para generar pruebas de penetración, payloads de fuzzing y análisis de vulnerabilidades en entornos controlados.
- Red-teaming automatizado de sistemas LLM: usar sus capacidades de razonamiento y tool calling para generar baterías de prompts adversarios y evaluar la robustez de otros modelos.
- Asistente de análisis de código y revisión de seguridad: integración en vLLM para consultas sobre código con licencia Apache 2.0 y despliegue en GPUs de 32–48 GiB.
- Atención al cliente multilingüe: conversaciones multi-turno en inglés, español y chino con entrada de imágenes (capturas de pantalla, documentos).
- Análisis de capturas y documentos: el módulo de visión permite extraer y razonar sobre información de imágenes en flujos de soporte técnico.
- Investigación en alineamiento y seguridad: servir el modelo con vLLM para estudiar comportamiento sin rechazo y evaluar riesgos de desinformación.
- Despliegue en Apple Silicon: el tamaño (60,86 GiB) cabe en equipos con 96 GiB de memoria unificada para desarrollo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,22 GiB de pesos centrales en GPU + 38,19 GiB de PLE en CPU (BF16). Se recomienda GPU de 32–80 GiB con 64+ GiB de RAM de host.
- GPUs recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 48 GB.
- No cabe en GPU de consumo de 24 GiB (RTX 3090/4090); existe la variante EUQ-12G (14,65 GiB GPU + 10,13 GiB ple_q4) para ese caso.
- Apple Silicon: 96 GiB o más de memoria unificada.
- Opciones de despliegue: vLLM (con soporte Qwen4MoeForConditionalGeneration), según el autor; llama.cpp/Ollama no está indicado en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock | 35B (3B activos) | no disponible | NVFP4 W4A16, 4,50 bpw | Apache 2.0 | Hugging Face |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B (3B activos) | no disponible | BF16 (base) | Apache 2.0 | Hugging Face |
| OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-12G | 35B (3B activos) | no disponible | cuantizado 12G | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede producir contenido sensible sin rechazo; requiere filtros y supervisión en producción.
- Riesgo de alucinación inherente a modelos de 35B con cuantización de 4,50 bpw; el SQNR de 22,325 dB indica pérdida de precisión moderada.
- La cuantización solo está soportada en vLLM con Qwen4MoeForConditionalGeneration; no se garantiza compatibilidad con llama.cpp u otros runtimes.
- No cabe en GPUs de 24 GiB; requiere hardware de gama alta.
- No hay información sobre longitud de contexto, tokens de entrenamiento ni benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (sergiogmn) y conviene verificar sus términos.
- Uso dual (ciberseguridad ofensiva): debe restringirse a entornos autorizados.

## Enlaces

- Hugging Face: https://huggingface.co/OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Variante 12G: https://huggingface.co/OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-12G
