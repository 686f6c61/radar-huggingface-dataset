# Outlier-Ai/Outlier-150B-V3.2

## Resumen

Outlier-150B-V3.2 es un checkpoint de investigación publicado por Outlier-Ai bajo una arquitectura denominada `outlier_150b_rexmoe`, que combina mezcla de expertos (MoE) con cuantización ternaria y un esquema de superposición (overlay) sobre el modelo base Qwen/Qwen2.5-72B-Instruct. El repositorio declara 150B parámetros totales, aunque el modelo base del que deriva tiene 72B, lo que sugiere que el recuento incluye expertos adicionales o variantes superpuestas no activas simultáneamente. Está orientado a inferencia local y en dispositivos de borde, con especial énfasis en Apple Silicon.

El modelo resuelve el problema de ejecutar modelos de gran tamaño en hardware de consumo mediante cuantización ternaria y activación dispersa de expertos, reduciendo el coste energético y de memoria frente a un transformer denso equivalente. Es relevante ahora como artefacto de investigación sobre eficiencia, aunque el propio autor lo marca explícitamente como superseded y no recomendado para producción: el linaje actual de Outlier se distribuye en variantes más pequeñas (Nano 4B, Lite 9B, Quick 26B, Core 27B).

La licencia es Apache 2.0 y el repo ocupa 127,9 GB. El modelo declara soporte para 15 idiomas y un resultado de MMLU 5-shot del 84,46 %, no verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `outlier_150b_rexmoe` (MoE con cuantización ternaria y overlay sobre Qwen2.5-72B-Instruct) |
| Parametros totales | 150B (según nombre y tags del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria (declarada en tags); otras no disponibles |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 127,9 GB en transformers; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como `outlier_150b_rexmoe`, un esquema de mezcla de expertos con pesos cuantizados a ternario (probablemente valores {-1, 0, +1} con escalas). El modelo se construye como un adaptador u overlay sobre Qwen/Qwen2.5-72B-Instruct, según el campo `base_model_relation: adapter` del YAML. Esto implica que reutiliza la base Qwen2.5 y añade componentes de expertos o variantes cuantizadas, en lugar de entrenar un transformer desde cero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor indica que las cifras proceden de experimentos internos y no de las pruebas de release, y que el checkpoint puede contener adaptadores u overlays experimentales que no llegaron al producto final. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá del propio esquema MoE ternario.

## Capacidades

- Generación de texto y razonamiento multi-paso, con ejemplos en la model card orientados a problemas matemáticos de lógica y álgebra.
- Razonamiento aritmético y resolución de problemas verbales (widget math, logic grid, train problem).
- Capacidades multilingües declaradas para 15 idiomas, incluidos español, francés, alemán, portugués, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Orientación a inferencia local y en dispositivo (tags `local-llm`, `on-device`, `edge-ai`, `apple-silicon`, `mac`).

## Casos de uso

- Investigación sobre cuantización ternaria: el checkpoint sirve para reproducir experimentos de compresión extrema de pesos y medir la degradación de calidad frente a la base Qwen2.5-72B-Instruct en tareas de MMLU.
- Evaluación de esquemas MoE con overlay: útil para estudiar cómo se comporta un adaptador de expertos superpuesto sobre un modelo denso ya entrenado, sin reentrenar la base.
- Pruebas de inferencia en Apple Silicon: los tags `apple-silicon` y `mac` sugieren que el modelo está pensado para ejecutarse en equipos Mac, por lo que puede emplearse para validar pipelines de cuantización ternaria en ese hardware.
- Razonamiento matemático y lógico en entornos de investigación: los ejemplos de la model card (problemas de máquinas, rejillas lógicas, trenes) permiten usar el modelo como banco de pruebas para evaluar razonamiento paso a paso.
- Generación de texto multilingüe en prototipos: con 15 idiomas declarados, puede usarse para experimentos de traducción o generación en idiomas europeos y asiáticos, siempre con validación humana.
- Estudio de eficiencia energética: el tag `energy-efficient` y la cuantización ternaria lo hacen adecuado para medir consumo y latencia en dispositivos de borde frente a alternativas densas.
- Referencia histórica y reproducibilidad: al ser un artefacto preservado, sirve para reproducir resultados de una línea anterior de Outlier y comparar con las variantes actuales (Nano 4B, Core 27B).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| MMLU | accuracy 5-shot | 84,46 | No |

No se han publicado en la información disponible resultados de HumanEval, GSM8K, MATH u otros benchmarks, ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Con 150B parámetros totales y cuantización ternaria, el peso teórico mínimo ronda los 30-40 GB, pero el repo ocupa 127,9 GB y no se confirma el formato final de pesos.
- GPU recomendadas: no disponible. El modelo está etiquetado para Apple Silicon y Mac, por lo que el despliegue previsto es en hardware Apple, no en GPU NVIDIA.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 150B, incluso ternario, excede la VRAM de una RTX 4090 (24 GB) salvo con descarga parcial a CPU o esquemas de offload no documentados.
- Opciones de despliegue: `transformers` (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; los tags mencionan MLX en las variantes actuales, pero no en este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-150B-V3.2 | 150B (MoE ternario) | no disponible | 84,46 (5-shot, no verificado) | Apache 2.0 | Hugging Face, research |
| Qwen2.5-72B-Instruct (base) | 72B | 128K (según Qwen) | no disponible en esta ficha | Apache 2.0 (Qwen) | Hugging Face |
| Outlier Core 27B | 27B | no disponible | no disponible | no disponible | Hugging Face (tier actual) |
| Outlier Nano 4B | 4B | no disponible | no disponible | no disponible | Hugging Face (tier actual) |

La comparación con la base Qwen2.5-72B-Instruct es la más directa, ya que el modelo deriva de ella mediante adaptador. No se dispone de datos de benchmarks de las variantes actuales de Outlier en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint marcado como superseded por el propio autor: no es la descarga recomendada y se conserva solo por reproducibilidad e interés histórico.
- Los números de MMLU proceden de experimentos internos, no de pruebas de release, y no están verificados de forma independiente.
- Puede contener adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final; el comportamiento en producción no está garantizado.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-72B-Instruct hereda los sesgos de ese modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran tamaño, es esperable en tareas factuales sin verificación.
- Longitud de contexto no disponible, lo que impide garantizar conversaciones multi-turno largas.
- El soporte de 15 idiomas es declarado, pero no se aportan métricas por idioma; el rendimiento en español u otros idiomas distintos del inglés no está validado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin pruebas de release, no se recomienda su despliegue en producción sin evaluación propia.
- Formato de pesos no confirmado (no se especifica safetensors ni GGUF), lo que complica la integración con herramientas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-150B-V3.2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Sitio del autor: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
