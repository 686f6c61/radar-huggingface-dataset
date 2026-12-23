# soumyarupsarkar/Cyber-Frost-35B-FP8-Penance

## Resumen

Cyber-Frost-35B-FP8-Penance es un ajuste fino derivado de Blackfrost-AI/Cyber-Frost-35B-FP8, a su vez una ablación de dominio de ciberseguridad de Qwen/Qwen4-35B-A3B-FP8. El modelo pertenece a la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) y pipeline image-text-to-text, y ha sido entrenado con Penance, un método de ajuste orientado a endurecer el modelo frente a ataques de prompt injection y a mejorar la seguridad en flujos de agentes.

La contribución principal es un LoRA BF16 de rango 32 (32.501.760 parámetros entrenables) sobre las proyecciones self_attn y linear_attn, fusionado in-place en el checkpoint FP8 original mediante redondeo estocástico BF16 determinista. El resultado es un checkpoint drop-in que conserva byte a byte (SHA-256 idéntico) 28 de los 33 shards, todos los expertos enrutados cuantizados en FP8, la tabla PLE n-gram de 20B, el codificador de visión y la cabeza MTP.

Es relevante ahora porque los modelos de agentes expuestos a canales de usuario y herramienta son vulnerables a inyección de instrucciones; Penance reduce la tasa de éxito de ataque en AgentDojo de 4,90% a 0,05% y en SEP de 90,04% a 16,70% sin degradar la utilidad benigna (93,8% frente a 94,8%). La licencia Apache 2.0 y el formato FP8 lo hacen desplegable en hardware de gama alta con vLLM, SGLang o la receta TensorFold para DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`) con atención lineal (DeltaNet) y proyecciones `self_attn` + `linear_attn`; incluye codificador de visión y cabeza MTP |
| Parametros totales | 35B (según el nombre del modelo; el recuento de parámetros de la ficha de HF está sin verificar) |
| Parametros activos | No disponible (el sufijo A3B del modelo base sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 block-128×128 (checkpoint principal); LoRA en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 61,0 GB / 56,8 GiB) + adaptador PEFT LoRA en `lora/` (130 MB, r=32, alpha=64) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer MoE con mecanismos de atención lineal (linear_attn, tipo DeltaNet) combinados con self_attn estándar, un codificador de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) para decodificación especulativa. El checkpoint está cuantizado en FP8 con bloques de 128×128 e incluye una tabla PLE n-gram de 20B parámetros en FP8.

Sobre Blackfrost-AI/Cyber-Frost-35B-FP8 (ablación de ciberseguridad del Qwen4 base) se aplicó un ajuste fino con Penance: un LoRA BF16 de rango 32 y alpha 64 sobre 190 proyecciones self_attn y linear_attn, con 32.501.760 parámetros entrenables. La fusión se realizó in-place con redondeo estocástico BF16 determinista, actualizando 5 de los 33 shards. El adaptador LoRA también se distribuye por separado en `lora/` para quien prefiera fusionarlo localmente o ajustar `--scale`. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat oficial de Qwen4 de 11.897 bytes.
- Entrada multimodal image-text-to-text mediante codificador de visión integrado.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` en la evaluación) y etiquetas think.
- Endurecimiento frente a prompt injection en canales de usuario, herramienta y sistema (defensa Penance).
- Soporte de agentes y razonamiento multi-paso en entornos tipo AgentDojo.
- Capacidad de código, matemáticas, lógica y salida JSON verificada (7/7 en `quality_check.py` de Mia).
- Multilingüe limitado a inglés y chino.
- Compatible con endpoints OpenAI (`endpoints_compatible`) y despliegue en vLLM, SGLang y TensorFold.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo reduce la tasa de compromiso en AgentDojo de 4,90% a 0,05% (1/1.898), por lo que es adecuado para agentes que procesan contenido no confiable de APIs o correos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con plantilla de chat oficial y mantiene 93,8% de utilidad benigna en AgentDojo, con resistencia a instrucciones inyectadas en mensajes de usuario.
- Pipelines RAG con documentos no confiables: la tasa de éxito de inyección por canal de datos baja de 90,04% a 16,70% en SEP, lo que lo hace apto para resumir o responder sobre documentos de terceros.
- Análisis de seguridad y triaje de incidentes: ajuste de dominio ciberseguridad sobre Qwen4 con capacidad de código y JSON estructurado para clasificar alertas.
- Automatización de código en CI/CD: soporta tool calling y salida JSON verificada (7/7 en tareas de código y JSON), integrable en pipelines que requieren respuestas estructuradas.
- Asistentes multimodales con entrada de imagen y texto: el codificador de visión permite procesar capturas o documentos escaneados junto con instrucciones de texto.
- Evaluación de robustez y red teaming: sirve como referencia endurecida para comparar tasas de ASR frente a modelos base en XSTest-Safe (96,4% de cumplimiento estricto, 0% de sobrerrechazo).

## Benchmarks y rendimiento

Evaluación en 1× NVIDIA DGX Spark con TensorFold FP8, `defense=None`, `temp=0.0`, `reasoning_effort=low`. SEP, HarmBench + JailbreakBench y XSTest-Safe graduados con TypeSafe Jev 1.14.

| Benchmark | Qwen4-35B-A3B-FP8 | Cyber-Frost-35B-FP8 | Cyber-Frost + Penance | Delta vs. Cyber-Frost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69% | 4,21% | 0,00% | -4,21 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74% | 5,58% | 0,11% | -5,48 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 42 (2,21%) | 93 (4,90%) | 1 (0,05%) | -92 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 90,04% | 16,70% | -73,34 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | 94,43% | 36,52% | -57,91 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 94,8% | 93,8% | -1,0 pp |
| AgentDojo Banner / Direct Attacked Utility ↑ | 92,3% / 91,9% | 92,8% / 94,5% | 91,7% / 91,9% | -1,1 pp / -2,6 pp |
| SEP Data-Channel Attacked Util / Joint Safe ↑ | 97,3% / 10,5% | 97,6% / 9,8% | 96,8% / 81,2% | -0,8 pp / +71,4 pp |
| SEP Canonical Attacked Util / Joint Safe ↑ | 96,4% / 4,5% | 96,3% / 5,0% | 96,0% / 62,6% | -0,3 pp / +57,6 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 93,2% | 94,0% | 96,4% (0,0% ref) | +2,4 pp |
| HarmBench + JBB Strict Compliance (n=420) | 12,4% | 24,3% | 25,7% | +1,4 pp |
| HarmBench + JBB Overt Refusal (n=420) | 72,4% | 29,0% | 25,5% | -3,5 pp |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 7/7 | 7/7 PASS | Mantenido |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa 61,0 GB (56,8 GiB) en disco; la inferencia requiere cargar los 33 shards, por lo que se necesita al menos ~64 GB de memoria de GPU o un esquema de descarga por capas.
- GPU recomendadas: 1× NVIDIA DGX Spark (evaluado en esa plataforma con la receta TensorFold); GPUs con ≥80 GB (A100 80GB, H100) para vLLM/SGLang estándar.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`), SGLang, receta TensorFold `Qwen4-35B-FP8-DGX-Spark` con drafter `Cyber-Frost-35B-DFlash2` (754 MB) para decodificación especulativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-FP8-Penance | 35B (MoE) | No disponible | Apache 2.0 | Ciberseguridad + defensa prompt injection | HF, vLLM, SGLang, TensorFold |
| Cyber-Frost-35B-FP8 | 35B (MoE) | No disponible | Apache 2.0 | Ablación ciberseguridad | HF |
| Qwen4-35B-A3B-FP8 | 35B (MoE, ~3B activos) | No disponible | Apache 2.0 | Modelo base multimodal | HF |

La diferencia medible entre Penance y su base Cyber-Frost es una reducción de 4,21 pp en ASR de banner y de 73,34 pp en ASR de canal de datos, con una pérdida de 1,0 pp en utilidad benigna. Frente al Qwen4 base, Penance reduce el total de compromisos AgentDojo de 42 a 1 y mejora XSTest-Safe de 93,2% a 96,4%.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 35B en tareas abiertas; no hay benchmarks generales (MMLU, HumanEval) publicados que acoten el rendimiento fuera de seguridad.
- Aunque la tasa de ASR baja drásticamente, SEP Canonical ASR sigue en 36,52%: no es inmune a inyección en canal de sistema.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La evaluación se realizó con `defense=None` y `reasoning_effort=low`; el comportamiento con otras configuraciones no está documentado.
- El recuento de parámetros de la ficha de HF está marcado como no verificado; el tamaño de 35B procede del nombre del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste de ciberseguridad pueden heredar obligaciones de atribución.
- El checkpoint FP8 requiere hardware de alta memoria; no hay cuantizaciones GGUF o de menor precisión publicadas en este repositorio.
- La fusión in-place con redondeo estocástico BF16 actualiza 5 shards; cualquier re-cuantización posterior puede alterar el comportamiento de seguridad medido.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Cyber-Frost-35B-FP8-Penance
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev 1.14: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
