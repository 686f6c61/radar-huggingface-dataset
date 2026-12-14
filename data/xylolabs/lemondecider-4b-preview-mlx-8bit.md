# Xylolabs/LemonDecider-4B-preview-MLX-8bit

## Resumen

LemonDecider-4B-preview-MLX-8bit es una cuantización calibrada en formato MLX de 8 bits del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No se trata de un modelo generativo al uso: es un modelo de decisión que responde preguntas tipadas sobre un estado de texto o JSON estructurado y devuelve probabilidades calibradas de elección, una probabilidad sí/no (denominada noul) o una puntuación ordinal, todo en un único forward pass, sin generar texto de respuesta ni mantener un bucle de conversación.

El modelo subyacente, identificado en la documentación como LemonJev 4B, emplea un backbone Qwen3.5-4B de arquitectura híbrida (atención lineal combinada con atención completa periódica) y añade una cabeza de decisión consistente en un readout lineal sobre el estado oculto final, con capacidad para hasta 255 opciones. La versión de Xylolabs elimina los pesos visuales no utilizados (297 tensores, 0,67 GB), ya que el modelo es solo de texto, y proporciona un runtime nativo en MLX (`lemondecider_mlx.py`) que no requiere PyTorch ni transformers.

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia local en Apple Silicon con una fidelidad prácticamente idéntica al original en BF16: según las métricas publicadas, mantiene un 100 % de coincidencia top-1 sobre 75 peticiones de decisión retenidas y una KL de decisión de 0,000076. Está pensada para desarrolladores que necesiten clasificación de decisiones estructuradas en Mac con memoria unificada de 16 GB o más.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5-4B (atención lineal + atención completa periódica) con cabeza de decisión lineal (readout) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantización | 8 bits, group_size=64, affine (calibrada con OBS/GPTQ); existen variantes hermanas de 6 y 4 bits |
| Idiomas soportados | EN/ZH/KO en los conjuntos de calibración y evaluación; no se declara una lista oficial de idiomas |
| Licencia | Apache 2.0 (pesos del backbone); componentes del protocolo de decisión bajo MIT |
| Formato de pesos | safetensors (MLX), 4,47 GB, 8,50 bpw efectivos |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en su variante híbrida, que combina capas de atención lineal con capas de atención completa periódica; en las capas de atención completa se usa atención no causal con SDPA. Sobre el estado oculto final, en la posición del último token no de padding, se aplica un readout lineal que produce directamente distribuciones sobre hasta 255 opciones, probabilidades sí/no o puntuaciones ordinales. La precisión original es BF16 con postprocesado de probabilidades en FP32.

La cuantización de Xylolabs se realizó con OBS/GPTQ sobre 128 prompts de decisión en inglés, chino y coreano. La precisión por clase de tensor es la siguiente: 200 proyecciones principales de lenguaje en 8 bits con group_size=64 affine; 48 puertas de recurrencia Gated DeltaNet (`in_proj_a`, `in_proj_b`) en 8 bits con group_size=64; `embed_tokens` en 8 bits con group_size=64; y `readout.weight`, layer norms, `conv1d`, `A_log` y `dt_bias` en BF16/FP32 sin pérdida. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Clasificación de decisiones tipadas: responde preguntas de tipo `choice` (elección entre opciones), `noul` (probabilidad sí/no) y `score` (puntuación ordinal) sobre un estado de texto o JSON estructurado.
- Salida de probabilidades calibradas en un único forward pass, sin generación de texto ni bucle conversacional.
- Soporte de hasta 255 opciones por pregunta.
- Procesamiento de contexto largo: hasta 262.144 tokens por pregunta, con error explícito si se excede el límite en lugar de truncar silenciosamente.
- Entrada de texto y JSON estructurado exclusivamente; rechaza imágenes y vídeo (los pesos visuales fueron eliminados).
- Evaluado en inglés, chino y coreano; no se declara soporte multilingüe oficial más allá de esos idiomas.
- No dispone de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes generativos: su función es la clasificación de decisiones.
- Runtime nativo MLX sin dependencia de PyTorch ni transformers.

## Casos de uso

- Clasificación de intenciones en atención al cliente: dado el texto de una reclamación, el modelo devuelve la distribución de probabilidad sobre intenciones predefinidas (reembolso, logística, cuenta) en una sola pasada, lo que permite enrutar tickets sin generar respuestas.
- Moderación y triaje de contenido: con la modalidad `noul` se obtiene una probabilidad calibrada de sí/no para decidir si un texto requiere revisión humana, aprovechando el contexto de 262.144 tokens para documentos largos.
- Puntuación ordinal en encuestas y feedback: la modalidad `score` permite asignar una puntuación ordinal directamente sobre el texto del cliente, útil para priorización automática de casos.
- Extracción de decisiones sobre estados JSON: en pipelines de automatización, el modelo recibe un estado estructurado y responde preguntas tipadas sobre él, integrándose como un paso de decisión determinista en lugar de un LLM generativo.
- Evaluación de agentes y sistemas de decisión: al devolver probabilidades calibradas, sirve como componente de evaluación o como política de selección en sistemas que necesitan comparar opciones con incertidumbre cuantificada.
- Inferencia local en Apple Silicon para prototipado: con el runtime MLX incluido y 4,47 GB de pesos, se puede desplegar en un Mac con 16 GB de memoria unificada para pruebas de concepto sin infraestructura GPU.
- Procesamiento de documentos multilingües EN/ZH/KO: clasificación de decisiones sobre textos en esos tres idiomas, que son los cubiertos por la calibración y la evaluación publicadas.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a PyTorch BF16, medidas sobre 75 peticiones de decisión retenidas (`choice`, `noul`, `score` en EN/ZH/KO más `example.json`):

| Cuantización | Tamaño | KL de decisión | Coincidencia top-1 | PCC de logits válidos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y su evaluación se centra en la fidelidad de la cuantización.

## Requisitos de hardware

- VRAM/memoria estimada: 4,47 GB de pesos en 8 bits; se recomienda Apple Silicon con 16 GB o más de memoria unificada para la máxima fidelidad.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16 GB o superior; el runtime es MLX, por lo que no se contemplan GPU NVIDIA en esta build.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más; las variantes de 6 y 4 bits reducen el requisito a 3,42 GB y 2,53 GB respectivamente.
- Opciones de despliegue: runtime nativo MLX incluido (`lemondecider_mlx.py`), con dependencias `mlx>=0.24`, `numpy`, `tokenizers`, `jinja2` y `huggingface_hub`; no requiere PyTorch ni transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-8bit | no disponible | 262.144 tokens | Clasificación de decisiones (choice/noul/score) | Apache 2.0 + MIT | Hugging Face (MLX) |
| LemonDecider-4B-preview (original) | no disponible | 262.144 tokens | Clasificación de decisiones | Apache 2.0 + MIT | Hugging Face (PyTorch) |
| LemonDecider-4B-preview-MLX-6bit | no disponible | 262.144 tokens | Clasificación de decisiones | Apache 2.0 + MIT | Hugging Face (MLX) |
| LemonDecider-4B-preview-MLX-4bit | no disponible | 262.144 tokens | Clasificación de decisiones | Apache 2.0 + MIT | Hugging Face (MLX) |

No se dispone de información sobre modelos de terceros comparables en la misma categoría de clasificación de decisiones tipadas.

## Limitaciones y advertencias

- El modelo es solo de texto y JSON estructurado; rechaza entradas de imagen y vídeo, y los pesos visuales fueron eliminados deliberadamente.
- No genera texto: no es adecuado para tareas de generación, chat, código o matemáticas; su salida son probabilidades y puntuaciones.
- Si una petición supera el límite de 262.144 tokens, el modelo lanza un error en lugar de truncar, lo que exige gestionar ese caso en producción.
- La evaluación de fidelidad se limita a 75 peticiones retenidas en EN/ZH/KO; no hay datos de rendimiento en otros idiomas ni en dominios distintos a los de calibración.
- No se han publicado datos sobre sesgos, tasa de alucinación (en el sentido de calibración errónea) ni comportamiento fuera de distribución.
- La licencia Apache 2.0 cubre los pesos del backbone (Qwen3.5, Copyright 2026 Alibaba Cloud), mientras que los componentes del protocolo de decisión están bajo MIT (Copyright 2026 Denis Yarats); conviene revisar el archivo NOTICE para el uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- El runtime está atado a MLX y Apple Silicon; no hay soporte documentado para otras plataformas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 6 bits: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit/blob/main/accuracy-by-size.csv
