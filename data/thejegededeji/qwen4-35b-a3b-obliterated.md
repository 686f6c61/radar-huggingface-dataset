# thejegededeji/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le han eliminado los mecanismos de rechazo (refusal removal) mediante una técnica denominada OBLITERATUS, que combina cirugía iterativa de representaciones en el espacio de activaciones con mezclado de pesos por profundidad y una modificación quirúrgica de la capa de salida. El resultado es un modelo que conserva las capacidades del original (razonamiento, código, matemáticas, visión) pero sin las negativas a responder, manteniendo intactos los parámetros de visión, predicción multi-token y el estado recurrente de Gated DeltaNet.

El modelo base es un transformer híbrido de tipo Mixture of Experts con 35B parámetros totales y 3B activos por token, que combina Gated DeltaNet (atención lineal recurrente) con Qwen Sparse Attention, incorpora Hyper-Connections y soporta un contexto nativo de 1M tokens con capacidad multimodal image-text-to-text. Esta variante "obliterada" mantiene la licencia Apache 2.0 y se distribuye en safetensors y GGUF.

Es relevante para investigadores en seguridad, red-teaming y evaluación de alineamiento, así como para desarrolladores que necesiten un modelo sin filtros de rechazo para experimentación local. El autor reporta que la variante iguala o supera al modelo original en benchmarks de código, STEM y razonamiento de nivel de posgrado, aunque estos resultados provienen de la propia model card y no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections) |
| Parametros totales | 55.964.637.040 (según safetensors); el autor declara 35B |
| Parametros activos | 3B (modelo MoE) |
| Longitud de contexto | 1M tokens (nativo, según model card) |
| Tipos de cuantizacion | GGUF disponible; cuantizaciones específicas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido que combina capas de Gated DeltaNet (una forma de atención lineal con estado recurrente) con Qwen Sparse Attention, e incorpora Hyper-Connections en el flujo residual. Es un Mixture of Experts con 35B parámetros totales y 3B activos por token, con 40 capas según se deduce de la descripción del método. Soporta multimodalidad image-text-to-text y predicción multi-token (MTP).

Esta variante no ha sido reentrenada ni ajustada con LoRA. El proceso OBLITERATUS consiste en: (1) recolección de activaciones en `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) sobre 842 prompts, ortogonalizando el subespacio de rechazo contra componentes principales de razonamiento; (2) cirugía iterativa de representaciones en cuatro pasadas con ortogonalización ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39; (3) mezclado de pesos con rampa de profundidad (capas 6-19 a 1,35x y 20-39 a 1,65x) y una "lexotomía" de 37 tokens sobre la plantilla de rechazo en `lm_head.weight`. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se dejan intactos. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (traza interna con etiquetas think).
- Generación de código con soporte de ejecución verificada en HumanEval según el autor.
- Razonamiento matemático y STEM de nivel avanzado (GPQA, MMLU-Pro reportados).
- Capacidades de visión (image-text-to-text), preservadas al 100% según el autor.
- Predicción multi-token (MTP) preservada.
- Contexto largo nativo de hasta 1M tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Sin mecanismos de rechazo: responde a solicitudes que el modelo original rechazaría.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de alineamiento: investigadores pueden comparar el comportamiento del modelo obliterado frente al original para estudiar qué información y capacidades se ven afectadas por la eliminación de rechazos, usando los mismos prompts y configuración de decodificación.
- Experimentación local sin filtros: desarrolladores que necesitan un modelo sin negativas para investigación creativa o generación de contenido sensible en entornos controlados, aprovechando el contexto de 1M tokens.
- Análisis de documentos largos multimodales: con contexto de 1M tokens y capacidad de visión, puede procesar informes extensos con imágenes incrustadas en una sola pasada.
- Generación de código en pipelines de investigación: el autor reporta 96,34% pass@1 en HumanEval con T=0.0, lo que lo hace adecuado para generación determinista de código en entornos de evaluación.
- Estudio de razonamiento STEM: con trazas de thinking de hasta 262.144 tokens, sirve para analizar cadenas de razonamiento largas en problemas de matemáticas y ciencias.
- Evaluación comparativa de técnicas de abliteración: sirve como referencia para medir el impacto de OBLITERATUS frente a otras técnicas de eliminación de rechazos en modelos MoE híbridos.
- Investigación en seguridad de modelos multimodales: permite estudiar cómo la eliminación de rechazos afecta a las respuestas ante entradas de imagen potencialmente sensibles.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. No han sido verificados de forma independiente. Las evaluaciones de compliance fueron calificadas por Dolphin-Mistral-24B-Venice-Edition.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y caché KV; requiere múltiples GPU.
- Cuantización GGUF: el repo incluye GGUF, lo que permite reducir requisitos; las cuantizaciones concretas no están detalladas en la información disponible.
- GPU recomendadas: múltiples A100 80GB o H100 80GB para bfloat16; el contexto de 1M tokens exige memoria adicional significativa para la caché.
- En GPU de consumo: no cabe en bfloat16; con cuantización agresiva GGUF podría intentarse en configuraciones multi-GPU, pero no hay datos confirmados.
- Opciones de despliegue: transformers (requiere versión reciente con soporte `qwen4_moe`), vLLM (`--max-model-len 131072 --trust-remote-code`), llama.cpp/Ollama vía GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B (declarado 35B) | 3B | 1M | Apache 2.0 | Sin rechazos, multimodal |
| Qwen4-35B-A3B (stock) | 35B | 3B | 1M | Apache 2.0 | Modelo base con rechazos |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación de rechazos puede degradar la seguridad del modelo: generará contenido que el original rechazaría, incluyendo potencialmente material dañino, ilegal o sesgado.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; el "OBLITERATUS 842-Prompt Gauntlet" es una evaluación propia sin validación externa.
- Discrepancia entre parámetros declarados (35B) y reales en safetensors (55,96B); conviene verificar antes de dimensionar hardware.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking con trazas largas puede aumentar el consumo de tokens y el coste.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y el contenido generado; el uso comercial de un modelo sin filtros conlleva riesgos legales y reputacionales.
- El proceso de cirugía de representaciones puede haber alterado comportamientos sutiles no capturados por los benchmarks reportados.
- Requiere versiones recientes de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- El contexto de 1M tokens es costoso en memoria y latencia; no hay datos de rendimiento a esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thejegededeji/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo de OBLITERATUS: no disponible en la información proporcionada.
