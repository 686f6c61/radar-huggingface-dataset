# robbobshiskabob/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B desarrollado por el usuario robbobshiskabob, que aplica la técnica de "abliteration" (eliminación de rechazos) sobre el modelo base de Qwen. Se trata de un modelo de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, que combina arquitecturas Gated DeltaNet y Qwen Sparse Attention, con soporte multimodal (image-text-to-text) y una ventana de contexto nativa de 1M tokens.

El modelo resuelve el problema de los rechazos ("refusals") en modelos alineados, ofreciendo respuestas sin las restricciones de seguridad típicas del modelo original, manteniendo supuestamente el rendimiento en tareas de código, STEM y razonamiento. Según la model card, el proceso preserva intactos los parámetros de visión, Multi-Token Prediction (MTP) y el estado recurrente de Gated DeltaNet.

Es relevante para investigadores en seguridad, red-teaming y evaluación de modelos, así como para experimentación local. La fecha de creación indicada (2026-12-06) y las descargas a cero sugieren un lanzamiento muy reciente o escasa difusión. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections; multimodal (image-text-to-text) |
| Parametros totales | 55.964.637.040 (~56B según safetensors); la model card indica 35B totales |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | GGUF disponible en el repo; otras no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina capas de Gated DeltaNet (un mecanismo de atención lineal recurrente) con Qwen Sparse Attention, además de Hyper-Connections para el flujo residual. Incluye capacidades multimodales (procesamiento de imagen y texto) y Multi-Token Prediction (MTP). La ventana de contexto nativa es de 1M tokens.

La variante OBLITERATED no realiza fine-tuning ni LoRA: aplica "Zero-LoRA Iterative Representation Surgery" sobre el modelo base. El proceso consta de tres pasos según la model card: (1) recolección de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra componentes principales de razonamiento; (2) cirugía iterativa en cuatro pasos sobre proyecciones de salida de atención y expertos (capas 6-39), dejando intactos visión, MTP y estado recurrente de DeltaNet; (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1.35x, 20-39 a 1.65x) y una "lexotomía" de 37 tokens en `lm_head.weight` sobre plantillas de rechazo. No se especifican datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" (traza de razonamiento interna).
- Generación de código y matemáticas (HumanEval, MMLU-Pro, GPQA reportados en la model card).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Multi-Token Prediction (MTP) preservado.
- Contexto largo de hasta 1M tokens, con recomendación de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas.
- Modo no-thinking configurable (`enable_thinking=False` / `reasoning_effort="off"`).
- Eliminación de rechazos (uncensored): respuestas sin negativas de seguridad según las métricas del autor.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el modelo base rechazaría, útil para auditar comportamientos y construir conjuntos de datos adversarios en laboratorios de seguridad.
- Investigación sobre alineación y ablación: sirve para estudiar cómo la eliminación de direcciones de rechazo afecta al rendimiento en razonamiento, comparando contra el modelo stock con los mismos prompts y presupuestos de tokens.
- Generación de código en entornos controlados: con HumanEval reportado de 96,34% pass@1 en modo greedy, puede integrarse en pipelines internos de generación y revisión de código donde no se requieran filtros de contenido.
- Razonamiento STEM de posgrado: GPQA Diamond y MMLU-Pro reportados sugieren uso en asistentes de investigación para problemas científicos complejos, aprovechando la traza de razonamiento larga.
- Procesamiento de documentos largos multimodales: la ventana de 1M tokens y la entrada imagen-texto permiten analizar informes extensos con figuras en una sola pasada.
- Experimentación local y creativa: la disponibilidad de GGUF facilita su despliegue en hardware de consumo para escritura creativa sin restricciones de contenido.
- Evaluación comparativa de técnicas de abliteration: como referencia para medir la eficacia de métodos de eliminación de rechazos frente a otras variantes.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluaciones de cumplimiento calificadas por Dolphin-Mistral-24B-Venice-Edition):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Estos resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: en bfloat16, el repo ocupa 206,5 GB; se requiere un nodo multi-GPU (varias A100/H100 de 80 GB) para inferencia completa. Con cuantización GGUF (Q4) podría reducirse a aproximadamente 30-40 GB, aunque no se especifican los niveles exactos disponibles.
- GPU recomendadas: H100 80 GB, A100 80 GB en configuración multi-GPU para precisión completa; para GGUF cuantizado, GPUs de consumo con 24 GB (RTX 4090) o 48 GB podrían resultar viables.
- Cabe en GPU de consumo: solo con cuantización GGUF agresiva; el tamaño completo no cabe en ninguna GPU de consumo.
- Opciones de despliegue: transformers (requiere versión reciente con soporte `qwen4_moe`), vLLM (comando de ejemplo en la model card con `--max-model-len 131072`), llama.cpp/Ollama mediante los GGUF del repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (MoE híbrida) | 1M | Apache 2.0 | Variante sin rechazos, multimodal |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base alineado con rechazos |
| Alternativas abliterated de otros modelos | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Eliminación intencionada de rechazos: el modelo generará contenido que el modelo base rechazaría, con riesgo de producir material dañino, ilegal o sesgado.
- Riesgo de alucinación: no se han publicado evaluaciones independientes de factualidad; los benchmarks del autor no cubren esta dimensión.
- Los benchmarks reportados proceden del propio autor, con un evaluador automático (Dolphin-Mistral-24B-Venice-Edition) y sin verificación externa; deben tratarse con cautela.
- Idiomas soportados no documentados oficialmente en esta ficha.
- Discrepancia entre el nombre (35B) y el recuento de safetensors (~56B); conviene verificar el tamaño real antes de aprovisionar hardware.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y el contenido generado; el uso en producción requiere evaluación legal y de seguridad propia.
- El proceso de abliteration puede degradar sutilmente capacidades no evaluadas (multilingüismo, seguimiento de instrucciones, seguridad), no cubiertas por los benchmarks presentados.
- Descargas y likes a cero en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robbobshiskabob/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
