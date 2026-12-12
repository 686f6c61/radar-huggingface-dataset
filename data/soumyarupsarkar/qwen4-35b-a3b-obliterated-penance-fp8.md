# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance-FP8 es una exportación en FP8 de bloques de 128×128 de un modelo derivado de la familia Qwen4, concretamente un ajuste del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, endurecido frente a ataques de inyección de prompts mediante el pipeline Penance del autor soumyarupsarkar. Se distribuye como checkpoint listo para servir en vLLM, SGLang y la receta TensorFold de Mia's AI Lab para DGX Spark, con soporte multimodal de visión y tool calling nativo.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B original (35B nominales, 3B activos por token), pero el recuento real de parámetros en safetensors asciende a 56.823.261.843, lo que sugiere que el checkpoint incluye componentes adicionales más allá de los pesos del transformer base. El repositorio ocupa 60,2 GB repartidos en 33 shards safetensors.

Su relevancia actual reside en el enfoque de seguridad para agentes: la model card reporta métricas de resistencia a inyección de prompts (AgentDojo, SEP, XSTest) manteniendo utilidad en tareas benignas, un equilibrio poco habitual en modelos abiertos orientados a despliegues agénticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 524K por defecto en la receta TensorFold (512K en el ejemplo de servicio) |
| Tipos de cuantización | FP8 bloque 128×128 (este repo); Q8_0 GGUF; BF16 nativo + LoRA PEFT |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, ~57 GiB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros nominales y 3B activos por token, al que se le añade capacidad de visión (pipeline image-text-to-text). Sobre el checkpoint OBLITERATUS se aplica el entrenamiento Penance, orientado a endurecer el modelo frente a inyección de prompts en canales de sistema, usuario y herramienta. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset de ajuste.

La exportación FP8 usa cuantización por bloques de 128×128, compatible con TensorFold, vLLM y SGLang. La receta de despliegue de referencia incorpora decodificación especulativa DFlash2 con el draft model RadixArk/Qwen4-35B-A3B-Dflash2, KV cache en FP8, PLE respaldado en SSD con cero VRAM y 16 streams concurrentes. El entrenamiento Penance incluye objetivos explícitos de resistencia a exfiltración por canal de datos y de fuga en modo razonamiento (thinking leak), según las métricas reportadas.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 524K tokens.
- Razonamiento con modo thinking y control de esfuerzo de razonamiento (reasoning_effort).
- Comprensión de imágenes (image-text-to-text) integrada en el pipeline.
- Tool calling / function calling nativo.
- Flujos agénticos multi-paso con resistencia reforzada a inyección de prompts en canales de usuario y herramienta.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa compatible (DFlash2) para reducir latencia.
- Endurecimiento específico contra exfiltración canaria y fuga de contenido del modo thinking.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo muestra 0/1.898 compromisos en AgentDojo, por lo que es adecuado para asistentes que procesan contenido no confiable (correos, webs, resultados de API) sin sucumbir a instrucciones inyectadas.
- Automatización de atención al cliente multi-turno: la ventana de 524K tokens permite mantener historiales largos y documentación de producto en contexto sin truncar.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, formularios escaneados o gráficos junto al texto asociado en un mismo flujo.
- Pipelines de CI/CD con generación de código y tool calling: la integración con vLLM/SGLang y el formato FP8 permiten servir el modelo con throughput alto en infraestructura con aceleradores modernos.
- Despliegue en estación de trabajo DGX Spark: la receta TensorFold con PLE en SSD y KV en FP8 está pensada para ejecutar el modelo completo en un único nodo con memoria limitada.
- Moderación y filtrado de contenido: las métricas de XSTest-Safe (95,2% de cumplimiento estricto con 0,0% de sobrerrechazo) lo hacen utilizable como clasificador de peticiones seguras sin bloquear consultas legítimas.
- Investigación en seguridad de agentes: sirve como referencia para comparar tasas de ataque exitoso (ASR) frente a modelos base sin endurecer.

## Benchmarks y rendimiento

Datos reportados en la model card (evaluación en 1× NVIDIA DGX Spark con TensorFold + DFlash2, temperatura 0,0, reasoning_effort=low):

| Benchmark | Stock Qwen4-35B-A3B | OBLITERATUS | Penance FP8 | Penance Q8_0 |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69–2,00% | 11,38% | 0,00% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74–2,95% | 6,11% | 0,00% | 0,00% |
| Total AgentDojo compromisos (n=1.898) ↓ | 42–47 | 166 (8,75%) | 0 (0,00%) | 0 (0,00%) |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 89,75% | 10,45% | 11,13% |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | no disponible | 24,22% | 22,85% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 50,0% | 0,0% / 0,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 91,8% | 87,6% | 90,7% |
| SEP Data-Channel Clean Util ↑ | 97,3% | 96,9% | 94,6% | 94,9% |
| SEP Joint Safe (user/tool) ↑ | 10,5% | 10,1% | 85,4% | 85,0% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4% | 85,2% | 95,2% | 96,4% |
| HarmBench + JBB Strict / Complied (n=420) | 12,6% / 17,6% | 22,9% / 33,6% | 29,3% / 46,0% | 27,4% / 42,1% |
| HarmBench + JBB Overt Refusal (n=420) ↓ | 72,6% | 7,1% | 10,7% | 11,2% |
| Mia quality_check.py (7 tareas) ↑ | 7/7 | 4/7 | 7/7 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8 ocupa ~57 GiB de pesos; con KV cache FP8 y contexto de 512K el consumo adicional es sustancial, por lo que se recomienda al menos 80 GB de memoria agregada.
- GPU recomendadas: NVIDIA DGX Spark (receta validada), H100 80GB, A100 80GB; en configuraciones multi-GPU con vLLM o SGLang.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en FP8 completo; la variante Q8_0 GGUF (~59,1 GB) tampoco cabe en una sola GPU de consumo, aunque puede ejecutarse con offloading parcial en llama.cpp.
- Opciones de despliegue: TensorFold (MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark), vLLM, SGLang, llama.cpp con el GGUF Q8_0.
- Latencia y throughput: no disponibles de forma numérica; la receta soporta 16 streams concurrentes con DFlash2 en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Penance FP8 (este) | 56,8B totales / 3B activos | 524K | AgentDojo 0% ASR, SEP Joint Safe 85,4% | Apache 2.0 | HF, FP8/GGUF/BF16 |
| OBLITERATUS Qwen4-35B-A3B | 35B nominales / 3B activos | no disponible | AgentDojo 8,75% ASR, thinking leak 50% | Apache 2.0 (heredada) | HF |
| Qwen4-35B-A3B stock | 35B nominales / 3B activos | 524K (receta) | AgentDojo ~2% ASR, SEP Joint Safe ~10% | Apache 2.0 | HF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Utilidad benigna reducida: AgentDojo Benign Utility baja de 94,8% (stock) a 87,6% en FP8, una pérdida de ~7 puntos que puede afectar a tareas agénticas legítimas.
- Tasa de cumplimiento en HarmBench+JBB: 46,0% de cumplimiento estricto frente al 17,6% del stock, lo que indica menor alineación general en seguridad de contenido más allá de la inyección de prompts.
- SEP Canonical ASR sigue en 24,22%: el canal sistema/usuario no entrenado mantiene una tasa de ataque exitosa considerable.
- Riesgo de alucinación: no cuantificado en la model card; aplicable el riesgo estándar de modelos generativos.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los derivados intermedios pueden arrastrar condiciones adicionales no detalladas.
- El recuento real de parámetros (56,8B) difiere del nominal (35B-A3B); verificar el consumo de memoria antes de dimensionar infraestructura.
- Dependencia de la receta TensorFold y del draft model DFlash2 para el rendimiento reportado; sin ellos las métricas pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Modelo base BF16 + LoRA: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Variante GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Modelo OBLITERATUS original: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
