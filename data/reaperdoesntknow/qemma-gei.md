# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo de generacion de texto de aproximadamente 1.000 millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un modelo hibrido construido a nivel de pesos: fusiona el cuerpo y el MLP de Gemma-3 (1B) con el mecanismo de atencion y la cabeza de Qwen-3 (0.6B), proyectando y alineando las dimensiones ocultas a las de Gemma. No emplea adaptadores ni LoRA, sino una fusion directa de tensores.

El modelo parte de un checkpoint previo (Qemma-redux) al que se le aplico una segunda fusion con Qwen3-0.6B e incorporo escalado de RoPE de tipo Yarn con una ratio 1:1 respecto a `max_position_embeddings`. Posteriormente se sometio a un ajuste supervisado (SFT) orientado a seguir instrucciones y a razonamiento paso a paso, empleando Ultrachat-200k y MathInstruct.

Es relevante en el contexto de la investigacion sobre fusion de modelos heterogeneos: demuestra que es posible combinar arquitecturas distintas (Gemma y Qwen) a nivel de pesos manteniendo coherencia funcional, y lo enmarca en el marco teorico "Discrepancy Calculus" del autor. Su tamano contenido (menos de 1B parametros reales en safetensors) lo hace apto para experimentacion en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: cuerpo/MLP de Gemma-3 + atencion/cabeza de Qwen-3, fusion a nivel de pesos |
| Parametros totales | 999.891.712 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; usa RoPE scaling Yarn 1:1 sobre `max_position_embeddings` |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; sin GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | OSL-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors |
| Capas | 26 |
| Dimension oculta | 1152 |
| Dimension MLP | 6912 |
| Cabezas de atencion | 4 x 256 (regrupadas al estilo Gemma) |
| Tokenizer | Gemma-3 (con chat template propio) |
| Tamano del repo | 8.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 26 capas con dimension oculta de 1152 y MLP de 6912, heredando el backbone de Gemma-3 (1B). La atencion, en cambio, proviene de Qwen-3 (0.6B) y se reagrupa en 4 cabezas de 256 dimensiones para encajar con la configuracion de Gemma. La fusion se realiza a nivel de tensores, con proyeccion y alineacion de embeddings tras la fusion. Se incorpora escalado de RoPE tipo Yarn con ratio 1:1 sobre la longitud maxima de posiciones original, lo que permite extender el contexto efectivo.

El entrenamiento consta de dos fases: aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de post-fusion (8 pasos) para realinear embeddings, y finalmente unos 256 pasos de SFT sobre la mezcla de TIGER-Lab/MathInstruct y Ultrachat-200k. No se documenta RLHF ni DPO. El modelo se enmarca en el framework "Discrepancy Calculus" del autor, que interpreta las singularidades del entrenamiento (plateaus de perdida, colapso de modos) como senales estructurales, y en el que la "Ghost Imprinting" describe la transferencia de conocimiento entre modelos via topologia del espacio de pesos.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia (`<|user|>` / `<|assistant|>`).
- Razonamiento paso a paso, con soporte de etiquetas think para estructurar el razonamiento.
- Seguimiento de instrucciones (instruction following) tras el SFT.
- Razonamiento matematico basico, reforzado por el entrenamiento con MathInstruct.
- Asistencia en codigo y analisis (mencionado en la model card como uso previsto).
- Capacidad de servir como base para SFT/RLHF adicionales.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta vision ni audio (aunque el backbone Gemma-3 es multimodal, esta variante es `gemma3_text`).
- Multilingue: solo ingles declarado.

## Casos de uso

- Experimentacion en fusion de modelos: util como caso de estudio reproducible de merge de pesos entre arquitecturas distintas (Gemma + Qwen) para investigadores que estudian tecnicas de model merging.
- Prototipado de asistentes conversacionales en ingles: con menos de 1B parametros reales, puede desplegarse en una sola GPU consumer para iterar rapidamente sobre prompts y plantillas de chat.
- Generacion de razonamiento estructurado: las etiquetas think permiten obtener trazas de razonamiento paso a paso utiles para generar datos de destilacion o evaluar cadenas de pensamiento.
- Resolucion de problemas matematicos de nivel basico: el SFT con MathInstruct lo hace adecuado para tareas aritmeticas y de razonamiento cuantitativo simple en entornos de investigacion.
- Base para fine-tuning posterior: su tamano y formato safetensors facilitan el SFT/RLHF sobre dominios especificos con recursos limitados.
- Educacion e investigacion academica: analisis de como la fusion de atencion y MLP de modelos distintos afecta a la coherencia y a la calidad del texto generado.
- Evaluacion comparativa de tecnicas de RoPE scaling: al incorporar Yarn 1:1, sirve para medir el impacto del escalado posicional en contextos largos dentro de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos (~1B parametros a 2 bytes), mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- En cuantizacion de 8 bits: ~1 GB; en 4 bits: ~0,5-0,7 GB (estimacion; no hay GGUF oficial publicado, habria que convertir).
- GPU recomendadas: cualquier GPU consumer moderna con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento o SFT, se recomienda A100/H100 o RTX 4090.
- Cabe holgadamente en GPU consumer; el repo ocupa 8 GB pero los pesos reales son ~2 GB en bf16.
- Opciones de despliegue: transformers (soporte nativo, `gemma3_text`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). Para llama.cpp/Ollama habria que generar GGUF previamente, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qemma-GEI | ~1B | no disponible (RoPE Yarn 1:1) | OSL-3.0 | Hugging Face |
| Gemma-3 1B (base) | 1B | 32k (segun model card oficial de Gemma-3) | Gemma Terms of Use | Hugging Face |
| Qwen3-0.6B | 0.6B | 32k (extensible) | Apache 2.0 | Hugging Face |
| Qemma-redux (base del autor) | ~1B | no disponible | OSL-3.0 | Hugging Face |

Comparativa de rendimiento: no disponible (no hay benchmarks publicados para Qemma-GEI). La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor lo advierte explicitamente; no apto para decisiones criticas de seguridad, medicas, legales o financieras.
- Solo ingles declarado; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- La fusion de arquitecturas heterogeneas (Gemma + Qwen) es experimental; no hay evaluacion publica de calidad ni de estabilidad en produccion.
- Licencia OSL-3.0: permite uso comercial pero impone obligaciones de compartir el codigo fuente de obras derivadas bajo la misma licencia; revisar compatibilidad antes de integrar en productos propietarios.
- Contexto efectivo no documentado con claridad; el RoPE Yarn 1:1 no garantiza una ventana extendida sin validacion empirica.
- El modelo forma parte de un portafolio de investigacion con pocos likes y descargas moderadas (2194 descargas, 1 like); no hay validacion independiente de la comunidad.
- Sin soporte documentado de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio ocupa 8 GB frente a los ~2 GB de pesos, lo que sugiere artefactos adicionales (tensorboard, checkpoints) que conviene revisar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus (paper): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale (paper): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Dataset Ultrachat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
