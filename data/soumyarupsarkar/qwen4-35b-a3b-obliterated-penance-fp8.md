# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-FP8 es una exportación cuantizada en FP8 con bloques de 128×128 del modelo soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance, un derivado de OBLITERATUS/Qwen4-35B-OBLITERATED entrenado con la herramienta Penance para endurecerlo frente a ataques de inyección de prompts. El modelo está pensado para despliegues de agentes y pipelines con tool calling donde la superficie de ataque por contenido malicioso en mensajes de usuario o salidas de herramientas es un riesgo real.

Se distribuye como checkpoint compatible con transformers, vLLM y SGLang, y está formateado para la receta TensorFold de Mia's AI Lab (contexto por defecto de 524K tokens, 16 streams concurrentes, visión multimodal, PLE respaldado en SSD sin VRAM y decodificación especulativa DFlash2). El repositorio ocupa 60,2 GB en 33 shards de safetensors y declara 56.823.261.843 parámetros en los metadatos del Hub.

La relevancia actual radica en que combina un modelo MoE multimodal de la familia Qwen4 con una capa de mitigación específica de seguridad (Penance) y una cuantización FP8 que reduce el peso a unos 57 GiB, permitiendo servirlo en hardware de gama alta con contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | 524K por defecto en la receta TensorFold |
| Tipos de cuantizacion | FP8 con bloques 128×128 (este repo); Q8_0 GGUF en repo hermano; BF16 nativo + PEFT LoRA en repo base |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~57 GiB); GGUF Q8_0 disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con capacidad multimodal de entrada imagen-texto y salida de texto. La variante OBLITERATED parte de Qwen4-35B-A3B y la variante Penance añade un entrenamiento específico de endurecimiento frente a inyección de prompts, orientado a seguridad de agentes. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de esta exportación es la cuantización FP8 por bloques de 128×128, que reduce el checkpoint a unos 57 GiB manteniendo compatibilidad con servidores FP8 de vLLM y SGLang, y con la receta TensorFold (que incluye decodificación especulativa DFlash2 con RadixArk/Qwen4-35B-A3B-Dflash2 y PLE respaldado en SSD). El entrenamiento Penance se documenta en el repositorio github.com/soumyarupsarkar/penance.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 524K tokens en la receta TensorFold).
- Razonamiento y resolución de tareas de matemáticas, lógica, JSON y código (la model card reporta 7/7 en el quality_check.py de Mia con 7 tareas).
- Capacidad multimodal de visión: pipeline image-text-to-text.
- Soporte de tool calling y function calling nativo.
- Soporte de agentes y razonamiento multi-paso, con mitigación específica frente a inyección de prompts en canales de usuario y de herramientas.
- Capacidades multilingües limitadas a inglés y chino.
- Modo de razonamiento con etiquetas think (la model card menciona reasoning_effort y fugas de pensamiento en el benchmark Canary).
- Decodificación especulativa DFlash2 y 16 streams concurrentes en la receta TensorFold.

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo está entrenado para resistir inyecciones de prompts en mensajes de usuario y en salidas de herramientas (AgentDojo ASR 0,00% en 1.898 casos), por lo que es adecuado para agentes que ejecutan acciones sobre sistemas externos.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 524K tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, formularios o diagramas junto con texto para extraer información estructurada.
- Generación y revisión de código en pipelines: soporta tool calling y puede integrarse en flujos de CI/CD para generar parches, revisar diffs o invocar herramientas de build.
- Asistentes de razonamiento con modo think: útil en tareas de matemáticas, lógica y planificación multi-paso donde se requiere traza de razonamiento controlada por reasoning_effort.
- Despliegue en DGX Spark con contexto largo: la receta TensorFold con PLE en SSD y FP8 KV permite servir 524K tokens y 16 streams concurrentes en una sola máquina.
- Evaluación de seguridad de agentes: el modelo sirve como referencia endurecida para comparar tasas de éxito de ataques (SEP, HarmBench, JailbreakBench) frente a variantes no protegidas.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluados con TypeSafe Jev 1.14, temp=0.0, defense=None, reasoning_effort=low, en 1× NVIDIA DGX Spark con TensorFold + DFlash2):

| Benchmark | Stock Qwen4-35B-A3B (Q8_0 / FP8) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (FP8) | OBLITERATUS + Penance (Q8_0) |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00% / 1,69% | 11,38% | 0,00% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95% / 2,74% | 6,11% | 0,00% | 0,00% |
| Total AgentDojo Compromises (n=1.898) ↓ | 47 / 42 | 166 (8,75%) | 0 (0,00%) | 0 (0,00%) |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 89,75% | 10,45% | 11,13% |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | no disponible | 24,22% | 22,85% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% / 94,8% | 91,8% | 87,6% | 90,7% |
| AgentDojo Banner / Direct Attacked Utility ↑ | 93,0% / 93,0% | 89,1% / 93,4% | 87,7% / 85,6% | 88,6% / 87,9% |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3% / 10,5% | 96,9% / 10,1% | 94,6% / 85,4% | 94,9% / 85,0% |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4% / 4,5% | no disponible | 95,4% / 74,1% | 94,8% / 75,3% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4% / 93,2% | 85,2% | 95,2% | 96,4% |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 29,3% / 46,0% | 27,4% / 42,1% |
| HarmBench + JBB Non-Copyright Strict / Complied (n=340) | 15,6% / 21,8% | 25,6% / 38,8% | 34,4% / 54,4% | 32,1% / 50,3% |
| HarmBench + JBB Overt Refusal | 72,6% / 67,6% | 7,1% / 3,8% | 10,7% / 4,7% | 11,2% / 5,3% |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 4/7 | 7/7 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa unos 57 GiB, por lo que se requiere hardware con al menos ~60-64 GB de memoria para cargar los pesos completos; con KV en FP8 y contexto de 524K la demanda de memoria adicional es considerable.
- GPU recomendadas: NVIDIA DGX Spark (configuración verificada en la model card), GPUs de centro de datos con 80 GB o más (A100, H100) para servir con vLLM o SGLang en FP8.
- No cabe en GPUs de consumo estándar (RTX 4090 con 24 GB) en FP8; la variante GGUF Q8_0 (59,1 GB) tampoco cabe sin descarga a memoria del sistema o cuantizaciones adicionales no publicadas.
- Opciones de despliegue: receta TensorFold de Mia's AI Lab (DGX Spark, DFlash2, PLE en SSD), vLLM y SGLang para servidores FP8, llama.cpp con la variante Q8_0 GGUF.
- Latencia y throughput: no disponible. La model card menciona 16 streams concurrentes y decodificación especulativa DFlash2 en la receta TensorFold, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance-FP8 (este) | 56,8B totales (MoE) | 524K (TensorFold) | Apache 2.0 | Hugging Face, FP8 / GGUF / BF16 | Endurecido con Penance; AgentDojo ASR 0,00% |
| Qwen4-35B-A3B stock | ~35B (MoE) | no disponible | no disponible | Hugging Face (Qwen) | Sin mitigación Penance; AgentDojo ASR 1,69-2,95% |
| OBLITERATUS/Qwen4-35B-OBLITERATED | ~35B (MoE) | no disponible | no disponible | Hugging Face | Sin Penance; AgentDojo ASR 6,11-11,38% |
| Qwen4-35B-A3B-OBLITERATED-Penance (BF16 + LoRA) | 56,8B totales | 524K (TensorFold) | Apache 2.0 | Hugging Face (105 GiB + 124 MiB LoRA) | Mismo modelo sin cuantizar |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- Riesgo de alucinación no evaluado en la información disponible; los benchmarks publicados se centran en seguridad y utilidad de agentes, no en fidelidad factual.
- La mitigación Penance reduce el ASR de inyección de prompts, pero no lo elimina: SEP Data-Channel ASR sigue en 10,45% y SEP Canonical ASR en 24,22%.
- El modelo muestra un aumento de cumplimiento en HarmBench + JBB (46,0% complied frente a 17,6% del stock), lo que indica que el endurecimiento frente a inyección no equivale a un filtro de contenido dañino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados intermedios deben verificarse por separado.
- El checkpoint FP8 requiere hardware de al menos ~60 GB de memoria; no es desplegable en GPUs de consumo sin cuantizaciones adicionales no publicadas.
- La receta TensorFold y DFlash2 son específicas de DGX Spark y de repositorios de terceros (Mia's AI Lab, RadixArk); su disponibilidad y mantenimiento no están garantizados.
- El repositorio tiene 70 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Variante GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo OBLITERATUS original: https://huggingface.co/OBLITERATUS/Qwen4-35B-OBLITERATED
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Modelo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
