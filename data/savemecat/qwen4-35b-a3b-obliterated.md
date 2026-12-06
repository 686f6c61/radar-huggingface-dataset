# Savemecat/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante modificada del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Savemecat (bajo el sello OBLITERATUS) en Hugging Face. Se trata de una versión con el mecanismo de rechazo (refusal) eliminado mediante técnicas de cirugía de representaciones, sin emplear LoRA ni fine-tuning supervisado. El modelo conserva la arquitectura original de tipo Mixture-of-Experts (MoE) con 35B parámetros totales y 3B activos, e incorpora una arquitectura híbrida que combina Gated DeltaNet con Qwen Sparse Attention, además de Hyper-Connections y capacidad multimodal (image-text-to-text).

La relevancia de esta variante radica en que, según la model card, logra eliminar las respuestas de rechazo manteniendo o mejorando el rendimiento en tareas de código, STEM y razonamiento de nivel graduado respecto al modelo base. El contexto nativo declarado es de 1M tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo. El pipeline declarado es image-text-to-text, lo que confirma soporte de entrada de imágenes.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y está pensado para investigación, red-teaming, evaluación y experimentación local. En el momento de la consulta, el repositorio registra 0 descargas y 0 likes, y fue creado el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 55.964.637.040 (dato real de safetensors); la model card declara 35B totales |
| Parametros activos | 3B (según la model card) |
| Longitud de contexto | 1M tokens nativo (hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas) |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones específicas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token. Combina capas de atención lineal recurrente (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), e incorpora Hyper-Connections en el flujo residual. Dispone de 40 capas y un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`. Es multimodal (image-text-to-text) y soporta Multi-Token Prediction (MTP).

La variante OBLITERATED se construye mediante un proceso sin LoRA ni fine-tuning, descrito en la model card en tres fases: (1) recolección de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las principales componentes de razonamiento (retención media de CoT de 0,969); (2) cirugía iterativa de representaciones en cuatro pasadas con ponderación SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas 6 a 39), dejando intactos los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x, capas 20-39 a 1,65x), una lexotomía de solo salida de 37 tokens sobre boilerplate de rechazo en `lm_head.weight` y un ajuste de 1,03x en la salida de CoT. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking nativo (traza de razonamiento delimitada por etiquetas think).
- Generación de código y ejecución de tareas de programación (HumanEval evaluado con pass@1 ejecutable).
- Razonamiento matemático y STEM de nivel graduado (MMLU-Pro, GPQA Diamond).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling, según los tags del repositorio (`endpoints_compatible`).
- Capacidades agénticas de horizonte largo gracias a la ventana de 1M tokens y a la asignación recomendada de hasta 262.144 tokens de razonamiento.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Multi-Token Prediction (MTP) preservado tras la modificación.
- Eliminación de rechazos (uncensored/abliterated): la model card reporta 0 rechazos duros en el corpus de 842 prompts a 2K tokens.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, lo que facilita auditar sesgos, robustez y comportamientos límite en pipelines de evaluación de alineamiento.
- Generación de código en producción: con HumanEval pass@1 del 96,34% en modo determinista (T=0.0) y soporte de tool calling, puede integrarse en pipelines de CI/CD para generación de tests, parcheo automático y revisión de código.
- Razonamiento STEM de nivel graduado: el rendimiento en GPQA Diamond (96,6% de precisión sobre las alcanzadas a T=0.7) lo hace adecuado para asistencia en investigación científica y resolución de problemas de física, química y biología avanzadas.
- Análisis de documentos largos y multimodal: con 1M tokens de contexto y entrada de imágenes, puede procesar informes extensos con figuras, contratos o documentación técnica en una sola pasada.
- Agentes autónomos de horizonte largo: la ventana de contexto y la asignación de tokens de razonamiento (hasta 262.144) permiten tareas multi-paso con planificación sostenida, como automatización de flujos de trabajo o navegación web asistida.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o contenido exploratorio donde el modelo base aplicaría filtros de rechazo, en entornos locales controlados.
- Investigación sobre mecanismos de rechazo: la técnica de cirugía de representaciones documentada permite estudiar cómo se codifica el refusal en modelos MoE híbridos y comparar subespacios entre capas.

## Benchmarks y rendimiento

Datos publicados en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. La columna OBLITERATED a T=0.0 usa prompts, decodificación y presupuestos de tokens idénticos al modelo base.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión sobre alcanzadas) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier, 2K) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks adicionales (p. ej. MMLU completo, GSM8K, MATH) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55.964.637.040 parámetros x 2 bytes), más overhead de activaciones y caché KV; se requieren múltiples GPU de 80 GB o una configuración multi-nodo.
- Cuantización GGUF: el repositorio incluye pesos GGUF, lo que permite reducir el footprint; las cuantizaciones concretas (Q4_K_M, Q8_0, etc.) no están detalladas en la información disponible.
- GPU recomendadas: para bf16, H100 80GB en configuración multi-GPU (2-4 unidades) o A100 80GB; para cuantizaciones agresivas, es posible que quepa en una sola GPU de 80 GB, aunque no se confirma.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 ni en cuantizaciones moderadas; solo sería viable en configuraciones multi-GPU de consumo con cuantización muy agresiva, sin datos confirmados.
- Despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--trust-remote-code`, `--max-model-len 131072`), y presumiblemente llama.cpp/Ollama para los pesos GGUF, aunque no se detalla.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B / 3B (MoE) | 1M | Apache 2.0 | Variante sin rechazos, multimodal, benchmarks propios |
| Qwen4-35B-A3B (stock) | 35B / 3B (MoE) | 1M | Apache 2.0 | Modelo base; rechazos activos; referencia directa en benchmarks |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación del mecanismo de rechazo puede producir contenido dañino, ilegal o inapropiado; el autor declara que el modelo se ofrece "as-is" para investigación y red-teaming, sin asumir responsabilidad por el uso.
- Riesgo elevado de alucinación en dominios especializados, especialmente al operar en modo thinking con presupuestos de tokens elevados; la model card no reporta métricas de factualidad.
- Los benchmarks presentados son internos y autoevaluados por el autor; no han sido verificados de forma independiente y el corpus Gauntlet es propietario.
- El rendimiento en MMLU-Pro 68 (slice frontier) es ligeramente inferior al stock (57/68 frente a 58/68), lo que sugiere posibles regresiones en algunas áreas de conocimiento.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Discrepancia entre los 35B declarados en la model card y los 55.964.637.040 parámetros reales de safetensors; conviene verificar el conteo exacto antes de dimensionar infraestructura.
- Requiere versiones recientes de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad legal recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Savemecat/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
