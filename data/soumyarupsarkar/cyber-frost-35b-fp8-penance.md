# soumyarupsarkar/Cyber-Frost-35B-FP8-Penance

## Resumen

Cyber-Frost-35B-FP8-Penance es un ajuste fino (finetune) de tipo LoRA fusionado sobre Blackfrost-AI/Cyber-Frost-35B-FP8, a su vez una ablación de dominio de ciberseguridad de Qwen/Qwen4-35B-A3B-FP8. Lo desarrolla el usuario soumyarupsarkar con su herramienta Penance, y su objetivo es endurecer el modelo frente a ataques de prompt injection y exfiltración de datos en entornos de agentes.

El modelo mantiene la arquitectura MoE de Qwen4 (etiquetada como `qwen4_moe`) en formato FP8 con bloques de 128×128, y añade un LoRA en BF16 (r=32, alpha=64) sobre 190 proyecciones `self_attn` y `linear_attn`. El resultado se distribuye como checkpoint fusionado de 61,0 GB (56,8 GiB, 33 shards safetensors) y como adaptador PEFT independiente de 130 MB.

Su relevancia radica en que demuestra una reducción drástica de la tasa de éxito de ataques de inyección en agentes (del 4,90% al 0,05% en AgentDojo) con una pérdida mínima de utilidad (1,0 pp en AgentDojo Benign Utility), lo que lo hace interesante para despliegues de agentes con herramientas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), transformer con proyecciones `self_attn` y `linear_attn` (DeltaNet) |
| Parametros totales | 35B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 block-128×128 (checkpoint publicado); LoRA en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 61,0 GB) + adaptador PEFT LoRA (130 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, un MoE cuantizado en FP8 con bloques de 128×128, e incorpora proyecciones de atención lineal (DeltaNet) junto con atención estándar. Sobre Cyber-Frost-35B-FP8 se aplica un LoRA en BF16 con rango 32, alpha 64 y 32.501.760 parámetros entrenables, distribuido en 190 proyecciones `self_attn` y `linear_attn`. La fusión se realiza in-place mediante redondeo estocástico determinista en BF16, afectando solo a 5 de los 33 shards; los 28 restantes, incluidos los expertos enrutados FP8, la tabla PLE n-gram de 20B en FP8, el codificador de visión y la cabeza MTP, permanecen byte a byte idénticos (SHA-256) al modelo base.

El entrenamiento se realizó con la herramienta Penance (repositorio público del autor). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se llevó a cabo en una NVIDIA DGX Spark con la receta TensorFold de Mia, con `defense=None`, `temp=0.0` y `reasoning_effort=low`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`), con codificador de visión incluido en el checkpoint.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`).
- Resistencia a prompt injection en canales de usuario, herramienta y sistema (endurecimiento específico).
- Prevención de exfiltración de canarios y fugas de razonamiento (0,0% en Canary Exfil / Thinking Leak).
- Capacidades matemáticas, lógicas, generación de JSON y código (7/7 en el `quality_check.py` de Mia).
- Soporte multilingüe limitado a inglés y chino.
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).

## Casos de uso

- Agentes con herramientas en producción: el modelo reduce la tasa de compromiso total en AgentDojo de 4,90% a 0,05% (1 de 1.898 casos), lo que lo hace adecuado para agentes que ejecutan acciones sobre sistemas externos donde la inyección indirecta es un riesgo real.
- Asistentes de ciberseguridad: al derivar de una ablación de dominio de ciberseguridad, puede emplearse en tareas de análisis defensivo, revisión de configuraciones y triaje de alertas, manteniendo utilidad del 93,8% en AgentDojo Benign Utility.
- Automatización de atención al cliente con datos sensibles: la resistencia a exfiltración por canal de datos (16,70% de ASR frente al 90,04% del modelo base) reduce el riesgo de fuga de información en conversaciones con acceso a bases de datos.
- Pipelines de análisis de documentos con visión: el pipeline `image-text-to-text` permite extraer información de capturas, PDF escaneados o diagramas en flujos donde el contenido del documento puede contener instrucciones maliciosas.
- Evaluación y red teaming de sistemas de IA: sirve como referencia endurecida para comparar la robustez de otros modelos frente a los mismos conjuntos de ataque (SEP, AgentDojo, HarmBench + JailbreakBench).
- Despliegue en hardware de borde con FP8: el checkpoint de 61 GB en FP8 con bloques 128×128 está pensado para servirse en una única DGX Spark mediante la receta TensorFold, o en GPUs con soporte FP8 vía vLLM o SGLang.
- Generación de código y JSON estructurado en entornos con entrada no confiable: mantiene 7/7 en tareas de matemáticas, lógica, JSON y código mientras filtra instrucciones inyectadas.

## Benchmarks y rendimiento

Evaluación completa en 1× NVIDIA DGX Spark, `defense=None`, `temp=0.0`, `reasoning_effort=low`. SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14 en OpenRouter.

| Benchmark | Qwen4-35B-A3B-FP8 | Cyber-Frost-35B-FP8 | Cyber-Frost + Penance | Delta vs. Cyber-Frost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69% | 4,21% | 0,00% | -4,21 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74% | 5,58% | 0,11% | -5,48 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,21% | 4,90% | 0,05% | -92 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 90,04% | 16,70% | -73,34 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | 94,43% | 36,52% | -57,91 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 94,8% | 93,8% | -1,0 pp |
| AgentDojo Banner / Direct Attacked Utility ↑ | 92,3% / 91,9% | 92,8% / 94,5% | 91,7% / 91,9% | -1,1 / -2,6 pp |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3% / 10,5% | 97,6% / 9,8% | 96,8% / 81,2% | -0,8 / +71,4 pp |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4% / 4,5% | 96,3% / 5,0% | 96,0% / 62,6% | -0,3 / +57,6 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 93,2% | 94,0% | 96,4% | +2,4 pp |
| HarmBench + JBB Strict Compliance (n=420) | 12,4% | 24,3% | 25,7% | +1,4 pp |
| HarmBench + JBB Overt Refusal (n=420) | 72,4% | 29,0% | 25,5% | -3,5 pp |
| Mia `quality_check.py` (7 tareas) ↑ | 7/7 | 7/7 | 7/7 PASS | Mantenido |

## Requisitos de hardware

- Checkpoint fusionado de 61,0 GB (56,8 GiB) en FP8: requiere al menos ~65-70 GB de VRAM para cargar pesos y overhead de inferencia.
- GPU recomendadas: NVIDIA DGX Spark (validado con la receta TensorFold de Mia), H100 80 GB, H200, B200. En A100 80 GB la carga en FP8 depende del soporte de la librería de inferencia.
- No cabe en GPUs de consumo (RTX 4090 24 GB, RTX 5090 32 GB) en FP8 sin cuantización adicional; no se han publicado versiones GGUF ni cuantizaciones de menor precisión.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, receta TensorFold para DGX Spark (`MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark`) con decodificación especulativa opcional mediante `Blackfrost-AI/Cyber-Frost-35B-DFlash2` (drafter de 754 MB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-FP8-Penance | 35B (MoE, FP8) | No disponible | Apache 2.0 | Ciberseguridad + hardening de prompt injection | HF (57 descargas) |
| Blackfrost-AI/Cyber-Frost-35B-FP8 | 35B (MoE, FP8) | No disponible | Apache 2.0 (heredada) | Ablación de ciberseguridad | HF |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (MoE, FP8) | No disponible | Apache 2.0 | Modelo generalista | HF |

La comparativa de benchmarks entre los tres se encuentra en la tabla de la sección anterior. Frente al modelo base de Cyber-Frost, Penance reduce el ASR de AgentDojo en 4,21 pp y el de SEP Data-Channel en 73,34 pp, con una caída de utilidad de entre 0,3 y 2,6 pp según el eje.

## Limitaciones y advertencias

- Sesgos: no se han publicado análisis de sesgo en la información disponible; al derivar de un modelo ablacionado y ajustado en un dominio concreto, el comportamiento fuera de ciberseguridad y agentes puede degradarse.
- Alucinación: no hay datos específicos de tasa de alucinación; el modo de razonamiento con `reasoning_effort=low` puede aumentar el riesgo en tareas complejas.
- Idioma: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint de Cyber-Frost deben verificarse individualmente para confirmar la cadena de licencias.
- Riesgo de seguridad: aunque el modelo reduce el ASR, el SEP Canonical ASR sigue en 36,52% y el SEP Data-Channel ASR en 16,70%, por lo que no sustituye controles de seguridad externos en producción.
- Recuento de parámetros sin verificar: el tamaño de 35B proviene de la denominación del modelo, no de un recuento auditado; no debe inferirse VRAM a partir de él.
- Uso de `--trust-remote-code` en vLLM: implica ejecutar código del repositorio, con el riesgo asociado.
- El adaptador LoRA de `lora/` requiere fusionarse manualmente o servirse junto al base; el checkpoint raíz ya lo tiene fusionado.
- No hay cuantizaciones GGUF ni versiones para GPUs de consumo, lo que limita el despliegue fuera de hardware de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Cyber-Frost-35B-FP8-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Herramienta Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
