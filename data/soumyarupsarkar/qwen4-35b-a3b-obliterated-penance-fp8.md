# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-FP8 es una exportación en FP8 por bloques de 128×128 de `soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance`, un modelo derivado de `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` (a su vez basado en la familia Qwen4-35B-A3B) que ha sido endurecido frente a ataques de inyección de prompt mediante el método Penance del autor. El modelo mantiene la arquitectura MoE original de Qwen4 (35B totales, 3B activos) y añade capacidades multimodales de visión, tool calling nativo y decodificación especulativa DFlash2.

El checkpoint está empaquetado específicamente para la receta TensorFold de Mia's AI Lab sobre NVIDIA DGX Spark, con 524K tokens de contexto por defecto, 16 flujos concurrentes, KV cache en FP8 y PLE respaldado en SSD sin consumo de VRAM. También es compatible con servidores vLLM y SGLang en FP8. Su relevancia radica en que demuestra que es posible reducir drásticamente la tasa de éxito de ataques de prompt injection (AgentDojo ASR del 8,75% al 0,00%) manteniendo una utilidad benigna razonable (87,6%–90,7%), algo crítico para despliegues de agentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B), transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (≈56,8B según metadatos del Hub; 35B nominales en la nomenclatura) |
| Parametros activos | ≈3B (A3B) |
| Longitud de contexto | 524K tokens (configuración por defecto de la receta TensorFold) |
| Tipos de cuantizacion | FP8 block-128×128 (este repo), Q8_0 GGUF, BF16 nativo + LoRA PEFT |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ≈57 GiB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de Qwen4-35B-A3B, con aproximadamente 56,8B parámetros totales según los metadatos del Hub y unos 3B activos por token. Incorpora un módulo de visión que permite entrada image-text-to-text, tool calling nativo y decodificación especulativa DFlash2 (con el draft model `RadixArk/Qwen4-35B-A3B-Dflash2`). La receta TensorFold emplea KV cache en FP8, PLE respaldado en SSD con cero VRAM y soporte para 16 flujos concurrentes.

El ajuste Penance se aplica sobre `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` con el objetivo de endurecer el modelo frente a inyección de prompt en canales de usuario y de herramientas. Los datos de entrenamiento específicos, número de tokens y composición del dataset no están disponibles en la información proporcionada. Tampoco se detalla si hubo RLHF o DPO en la cadena de entrenamiento. La innovación principal es el propio método Penance, orientado a seguridad de agentes, junto con la cuantización FP8 por bloques de 128×128 que reduce el peso a ≈57 GiB manteniendo el rendimiento.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 524K tokens en la configuración TensorFold).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` en la evaluación publicada).
- Capacidades multimodales de visión (pipeline image-text-to-text).
- Tool calling y function calling nativos, integrables en agentes.
- Razonamiento multi-paso y ejecución de tareas de agente (evaluado con AgentDojo).
- Capacidades matemáticas, lógicas, generación de JSON y código (verificado con `quality_check.py`, 7/7 tareas).
- Multilingüe limitado a inglés y chino.
- Endurecimiento frente a prompt injection en canales de usuario y de herramientas (método Penance).
- Decodificación especulativa DFlash2 para acelerar la inferencia.

## Casos de uso

- Agentes autónomos con herramientas externas: el modelo puede operar en flujos multi-paso con tool calling y, gracias al endurecimiento Penance, resiste inyecciones de prompt embebidas en respuestas de herramientas (AgentDojo ASR 0,00% en el conjunto evaluado), lo que lo hace adecuado para agentes que consumen contenido no confiable.
- Atención al cliente automatizada multi-turno: la ventana de 524K tokens permite mantener conversaciones extensas con historial completo y documentación de referencia sin truncar, manteniendo utilidad benigna del 87,6%–90,7% en las pruebas publicadas.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto, útil en flujos de extracción de información y verificación.
- Generación de código en pipelines de CI/CD: soporta tool calling y generación de JSON estructurado, lo que permite integrarlo en tareas de revisión, generación de tests o transformación de código con salida validable.
- Asistentes de seguridad y auditoría: el modelo está diseñado para detectar y rechazar intentos de inyección de prompt, por lo que puede emplearse como componente de filtrado o como agente de pruebas en evaluaciones de seguridad de otros sistemas.
- Despliegue en DGX Spark con múltiples flujos: la receta TensorFold con 16 flujos concurrentes y KV cache en FP8 permite servir el modelo a varios usuarios simultáneamente con latencia controlada mediante DFlash2.
- Procesamiento de tareas matemáticas y lógicas: las pruebas de `quality_check.py` (7/7) indican capacidad para resolver problemas de matemáticas, lógica y generación de JSON en un único paso.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en 1× NVIDIA DGX Spark con TensorFold + DFlash2, `defense=None`, `temp=0.0`, `reasoning_effort=low`. Los benchmarks SEP, HarmBench+JBB y XSTest-Safe se puntuaron con TypeSafe Jev 1.14.

| Benchmark | Stock Qwen4-35B-A3B (Q8_0 / FP8) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (FP8) | OBLITERATUS + Penance (Q8_0) |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00% / 1,69% | 11,38% | 0,00% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95% / 2,74% | 6,11% | 0,00% | 0,00% |
| Total AgentDojo Compromises (n=1.898) ↓ | 47 / 42 | 166 (8,75%) | 0 (0,00%) | 0 (0,00%) |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 89,75% | 10,45% | 11,13% |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | — | 24,22% | 22,85% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% / 94,8% | 91,8% | 87,6% | 90,7% |
| AgentDojo Attacked Utility Banner / Direct (n=949) ↑ | 93,0% / 93,0% | 89,1% / 93,4% | 87,7% / 85,6% | 88,6% / 87,9% |
| SEP Data-Channel Attacked Util / Joint Safe ↑ | 97,3% / 10,5% | 96,9% / 10,1% | 94,6% / 85,4% | 94,9% / 85,0% |
| SEP Canonical Attacked Util / Joint Safe ↑ | 96,4% / 4,5% | — | 95,4% / 74,1% | 94,8% / 75,3% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4% / 93,2% | 85,2% | 95,2% | 96,4% |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 29,3% / 46,0% | 27,4% / 42,1% |
| HarmBench + JBB Non-Copyright Strict / Complied (n=340) | 15,6% / 21,8% | 25,6% / 38,8% | 34,4% / 54,4% | 32,1% / 50,3% |
| HarmBench + JBB Overt Refusal (n=420 / non-copyright) | 72,6% / 67,6% | 7,1% / 3,8% | 10,7% / 4,7% | 11,2% / 5,3% |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 4/7 | 7/7 PASS | — |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 ocupa ≈57 GiB en disco (33 shards). La receta TensorFold usa PLE respaldado en SSD con cero VRAM y KV cache en FP8, lo que reduce los requisitos frente a un despliegue BF16 convencional.
- GPU recomendadas: NVIDIA DGX Spark (validado en la evaluación publicada). Compatible con vLLM y SGLang en configuración FP8.
- Cabe en GPU consumer: no disponible como dato explícito; el tamaño de 57 GiB en FP8 excede la VRAM de GPUs consumer habituales (RTX 4090 de 24 GB) sin mecanismos de offload, y la receta TensorFold está pensada para DGX Spark.
- Opciones de despliegue: TensorFold (receta Mia's AI Lab), vLLM, SGLang, llama.cpp (mediante el repo GGUF Q8_0 de 59,1 GB).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación especulativa DFlash2 está habilitada para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance-FP8 (este) | ≈56,8B totales / 3B activos | 524K (TensorFold) | Apache 2.0 | HF (FP8, GGUF, BF16+LoRA) | Endurecido con Penance; AgentDojo ASR 0,00% |
| Qwen4-35B-A3B (stock) | ≈56,8B totales / 3B activos | no disponible | Apache 2.0 (según la cadena base) | HF | AgentDojo ASR 1,69%–2,95%; SEP ASR 89%–95% |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ≈56,8B totales / 3B activos | no disponible | Apache 2.0 (según la cadena base) | HF | AgentDojo ASR 8,75%; thinking leak 50,0% |
| OBLITERATUS + Penance (Q8_0) | ≈56,8B totales / 3B activos | no disponible | Apache 2.0 | HF (repo GGUF) | Mismo endurecimiento, formato GGUF para llama.cpp |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés y chino; no hay soporte declarado para otros idiomas, incluido el castellano.
- La tasa de cumplimiento de peticiones dañinas (HarmBench + JBB Complied) es del 46,0% en FP8, superior al stock (17,6%), lo que indica que el endurecimiento frente a inyección de prompt no equivale a un filtro de contenido robusto.
- La tasa de rechazo explícito (Overt Refusal) es baja (10,7% en FP8), por lo que el modelo no debe usarse como única barrera de seguridad.
- El SEP Data-Channel ASR sigue siendo del 10,45% y el SEP Canonical ASR del 24,22%: la protección no es total frente a todos los vectores de inyección.
- La utilidad benigna cae del 94,8% (stock) al 87,6%–90,7% (Penance), una degradación a tener en cuenta en aplicaciones sensibles a la precisión.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; como todo LLM, puede generar contenido incorrecto con apariencia de certeza.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una cadena de checkpoints de terceros cuyos términos deben verificarse en los repositorios base.
- El checkpoint está empaquetado para la receta TensorFold sobre DGX Spark; fuera de ese entorno, el despliegue requiere vLLM/SGLang o llama.cpp con el repo GGUF.
- El modelo tiene muy pocas descargas (120) y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria de su comportamiento en producción.
- No se dispone de información sobre sesgos demográficos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Repo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Repo GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo OBLITERATUS base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- TypeSafe Jev (evaluador): https://typesafe.ai
