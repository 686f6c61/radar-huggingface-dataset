# nikitastheo/v6-mixed-25k-lower-shared-ewc5-yue-ell-sequential_interleaved

## Resumen

El modelo `v6-mixed-25k-lower-shared-ewc5-yue-ell-sequential_interleaved`, publicado por el usuario nikitastheo en Hugging Face, es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero con el script `train_clm.py` basado en Hugging Face Accelerate. Se trata de un experimento de investigación más que de un modelo de producción: el nombre codifica decisiones de entrenamiento concretas (tokenizador de 25k, minúsculas, compartición de embeddings, regularización EWC con coeficiente 5, idiomas cantonés y griego, y un esquema de entrenamiento secuencial intercalado).

Con 123.886.080 parámetros (aproximadamente 124 millones), se sitúa en la misma escala que GPT-2 small, lo que lo convierte en un modelo ligero apto para experimentación en hardware modesto. El contexto, los idiomas exactos y la licencia no están documentados en la información disponible.

Su relevancia es limitada fuera del ámbito de la investigación sobre olvido catastrófico y entrenamiento multilingüe secuencial: el nombre sugiere el uso de Elastic Weight Consolidation (EWC) para preservar conocimiento al cambiar de idioma en la época 10, y un esquema "sequential interleaved" de mezcla de datos. No obstante, la ausencia de benchmarks, licencia e idiomas declarados limita seriamente su adopción práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (causal-lm) |
| Parametros totales | 123.886.080 (~124 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantificable a FP16/BF16/INT8/INT4 con herramientas estándar) |
| Idiomas soportados | no disponible (el nombre sugiere cantonés y griego, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizador | nikitastheo/goldfish-25k-yue-lower-tokenizer (vocabulario de 25k, minúsculas) |
| Libreria | transformers |
| Tamano del repo | 1.0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con configuración base `gpt_base_config.json`, es decir, el esquema clásico de GPT-2 (atención multi-cabeza, embeddings posicionales aprendidos, capas pre-norm). El modelo tiene 123,9 millones de parámetros, coherente con una configuración tipo GPT-2 small. El nombre "shared" indica compartición de pesos entre el embedding de entrada y la proyección de salida (weight tying), práctica habitual para reducir parámetros.

El entrenamiento se realizó con `train_clm.py`, un script propio basado en Hugging Face Accelerate (sin `Trainer`), durante 24.440 pasos con learning rate 1e-4, scheduler lineal y 2.444 pasos de warmup. El batch size efectivo fue de 32 (32 por dispositivo, sin acumulación de gradientes). El nombre del modelo sugiere un régimen de entrenamiento multilingüe secuencial con cambio de idioma en la época 10 y regularización EWC (coeficiente 5) para mitigar el olvido catastrófico, así como una mezcla de datos "interleaved" con el tokenizador de 25k en minúsculas. No se documentan el número total de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto causal autoregresiva, propia de un modelo GPT-2.
- Entrenamiento con tokenizador en minúsculas y vocabulario de 25k, orientado a idiomas con escrituras no latinas (posiblemente cantonés y griego según el nombre).
- No hay evidencia documentada de soporte de tool calling, function calling ni razonamiento multi-paso.
- No hay evidencia de capacidades de visión, audio ni modo "thinking".
- Capacidad multilingüe no confirmada; el nombre sugiere cantonés (yue) y griego (ell), pero no se especifica cobertura.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto reproducible para estudiar el efecto de EWC (coeficiente 5) y del cambio de idioma en la época 10 sobre la retención de conocimiento, comparando curvas de pérdida antes y después del cambio.
- Experimentos de entrenamiento multilingüe secuencial: permite analizar cómo un esquema "sequential interleaved" con tokenizador de 25k afecta a la calidad por idioma, usando el checkpoint como línea base.
- Pruebas de infraestructura de entrenamiento: al ser un modelo pequeño entrenado con Accelerate sin `Trainer`, es útil para validar pipelines de entrenamiento distribuido y scripts personalizados en entornos de investigación.
- Generación de texto de bajo coste en prototipos: con ~124 M de parámetros cabe en cualquier GPU consumer y puede servir para demos internas de generación de texto, siempre que se acepte su calidad limitada.
- Estudio de tokenizadores de vocabulario reducido: el tokenizador `goldfish-25k-yue-lower-tokenizer` permite evaluar el impacto de un vocabulario de 25k en minúsculas sobre la eficiencia y la calidad de la generación.
- Fine-tuning académico: su tamaño permite ajustarlo en una sola GPU para tareas específicas de investigación (clasificación, continuación de texto) con datasets pequeños, como base para comparativas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 y 0,25 GB en INT8 para los pesos; el consumo real depende del contexto y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 lo ejecutan sin problemas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el modelo incluye el tag `text-generation-inference`), llama.cpp/Ollama si se convierte a GGUF, y vLLM para serving.
- Latencia y throughput estimados: no disponibles; por su tamaño, se espera throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| v6-mixed-25k-lower-shared-ewc5-yue-ell-sequential_interleaved | ~124 M | no disponible | no disponible | Hugging Face (14 descargas) |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente adoptado |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 (Hugging Face) | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small es la más directa por tamaño, pero el modelo de nikitastheo carece de benchmarks, licencia declarada e idiomas documentados, lo que lo hace menos adecuado para producción que las alternativas establecidas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas estándar (MMLU, HumanEval, GSM8K), por lo que no debe compararse con modelos establecidos sin evaluación propia.
- Idiomas no documentados: aunque el nombre sugiere cantonés y griego, no se confirma la cobertura ni la calidad por idioma.
- Riesgo de alucinación: como todo modelo causal pequeño entrenado desde cero, la generación puede ser incoherente o factualmente incorrecta, especialmente fuera del dominio de entrenamiento.
- Contexto no disponible: se desconoce la ventana máxima; no se debe asumir un contexto largo.
- Sesgos: al no documentarse la composición del dataset, no se pueden evaluar sesgos de género, étnicos o culturales; se recomienda auditoría antes de uso público.
- Modelo experimental: el nombre codifica hiperparámetros de investigación y no hay garantía de mantenimiento ni soporte.
- Tokenizador en minúsculas: puede degradar el rendimiento en tareas sensibles a mayúsculas (nombres propios, código).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-yue-ell-sequential_interleaved
- Tokenizador: https://huggingface.co/nikitastheo/goldfish-25k-yue-lower-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
