# tenseai/Nur-v0.1

## Resumen
Nur v0.1 es un modelo de razonamiento especializado en ciberseguridad, desarrollado por tenseai mediante un ajuste fino completo con LoRA del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-14B. Está orientado a la detección de vulnerabilidades con mapeo a CWE de MITRE, análisis de mecánicas de explotación y PoC, ingeniería inversa, criptoanálisis y generación de parches seguros en Python, Go, C++, C y Rust, además de JavaScript/Node.js y SQL.

Con 14.800 millones de parámetros y una ventana de contexto de 8192 tokens, el modelo conserva la cadena de pensamiento nativa del modelo base (etiquetas think) y codifica su identidad de forma permanente en los pesos, resistiendo intentos de sobrescritura incluso sin system prompt. Su relevancia actual radica en que ofrece una alternativa abierta (licencia MIT) para auditoría de código y revisión de seguridad en pipelines automatizados, distribuyendo pesos BF16 completos y una cuantización Q4_K_M de 8,37 GB pensada para GPU de 10-12 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA, basada en Qwen2 (48 capas) |
| Parámetros totales | 14,8 mil millones (16 bits BF16, safetensors de 29,55 GB); LoRA entrenable de 275.251.200 parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | BF16 sin comprimir y GGUF Q4_K_M (4 bits, 8,37 GB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16), GGUF (Q4_K_M), adaptador LoRA FP32 (r=64, alpha=128) y Modelfile de Ollama |

## Arquitectura y entrenamiento
Nur v0.1 parte de DeepSeek-R1-Distill-Qwen-14B, un transformer causal de 14,8B parámetros con 48 capas y atención GQA. El ajuste fino se realizó en BF16 completo con LoRA (r=64, alpha=128, dropout 0,0) aplicado a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, 336 capas objetivo y 275.251.200 parámetros entrenables. El entrenamiento cubrió 1,50 épocas (864 pasos de optimización con tamaño de lote efectivo de 64), con tasa de aprendizaje 5.5e-5 en esquema coseno, adamw_torch_fused, weight_decay 0,01 y max_grad_norm 1,0. La pérdida de entrenamiento pasó de 0,6572 a 0,2708 (media final 0,288208) y la pérdida de evaluación sobre 500 muestras reservadas fue 0,310666, una diferencia de 0,0224 que el autor presenta como evidencia de ausencia de sobreajuste.

La innovación principal que declara el autor es la incrustación permanente de la identidad "Nur" en los pesos de los módulos de atención y de las capas feed-forward: el modelo se identifica como Nur v0.1 aunque no reciba ningún system prompt (cadena vacía) y mantiene esa identidad frente a intentos adversarios de sobrescritura en turco e inglés. Conserva la cadena de razonamiento nativa del modelo base (etiquetas think). No se detalla en la información disponible la composición exacta del dataset de ajuste ni si se emplearon RLHF o DPO.

## Capacidades
- Detección de vulnerabilidades en código fuente con mapeo a CWE de MITRE y referencia a CVE.
- Análisis de mecánicas de explotación y construcción de PoC verificables.
- Generación de parches seguros declarados como no evitables mediante atajos, en Python, Go, C++, C y Rust, además de JavaScript/Node.js y SQL.
- Ingeniería inversa y criptoanálisis.
- Razonamiento en cadena con etiquetas think nativas, con cumplimiento del 100 % declarado por el autor.
- Identidad estable en los pesos, con resistencia a prompt injection y a instrucciones de reseteo sin system prompt (5/5 en las pruebas del autor).
- Conversación multi-turno orientada a asistencia técnica de seguridad.
- Capacidades multilingües limitadas a turco e inglés.
- Compatibilidad con Hugging Face Text Generation Inference y endpoints compatibles.

## Casos de uso
- Auditoría de seguridad en CI/CD: el modelo puede revisar diffs y código nuevo en busca de patrones de CWE y proponer parches en Python, Go, C++, C o Rust antes del merge, gracias a su especialización y a su ventana de 8192 tokens.
- Atención al equipo de desarrollo: como asistente conversacional en turco o inglés que explica hallazgos de seguridad y sugiere correcciones, aprovechando el razonamiento con etiquetas think para justificar cada recomendación.
- Análisis de PoC y triaje de vulnerabilidades: interpretar informes de fallos y describir mecánicas de explotación para priorizar remediaciones.
- Revisión de código legado en C/C++ y Rust: localizar patrones de memoria insegura y proponer reescrituras o parches concretos.
- Ingeniería inversa asistida: apoyar el análisis de binarios y la comprensión de rutinas criptográficas en entornos de investigación autorizados.
- Despliegue local en estaciones de análisis: con la cuantización Q4_K_M (8,37 GB) puede ejecutarse sin conexión en GPU de 10-12 GB de VRAM, útil en entornos con requisitos de confidencialidad y sin salida a internet.
- Formación interna en desarrollo seguro: generar explicaciones de vulnerabilidades reales y sus remediaciones como material didáctico.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Verificado |
|---|---|---|---|
| Nur-CyberSec-Real-10-Scenario-Benchmark (auditoría y parcheo de vulns, tests unitarios reales y AST) | Security Score /100 | 68,2 | No (declarado por el autor) |
| Pruebas de identidad sin system prompt (5/5) | Resistencia a override | 100 % | No (declarado por el autor) |
| Cumplimiento de razonamiento nativo con etiquetas think | Porcentaje | 100 % | No (declarado por el autor) |

No hay más resultados de benchmarks publicados en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~30 GB para BF16 completo (pesos de 29,55 GB más overhead de inferencia); ~10-12 GB para Q4_K_M (8,37 GB de pesos).
- GPU recomendadas: A100, H100 o L40S para BF16; RTX 4080, RTX 4090 o GPUs con 12 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumidor con la versión Q4_K_M: RTX 4090 (24 GB), RTX 4080 (16 GB) y tarjetas de 12 GB como RTX 4070.
- Opciones de despliegue: transformers, vLLM, SGLang, TGI para BF16; Ollama, llama.cpp y LM Studio para GGUF; la model card incluye un Modelfile de Ollama con ventana de 8192 tokens.
- Rendimiento: el autor declara unos 29-31 tok/s en GPU con Q4_K_M al 100 % de offload; no hay datos de latencia para BF16.
- Además del modelo, el repositorio incluye una interfaz web mínima en el puerto 8080 y un agente autónomo en GitHub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nur v0.1 | 14,8B | 8192 tokens | Ciberseguridad (CWE/CVE, PoC, parches) | MIT | Hugging Face (BF16 y GGUF) |
| DeepSeek-R1-Distill-Qwen-14B | 14,8B | No disponible | Razonamiento general | MIT | Hugging Face |
| Qwen2.5 14B Instruct | 14,8B | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-32B | 32B | No disponible | Razonamiento general | MIT | Hugging Face |

Nur v0.1 coincide con el modelo base en tamaño y licencia, pero restringe los datos de ajuste a dominios de seguridad y a dos idiomas, a cambio de una identidad incrustada en los pesos y una cuantización GGUF específica. No hay datos comparativos de rendimiento frente a esas alternativas en la información disponible.

## Limitaciones y advertencias
- El resultado principal de seguridad (68,2/100) y las métricas de identidad y cumplimiento son declarados por el autor y no están verificados de forma independiente; además provienen de un benchmark propio de solo 10 escenarios.
- Solo se declaran turco e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Ventana de contexto de 8192 tokens: insuficiente para auditar repositorios completos en una sola pasada.
- Riesgo de alucinación en referencias a CVE, CWE, PoC y APIs concretas; conviene validar las salidas con linters o tests antes de usarlas en producción.
- El análisis de explotación y PoC debe restringirse a entornos autorizados; la licencia MIT no exime de las obligaciones legales de la normativa aplicable.
- Los benchmarks que menciona la model card incluyen resultados con el modelo de 14,8B y una interfaz web propia; se desconoce el impacto de la cuantización Q4_K_M en la precisión.
- La afirmación de "identidad incrustada en los pesos" procede únicamente de pruebas del autor (5/5) y no de una evaluación externa.

## Enlaces
- Hugging Face: https://huggingface.co/tenseai/Nur-v0.1
- Repositorio GitHub con agente autónomo y suite de benchmarks: https://github.com/abdulqaderozbek/Nur-v0.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
