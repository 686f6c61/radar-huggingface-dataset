# reaperdoesntknow/Qemma-GEI

## Resumen

Qemma-GEI es un modelo híbrido de generación de texto desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos abiertos: el cuerpo MLP de Gemma-3 (1B) y el módulo de atención de Qwen-3 (0.6B), proyectados y alineados al tamaño oculto de Gemma. Sobre esa base fusionada se aplicó un ajuste supervisado (SFT) orientado a instrucciones y razonamiento paso a paso, y una segunda ronda de merge con Qwen3-0.6B con escalado de RoPE tipo YaRN.

El modelo tiene 999.891.712 parámetros, 26 capas con dimensión oculta de 1152 y MLP de 6912, y utiliza el tokenizador y la plantilla de chat de Gemma-3. Se distribuye en formato safetensors (tamaño de repositorio de 8,0 GB, con múltiples pesos por variante de precisión) y acumula 2110 descargas en el Hub. Su interés reside en ser un experimento de fusión inter-arquitectura: mezcla atención y cuerpo de dos familias distintas sin adaptadores, con escalado de contexto mediante YaRN.

La nomenclatura "GEI" remite al marco teórico del autor, "Gap Envelope Integral", y el modelo forma parte de la línea Discrepancy Calculus (DISC), una propuesta de análisis de discontinuidades en el entrenamiento. Es un modelo pequeño orientado a investigación, no a despliegues de producción críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gemma-3 + Qwen-3 (cuerpo MLP de Gemma-3, atención estilo Qwen-3) |
| Parametros totales | 999.891.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada; se aplica RoPE Scaling YaRN con ratio 1:1 respecto a `max_position_embeddings` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se recomienda bfloat16 en la guía de inicio rápido) |
| Idiomas soportados | Inglés (en) |
| Licencia | osl-3.0 (Open Software License 3.0) |
| Formato de pesos | safetensors |

**Datos arquitectónicos adicionales** (de la model card):

| Parametro | Valor |
|---|---|
| Capas | 26 |
| Dimensión oculta | 1152 |
| Tamaño MLP | 6912 |
| Cabezas de atención | 4 × 256 (reagrupadas al estilo Gemma) |
| Tokenizador | Gemma-3 (plantilla de chat en `chat_template.jinja`) |
| Ventana de contexto efectiva | no disponible (RoPE Scaling YaRN con ratio 1:1 sobre `max_position_embeddings`) |
| Modelo base | reaperdoesntknow/Qemma-redux |
| Librería | transformers |
| Tamaño del repositorio | 8,0 GB |
| Descargas | 2110 |
| Likes | 1 |
| Creado | 2025-11-09 |
| Actualizado | 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura combina el cuerpo Transformer de Gemma-3 (26 capas, dimensión oculta 1152, MLP de 6912) con módulos de atención de Qwen-3, reordenados a 4 cabezas de 256 dimensiones al estilo de Gemma. La fusión se realiza a nivel de pesos, sin adaptadores, mediante una lógica de fusión por capa y alineación posterior de los embeddings. El modelo base es una versión previa ("Qemma-redux"), y esta variante GEI añade un segundo merge con Qwen3-0.6B junto con escalado de RoPE tipo YaRN (ratio 1:1 respecto a `max_position_embeddings`). La razón exacta entre las dimensiones ocultas de ambos modelos y cómo se proyectan los tensores Qwen al espacio de Gemma no está documentada en detalle.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start con `HuggingFaceH4/ultrachat_200k`, seguidos de una ronda breve de post-fusión (8 pasos) para realinear los embeddings, y aproximadamente 256 pasos de SFT con `TIGER-Lab/MathInstruct` más `HuggingFaceH4/ultrachat_200k`. Se usó TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu y Datasets 4.4.1. No se reporta RLHF ni DPO. La model card menciona el formato de razonamiento paso a paso mediante etiquetas think y `<reasoning_step>` en el ejemplo de generación.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat Gemma-3.
- Seguimiento de instrucciones y razonamiento paso a paso (SFT sobre ultrachat_200k y MathInstruct).
- Resolución de problemas matemáticos básicos gracias al ajuste con MathInstruct.
- Formato de razonamiento con etiquetas think y `<reasoning_step>` en los prompts de ejemplo.
- Asistencia en análisis y ayuda general (código limitado, según la model card, que describe el uso previsto como "code/help, analysis").
- Preparado para continuar con SFT/RLHF adicionales (la model card lo señala explícitamente como caso de uso).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso avanzado: no disponible.
- Capacidades multilingües más allá del inglés: no disponibles.
- Visión, audio: no disponibles (es un modelo exclusivamente de texto).

## Casos de uso

- **Investigación en técnicas de fusión de modelos**: el modelo sirve para estudiar fusiones inter-arquitectura (Gemma + Qwen) sin adaptadores y evaluar el efecto del escalado RoPE YaRN sobre la coherencia a distintas longitudes.
- **Prototipado de asistentes conversacionales en inglés**: con ~1B parámetros y plantilla de chat Gemma-3, puede ejecutarse en local para validar flujos de conversación multi-turno antes de escalar a modelos mayores.
- **Generación de explicaciones paso a paso**: el SFT sobre ultrachat_200k y MathInstruct lo hace adecuado para prompts instructivos que esperan razonamiento encadenado con las etiquetas think y `<reasoning_step>`.
- **Punto de partida para ajustes específicos**: por su tamaño (~1B parámetros) se puede continuar con SFT/RLHF en una sola GPU de consumo o con un par de GPUs en cloud, según la model card.
- **Estudio de fallos de fusión y alineación de embeddings**: la lógica de fusión por capa y la ronda de realineación de embeddings son un escenario experimental para medir qué capas se degradan en la mezcla.
- **Evaluación comparativa de modelos pequeños híbridos**: útil como baseline frente a Gemma-3 1B y Qwen3-0.6B en tareas de instrucción en inglés, se comparan calidad, coherencia y tasas de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con ~1.000 millones de parámetros, en bfloat16 (recomendado en la guía rápida) se requieren del orden de 2 GB de pesos más memoria de activaciones y caché KV; en fp32 se duplica. La model card no publica cifras exactas de VRAM.
- **GPU recomendadas para producción de la variante**: el ejemplo de la model card usa `torch_dtype=torch.bfloat16`, compatible con GPUs con soporte BF16 (A100, H100, RTX 30/40/50, AMD RX 7000 en adelante).
- **Compatibilidad con GPU de consumo**: por tamaño (~1B, 26 capas, 4 cabezas), cabe en GPUs de consumo con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) en BF16 o cuantizado a 4 bits (menos de 1 GB de pesos).
- **Opciones de despliegue**: la model card usa Transformers con `AutoTokenizer` y `AutoModelForCausalLM`; el Hub marca compatibilidad con text-generation-inference y `endpoints_compatible`. No hay archivos GGUF en la información proporcionada, por lo que llama.cpp/Ollama no están confirmados por el autor (aunque la arquitectura es híbrida y podría requerir soporte específico); vLLM no está indicado por el autor.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qemma-GEI | 999.891.712 | no disponible (RoPE YaRN 1:1) | sin benchmarks publicados | osl-3.0 | Hub, safetensors |
| Gemma-3 1B (modelo base parcial) | ~1B (según la model card, "Gemma-3 (1B)") | no disponible en esta ficha | benchmarks públicos en la página oficial de Google (no citados aquí) | Gemma Terms of Use | Hub, safetensors |
| Qwen3-0.6B (modelo base parcial) | ~0,6B | no disponible en esta ficha | benchmarks públicos en la página oficial de Qwen (no citados aquí) | Apache 2.0 (según el repositorio oficial, no en los datos proporcionados) | Hub, safetensors, GGUF |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | ~1,7B | no disponible | no disponible | no disponible en la información dada | Hub, 501 descargas |

Nota: los benchmarks de Gemma-3 y Qwen3 no se reproducen aquí porque no forman parte de la información proporcionada; se citan solo como referencia de disponibilidad de resultados públicos.

## Limitaciones y advertencias

- **Fusión experimental**: la arquitectura combina capas de dos familias distintas (Gemma y Qwen) mediante proyección y alineación; no hay validación pública de la calidad de la fusión ni de su estabilidad fuera de los datos de la model card.
- **Alucinación**: la model card advierte explícitamente de riesgo de alucinación ("may hallucinate").
- **Idioma**: solo inglés (`language: en`); no se garantiza coherencia en castellano ni en otros idiomas.
- **Licencia**: osl-3.0 (Open Software License 3.0), una licencia de código abierto con cláusulas de distribución copyleft; conviene revisar las condiciones antes de uso comercial. Los modelos base originales (Gemma-3 y Qwen-3) tienen sus propias licencias (Gemma Terms of Use y Apache 2.0 respectivamente) cuyas condiciones pueden aplicar a obras derivadas.
- **Uso no seguro para decisiones críticas**: la model card excluye explícitamente usos médicos, legales, financieros y de seguridad.
- **Contexto**: no se documenta la ventana de contexto efectiva tras el escalado YaRN; aunque se aplique RoPE Scaling, la degradación más allá de la ventana de entrenamiento no está medida.
- **Datos de entrenamiento muy limitados**: ~768 pasos totales (512 warm-start + 8 post-fusión + 256 SFT). No hay información sobre tamaño efectivo del dataset en tokens ni sobre regularización o filtrado.
- **Sesgos heredados**: al derivar de Gemma-3 y Qwen-3 y entrenarse con ultrachat_200k (datos conversacionales en inglés), cabe esperar los sesgos típicos de ambos datasets; no hay análisis publidado por el autor.
- **Descargas y comunidad mínimas**: 2110 descargas y 1 like; no hay evidencia de adopción ni de una comunidad de testers que reporte fallos.
- **No verificable en este medio**: los benchmarks y las métricas de latencia no se han publicado; no se pueden usar cifras para afirmar calidad superior a modelos de tamaño similar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-GEI
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
