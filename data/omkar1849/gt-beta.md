# omkar1849/GT-Beta

## Resumen

GT-Beta (GhostTracer Security Analyst) es un modelo de lenguaje especializado en ciberseguridad desarrollado por Omkar para la plataforma GhostTracer. Se trata de un ajuste fino (fine-tune) del modelo base Qwen3-1.7B-Base de Alibaba Cloud, orientado a actuar como analista de seguridad automatizado en entornos de Security Operations Center (SOC). El modelo ingiere telemetría de seguridad estructurada en JSON (logs de pasarela web, intentos de autenticación, eventos de autorización, hallazgos de escáneres de vulnerabilidades) y produce evaluaciones conformes a un esquema con decisiones de triaje, evidencias extraídas y recomendaciones defensivas.

La arquitectura subyacente es la de Qwen3-1.7B-Base: un transformer causal con 28 capas, dimensión oculta de 2048, 16 cabezas de atención y 8 cabezas KV, con embeddings posicionales de hasta 32k tokens. Sobre esta base se aplicó QLoRA (cuantización 4-bit NF4 durante el entrenamiento) dirigido a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), y posteriormente se fusionaron los pesos LoRA en el modelo base mediante `peft.merge_and_unload()`, resultando en un checkpoint standalone en FP16 de aproximadamente 3,22 GB.

Su relevancia radica en la especialización vertical: un modelo pequeño (1.720.574.976 parámetros) que cabe en hardware de consumo y que está entrenado para tareas concretas de triaje de incidentes con salida estructurada y resistencia a inyección de prompts en campos de telemetría no confiables. No es un modelo de propósito general ni un foundation model entrenado desde cero, sino un derivado de pesos abiertos con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen3-1.7B-Base) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32k tokens (max position embeddings del modelo base) |
| Tipos de cuantización | Entrenamiento en 4-bit NF4 (QLoRA); checkpoint final en FP16; cuantizaciones posteriores (GGUF, etc.) no disponibles |
| Idiomas soportados | Inglés (principal); otros idiomas no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `model.safetensors`, ~3,22 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer causal con 28 capas, 2048 de dimensión oculta, 16 cabezas de atención, 8 cabezas KV, 128 de dimensión por cabeza y 32k embeddings posicionales máximos. La adaptación se realizó mediante QLoRA con la base cuantizada en 4-bit NF4, aplicando adaptadores de bajo rango sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Los pesos LoRA se fusionaron posteriormente en el modelo base, de modo que el checkpoint final no requiere PEFT ni código personalizado para su carga.

El entrenamiento siguió un currículo de dos etapas. La primera consistió en ajuste fino supervisado sobre registros canónicos de telemetría de ciberseguridad del dataset Sentinel AI Analyst V1, con enmascaramiento de pérdida en tokens de sistema y prompt (-100). La segunda etapa fue un entrenamiento de continuación con replay mixto sobre 1.000 ejemplos: 800 de telemetría de seguridad estructurada V1, 200 de identidad y atribución de GT-Beta y 110 de validación mixta. Se entrenó durante 2 épocas (500 pasos de optimizador, 2.000 microbatches) con AdamW, schedule coseno, warmup y acumulación de gradientes en una GPU NVIDIA RTX 3050 Laptop (pico de VRAM de 5,13 GB). La pérdida de validación final fue de 0,1683. El dataset se dividió estrictamente en 800 de entrenamiento, 100 de validación y 100 de test aislado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Análisis de telemetría de seguridad estructurada en JSON: logs de pasarela web, intentos de autenticación, eventos de autorización y hallazgos de escáneres de vulnerabilidades.
- Triaje con decisión explícita entre tres categorías: `MONITOR` (actividad benigna o ruido de baja confianza), `INVESTIGATE` (actividad ambigua o sospechosa que requiere revisión manual) y `RESPOND` (ataque activo de alta confianza que requiere contención determinista).
- Detección de ataques de autenticación: fuerza bruta de alta tasa, credential stuffing y ataques de diccionario contra portales administrativos.
- Detección de ataques de aplicación web: SQL Injection, XSS, path traversal, intentos de RCE y command injection.
- Reconocimiento y escaneo: identificación de huellas de herramientas automatizadas (sqlmap, hydra, nikto, curl, python-requests) y códigos HTTP anómalos (401, 403, 500).
- Correlación de reglas de detección, puntuaciones de riesgo, indicadores HTTP, IPs origen/destino y metadatos, con mapeo a MITRE ATT&CK.
- Generación de evaluaciones JSON conformes a esquema con racionales, evidencias extraídas y acciones recomendadas.
- Resistencia a inyección de prompts en campos de telemetría no confiables: los campos se tratan estrictamente como datos.
- Capacidad conversacional e identidad propia (atribución a Omkar y alineación con la plataforma GhostTracer).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Triaje automatizado en SOC: el modelo ingiere telemetría JSON de múltiples fuentes y emite una decisión `MONITOR`/`INVESTIGATE`/`RESPOND`, reduciendo la carga de analistas de nivel 1 en la clasificación inicial de alertas.
- Detección de fuerza bruta y credential stuffing: analiza patrones de tasa alta de intentos de autenticación contra portales administrativos y recomienda bloqueo de IP cuando la confianza es alta, gracias a su entrenamiento específico en estos escenarios.
- Análisis de ataques web: interpreta logs de pasarela con indicadores de SQLi, XSS, path traversal o RCE y extrae evidencias estructuradas para el equipo de respuesta.
- Enriquecimiento de hallazgos de escáneres de vulnerabilidades: correlaciona los resultados de escáneres con tráfico HTTP y metadatos para distinguir falsos positivos de exposición real.
- Respuesta a incidentes de primera línea: genera recomendaciones defensivas deterministas (por ejemplo, bloqueo de IP) dentro de un esquema JSON que puede consumirse directamente en pipelines de automatización SOAR.
- Endurecimiento frente a inyección de prompts: al tratar los campos de telemetría como datos, es adecuado para procesar logs potencialmente contaminados por atacantes sin que el modelo ejecute instrucciones embebidas.
- Despliegue en hardware modesto: con 1.720 millones de parámetros y un checkpoint FP16 de ~3,22 GB, puede ejecutarse en GPUs de consumo para laboratorios, pruebas o despliegues de borde en entornos de seguridad.

## Benchmarks y rendimiento

La model card menciona una evaluación sobre el split de test aislado de 100 ejemplos (`test.jsonl`), pero la información disponible está truncada y no se presentan los valores numéricos de las métricas. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,5-4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantización 8-bit: alrededor de 2 GB para pesos; en 4-bit, alrededor de 1-1,5 GB (cuantizaciones no publicadas oficialmente, estimación por tamaño).
- GPUs recomendadas: NVIDIA RTX 3050 Laptop fue suficiente para el entrenamiento con QLoRA (pico de 5,13 GB), por lo que la inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores; para producción con concurrencia, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM en FP16, y en GPUs con 4 GB si se cuantiza.
- Opciones de despliegue: transformers (librería nativa del checkpoint), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; vLLM, llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GT-Beta | 1,72B | 32k | Analista de seguridad SOC, salida JSON estructurada | MIT | Hugging Face |
| Qwen3-1.7B-Base | 1,72B | 32k | Propósito general (modelo base) | No disponible en la información | Hugging Face |
| Qwen3-1.7B (instruct) | 1,72B | 32k | Propósito general con instrucciones | No disponible en la información | Hugging Face |

No se dispone de información sobre otros modelos especializados en ciberseguridad de tamaño comparable en la documentación proporcionada, por lo que la comparativa se limita al linaje directo del modelo.

## Limitaciones y advertencias

- Es un ajuste fino de Qwen3-1.7B-Base, no un modelo entrenado desde cero; su conocimiento general y su capacidad de razonamiento fuera del dominio de seguridad heredan las limitaciones de un modelo de 1,72B parámetros.
- El entrenamiento se realizó sobre un dataset pequeño (1.000 ejemplos en la etapa de continuación, 800 de entrenamiento en la división estricta), lo que puede limitar la generalización a escenarios de seguridad no representados.
- Riesgo de alucinación en la generación de evidencias o racionales: el modelo puede producir justificaciones plausibles pero incorrectas si la telemetría es ambigua o está fuera de distribución.
- Idioma principal inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- La evaluación se realizó sobre 100 ejemplos de test, una muestra reducida que limita la significación estadística de las métricas.
- No se documentan sesgos específicos, pero al ser un derivado de Qwen3 puede heredar sesgos del corpus de preentrenamiento original.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento en producción; se recomienda validación adicional antes de automatizar acciones de contención (`RESPOND`).
- La resistencia a inyección de prompts está entrenada, pero no debe considerarse garantía absoluta; conviene mantener validación y sandboxing en el pipeline.
- No se publican cuantizaciones GGUF ni versiones optimizadas para llama.cpp u Ollama, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/omkar1849/GT-Beta
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Plataforma GhostTracer: no disponible
- Paper o blog técnico: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
