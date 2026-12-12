# sbordt/forgetting-contamination-1558M-7B

## Resumen

El modelo `1558M_7B` es un checkpoint de investigación publicado por Sebastian Bordt (con Suraj Srinivas, Valentyn Boreiko y Ulrike von Luxburg) como parte del artículo «How much can we forget about Data Contamination?», presentado en ICML 2025. No es un modelo de propósito general: es un artefacto experimental diseñado para estudiar hasta qué punto un modelo de lenguaje puede «olvidar» información de benchmarks que ha visto durante el preentrenamiento, y cómo esa contaminación afecta a las métricas de evaluación.

Se trata de un GPT-2 de 1.557,6 millones de parámetros (configuración `d48` de llm.c: 48 capas, 25 cabezas de atención, anchura 1600, contexto de 1024 tokens, vocabulario de 50.257 tokens) entrenado desde cero sobre una muestra de 7.000 millones de tokens de FineWeb-Edu en la que se han insertado deliberadamente las preguntas de varios benchmarks (HellaSwag, WinoGrande, PIQA, BoolQ, ARC-Easy, MMLU y Social IQa). El resultado es un modelo cuya «contaminación» es controlada y conocida, lo que permite medir con precisión el efecto de técnicas de olvido selectivo o de deduplicación de datos.

Su relevancia es metodológica más que de producto: proporciona un banco de pruebas reproducible (con código, scripts de entrenamiento y evaluaciones por pregunta) para cuantificar cuánto contribuye la memorización de benchmarks a las puntuaciones reportadas, y para validar propuestas de mitigación de contaminación en pipelines de evaluación de LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), configuración `d48` de llm.c |
| Parámetros totales | 1.557,6 M (1557.6M) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (`block_size=1024`) |
| Tipos de cuantización | no disponible (solo se publican pesos en precisión de entrenamiento; no hay versiones GGUF/AWQ/GPTQ oficiales) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, mayoritariamente inglés; no se declara cobertura multilingüe) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint de `torch.save` con `model_state_dict`, `optimizer_state_dict`, `train_loader_state_dict`, `batch_size` y `last_step`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 con normalización pre-LN, atención multi-cabeza estándar (sin variantes lineales ni decodificación especulativa) y embeddings posicionales aprendidos. La configuración `d48` corresponde a 48 capas, 25 cabezas (dimensión de cabeza 64), anchura 1600 y vocabulario de 50.257 tokens, lo que arroja 1.557,6 M de parámetros. El entrenamiento se realizó con llm.c sobre 7.000 millones de tokens de una muestra de FineWeb-Edu, durante 13.351 pasos, con AdamW (betas 0.9/0.95), weight decay 0.1 y learning rate pico de 2e-4 con warmup lineal y decaimiento hasta el 10 %.

La innovación no está en la arquitectura sino en la construcción del dataset: mediante `create_contaminated_dataset.py` se insertan las preguntas de siete benchmarks en el corpus de preentrenamiento, de modo que el modelo memoriza las respuestas correctas de forma controlada. El repositorio incluye además el fichero `evals/all-contamination-splits_eval_step=13351.parquet` con la evaluación del checkpoint sobre 44.000 preguntas deduplicadas (columnas `options`, `ce_loss`, `lcp`, `prediction`, `label`), lo que permite analizar la pérdida de entropía cruzada y la longitud del prefijo común más largo por pregunta. No se reporta RLHF, DPO ni ajuste de instrucciones: es un modelo base de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva básica: continuación de secuencias y predicción del siguiente token (el forward pass sobre «The capital of France is» sitúa « Paris» entre los tres tokens más probables).
- Evaluación de contaminación: permite medir la pérdida de entropía cruzada y la precisión sobre preguntas de opción múltiple de siete benchmarks, con y sin exposición previa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas; el corpus de entrenamiento (FineWeb-Edu) es predominantemente inglés.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio; su valor es exclusivamente como objeto de estudio de memorización y olvido.

## Casos de uso

- Investigación sobre contaminación de benchmarks: usar el checkpoint como referencia con contaminación conocida para medir cuánto sube la precisión en HellaSwag, MMLU o BoolQ frente a un modelo entrenado sin esas preguntas, aislando el efecto de la memorización.
- Validación de métodos de olvido selectivo (machine unlearning): aplicar una técnica de borrado sobre este modelo y comprobar, con el parquet de evaluaciones, cuánto cae la precisión en las preguntas contaminadas sin degradar la perplejidad en FineWeb-Edu.
- Diseño de pipelines de deduplicación: comparar la distribución de `ce_loss` y `lcp` entre preguntas contaminadas y limpias para calibrar umbrales de detección de contaminación en corpus reales.
- Estudio de escalado de la memorización: al existir checkpoints de varios tamaños en la colección de Hugging Face, permite trazar curvas de precisión frente a parámetros y tokens vistos para una misma familia de benchmarks.
- Reproducibilidad de resultados académicos: sirve como baseline fijo y verificable para replicar la Figura 1(a) del artículo y comparar con nuevas propuestas metodológicas.
- Docencia y formación: ejemplo práctico y de código abierto (MIT) para ilustrar en cursos de evaluación de LLM cómo se construye un dataset contaminado y cómo se analiza su efecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye el fichero de evaluaciones `evals/all-contamination-splits_eval_step=13351.parquet` con las predicciones y pérdidas por pregunta sobre 44.000 preguntas, pero no se proporcionan puntuaciones agregadas (MMLU, HellaSwag, GSM8K, HumanEval ni otras) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 (pesos originales) unos 6,2 GB solo para pesos, más activaciones y caché KV; en fp16/bf16 unos 3,1 GB; en int8 unos 1,6 GB; en int4 unos 0,8 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto completo; A100, H100 o L40S para evaluación por lotes sobre las 44.000 preguntas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en fp16 o cuantizado; el autor verificó la carga en CPU con 64 GB de RAM y, con `mmap=True`, en un portátil con 17 GB de RAM.
- Opciones de despliegue: el procedimiento oficial es cargar el `.pth` con `torch.load` y la clase `GPT`/`GPTConfig` de `llm.c/train_gpt.py` (requiere `wandb` y `numpy`); también funciona `torch.load(..., weights_only=True)`. No hay soporte oficial en vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sbordt/forgetting-contamination-1558M-7B` | 1.557,6 M | 1024 | Estudio de contaminación de benchmarks | MIT | Pesos `.pth` en HF |
| GPT-2 XL (OpenAI) | 1.558 M | 1024 | Modelo base de propósito general | MIT | Pesos en HF |
| Pythia-1.4B (EleutherAI) | 1.414 M | 2048 | Suite de investigación con checkpoints intermedios | Apache 2.0 | Pesos en HF |

La comparación con GPT-2 XL es directa en tamaño y arquitectura, pero el modelo de Bordt se distingue por su dataset contaminado de forma controlada y por incluir evaluaciones por pregunta; Pythia-1.4B ofrece checkpoints intermedios y mayor contexto, pero no está diseñado para estudiar contaminación. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: no ha pasado por ajuste de instrucciones ni RLHF, por lo que su utilidad en tareas de usuario final es muy limitada.
- Contaminación deliberada: ha sido entrenado con las preguntas de siete benchmarks, de modo que sus puntuaciones en esos benchmarks están infladas por memorización y no deben interpretarse como capacidad real.
- Contexto corto: 1024 tokens, insuficiente para la mayoría de aplicaciones actuales de contexto largo.
- Idiomas: no se declara cobertura multilingüe; el corpus FineWeb-Edu es mayoritariamente inglés.
- Riesgo de alucinación: alto, como en cualquier GPT-2 sin ajuste; no se han realizado evaluaciones de seguridad ni de sesgos.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigación no se recomienda su despliegue en producción.
- Formato de pesos no estándar (`.pth` con prefijo `module._orig_mod.`): requiere eliminar ese prefijo antes de cargar y no es compatible directamente con herramientas de inferencia habituales.
- Sin datos de benchmarks agregados: la model card no reporta métricas de rendimiento, solo el fichero de evaluaciones por pregunta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbordt/forgetting-contamination-1558M-7B
- Artículo (arXiv): https://arxiv.org/abs/2410.03249
- Repositorio de código: https://github.com/tml-tuebingen/forgetting-contamination
- Script de creación del dataset contaminado: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/create_contaminated_dataset.py
- Script de entrenamiento: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/scripts/7B_tokens/1558M.sh
- Script de evaluación: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/eval_gpt.py
- Notebook de análisis de resultados: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/compute_results.ipynb
- Definición de `GPT` y `GPTConfig`: https://github.com/tml-tuebingen/forgetting-contamination/blob/main/llm.c/train_gpt.py
- Colección de checkpoints y preguntas de benchmark: https://huggingface.co/collections/sbordt/forgetting-contamination-benchmark-questions-68bac54b109388f26b40b7eb
