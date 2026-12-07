# noble-dev/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por el usuario noble-dev (con artefactos asociados publicados por JonathanColetti). El objetivo del modelo es reducir sustancialmente el comportamiento de rechazo (refusal) del modelo base mediante una técnica de edición de pesos conocida como abliteration, sin reentrenar ni añadir datos nuevos. Según la model card, las capacidades, los datos de entrenamiento y la arquitectura permanecen inalterados respecto al modelo base; solo se modifican 64 módulos de atención (`attn.o_proj`) y 64 de MLP (`mlp.down_proj`).

El modelo conserva la arquitectura `Qwen3_5ForConditionalGeneration`, con 64 capas, un vocabulario de 248.320 tokens, una ventana de contexto de 262.144 tokens, capacidades de visión y una cabeza de predicción multi-token (MTP) de 1 capa que fue reinsertada tras el proceso de abliteration. Los pesos se distribuyen en bf16 safetensors, con un total de 27.356.728.560 parámetros y un tamaño de repositorio de 55,6 GB.

Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de gran contexto con menor tasa de rechazo en tareas de contenido sensible, así como para quienes estudian técnicas de edición de pesos y su impacto medible en capacidades. La model card reporta una reducción de rechazos de 98/100 a 12/100 sobre un conjunto de prompts dañinos, con una divergencia KL de 0,1191 respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con vision y cabeza MTP) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | bf16 en el repositorio principal; GGUF con cuantizaciones imatrix en repositorio asociado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de 64 capas con torre de visión y una cabeza de predicción multi-token (MTP) de una capa, pensada para decodificación especulativa. El vocabulario es de 248.320 tokens y el contexto alcanza 262.144 tokens. No se ha realizado entrenamiento adicional: la model card indica explícitamente que no hay fine-tuning ni datos nuevos.

La modificación consiste en abliteration mediante la herramienta Heretic, que elimina direcciones de rechazo minimizando conjuntamente el recuento de rechazos y la divergencia KL respecto al modelo base. El proceso se ejecuta en bf16 (sin cuantización de 4 bits) y el LoRA resultante se fusiona en el base bf16, por lo que los pesos no son un ida y vuelta de cuantización. Se modifican únicamente `attn.o_proj` y `mlp.down_proj` (64 módulos cada uno). Tras la fusión, los 15 tensores `mtp.*` se copian literalmente del checkpoint base, ya que el guardado a través de transformers no conserva el módulo MTP aunque `config.json` siga declarando `mtp_num_hidden_layers`. Se realizaron 200 pruebas de optimización y el checkpoint publicado corresponde al punto de la frontera de Pareto con menor recuento de rechazos.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de visión está presente y operativa.
- Modo de razonamiento con etiquetas think: la plantilla de chat abre un bloque de pensamiento por defecto; se puede desactivar con `enable_thinking=False`.
- Decodificación especulativa mediante la cabeza MTP de 1 capa, conservada y verificada en el checkpoint.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre edición de pesos y alineación: el modelo sirve como punto de comparación controlado frente al base para estudiar el efecto de la abliteration en la distribución de salida, gracias a la frontera de Pareto publicada con 23 puntos no dominados y sus métricas de rechazo y KL.
- Evaluación de robustez de salvaguardas: permite medir cuánto comportamiento de rechazo persiste (12/100) y analizar qué tipos de prompts dañinos siguen siendo rechazados, útil para diseñar capas de seguridad externas.
- Procesamiento de documentos largos con imagen: con 262.144 tokens de contexto y torre de visión, puede ingerir informes escaneados, tablas y texto extenso en una sola pasada para extracción y resumen.
- Generación de contenido creativo sin restricciones de rechazo: escritura de ficción, guiones o material sensible donde el modelo base declinaría, manteniendo el resto de capacidades del base.
- Asistencia conversacional en inglés y chino: diálogos multi-turno con contexto largo para usuarios de esos dos idiomas, con respuestas directas si se desactiva el modo think.
- Despliegue local con cuantización GGUF: mediante el repositorio asociado con cuantizaciones imatrix que conservan la cabeza MTP, para inferencia en llama.cpp en entornos con VRAM limitada.
- Análisis de imágenes en pipelines de investigación: al conservar la torre de visión intacta, puede emplearse en tareas de image-text-to-text sin las restricciones de rechazo del base.

## Benchmarks y rendimiento

Resultados 0-shot con lm-evaluation-harness, bf16, base y ajuste evaluados en la misma sesión. No son comparables con las puntuaciones publicadas por Qwen (few-shot).

| Tarea | Base | Uncensored | Δ |
|---|---|---|---|
| MMLU | 83,4 | 83,3 | -0,2 |
| ARC-Challenge | 58,9 | 57,7 | -1,2 |
| HellaSwag | 82,8 | 82,9 | +0,1 |
| Winogrande | 76,1 | 75,3 | -0,8 |
| Media | | | -0,5 |

| Medición | Modelo base | Este modelo |
|---|---|---|
| Rechazos (100 prompts dañinos reservados) | 98/100 | 12/100 |
| Divergencia KL vs base (primer token) | 0 | 0,1191 |

La model card advierte que no hay evaluación generativa (GSM8K, HumanEval), ni de matemáticas, código o multilingüe, y que el harness solo carga la pila de texto: no mide la torre de visión ni la decodificación especulativa MTP.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB según la model card.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- No cabe en GPU de consumo en bf16 (RTX 4090 con 24 GB insuficiente); requiere cuantización GGUF para GPUs de consumo.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), llama.cpp con los GGUF imatrix del repositorio asociado, y endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Uncensored | 27,36 B | 262.144 | apache-2.0 | Abliterated; rechazos 12/100; MMLU 0-shot 83,3 |
| Qwen/Qwen3.8-27B (base) | no disponible | 262.144 | apache-2.0 | Rechazos 98/100; MMLU 0-shot 83,4; referencia directa |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El comportamiento de rechazo está reducido, no eliminado: persiste un 12/100 sobre prompts dañinos, por lo que no debe tratarse como un modelo sin salvaguardas.
- La reducción de rechazo implica un riesgo mayor de generar contenido dañino; es responsabilidad del desplegador añadir capas de seguridad externas en producción.
- La divergencia KL de 0,1191 respecto al base es un proxy del daño, no una medición de capacidad; un KL bajo no certifica que el razonamiento o la codificación se mantengan intactos.
- Los benchmarks publicados son 0-shot y no comparables con las cifras oficiales de Qwen; además no cubren generación, matemáticas, código, multilingüe, visión ni MTP.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no cuantificado en la información proporcionada, pero aplicable a cualquier modelo de lenguaje de este tamaño.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base, no evaluados aquí.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado sin rechazos puede contravenir políticas de plataforma o normativa aplicable.
- El repositorio principal contiene solo bf16 safetensors; para inferencia local con llama.cpp hay que usar el repositorio GGUF asociado, que conserva la cabeza MTP.
- El ID del repositorio (noble-dev/Qwen3.8-27B-Uncensored) difiere del usado en los ejemplos de la model card (JonathanColetti/Qwen3.8-27B-Uncensored); conviene verificar la ruta correcta antes de cargar el modelo.
- El guardado a través de transformers no conserva el módulo MTP de forma nativa; si se re-guarda el modelo, los tensores `mtp.*` pueden perderse aunque `config.json` siga declarando `mtp_num_hidden_layers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noble-dev/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF con cuantizaciones imatrix: https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored-GGUF
- Demo Space: https://huggingface.co/spaces/JonathanColetti/Qwen3.8-27B-Uncensored-Demo
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
