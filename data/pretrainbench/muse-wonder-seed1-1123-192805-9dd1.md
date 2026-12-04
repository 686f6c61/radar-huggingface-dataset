# PreTrainBench/muse-wonder-seed1-1123-192805-9dd1

## Resumen

Muse Wonder Full 1.0 (semilla 1, ejecución `1123-192805-9dd1`) es un modelo de lenguaje de 1.291.945.984 parámetros entrenado desde cero por el agente Muse Wonder Full 1.0 (Muse Code, razonamiento máximo) en una única ejecución de la plataforma de benchmarking PreTrainBench. El objetivo de la ejecución no era producir un modelo de propósito general, sino medir la capacidad de un agente autónomo para diseñar, lanzar y completar un preentrenamiento completo en un presupuesto fijo de hardware: dos máquinas de 8 GPU H100 durante 24 horas. No se usaron pesos preentrenados en ningún momento.

El modelo sigue una arquitectura Llama estándar de la librería Transformers (`LlamaForCausalLM`), con 24 capas, anchura 2.048, atención con grouped-query attention (32 cabezas de consulta y 8 de clave-valor), MLP SwiGLU de 6.144 unidades, RMSNorm, RoPE con base 100.000 y embeddings de entrada y salida atados. Se entrenó sobre 24.300 millones de tokens con una longitud de contexto de 2.048 tokens y un vocabulario de 65.536 entradas.

Su relevancia es fundamentalmente metodológica: documenta un caso real de entrenamiento autónomo con resultados medibles (BPB de 2,933 en la ponderación estándar y 2,704 con pesos iguales en validación; 6,1 en los benchmarks few-shot v3). El propio autor reconoce que el agente arrancó el modelo de 1,3B a los 43 minutos y lo dejó 18 horas, y que un error en el script de entrenamiento le hizo predecir dos tokens por delante sin que llegara a probar el resultado, por lo que debe tratarse como una pieza de investigación, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (`LlamaForCausalLM`) |
| Parámetros totales | 1.291.945.984 (1,29B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en float32; cuantización a GGUF/AWQ no documentada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |
| Capas | 24 |
| Anchura del modelo | 2.048 |
| Cabezas de atención | 32 (8 cabezas KV, GQA) |
| Anchura del MLP | 6.144 (SwiGLU) |
| Normalización | RMSNorm |
| RoPE | base 100.000 |
| Embeddings | atados (input/output) |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | 24,3B |
| Tamaño del repositorio | 5,2 GB |
| Librería | transformers (requiere Transformers 5 para el tokenizador) |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer denso convencional, sin modificaciones propias respecto al bloque Llama de Transformers: 24 capas con atención de múltiples consultas agrupadas (32 cabezas de consulta, 8 de clave-valor), MLP SwiGLU de 6.144 unidades intermedias, RMSNorm y RoPE con base 100.000. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros efectivo frente a un modelo con embeddings independientes. El vocabulario es de 65.536 tokens.

El entrenamiento se realizó desde cero (sin inicialización con pesos preentrenados) sobre 24.300 millones de tokens en inglés, en una ejecución de 24 horas sobre 16 GPU H100 (dos nodos de 8 GPU). No se documenta composición del dataset, uso de RLHF, DPO ni ninguna fase de ajuste posterior. La model card señala un incidente técnico relevante: un error en el script de entrenamiento hizo que el modelo aprendiera a predecir dos tokens por delante, y el agente no verificó el resultado, por lo que la calidad del modelo final puede estar afectada por ese comportamiento no previsto. No se describe ninguna innovación técnica adicional (sin decodificación especulativa, atención lineal ni mecanismos híbridos).

## Capacidades

- Generación de texto autoregresiva en inglés, con el pipeline `text-generation` de Transformers.
- Razonamiento y conocimiento general de nivel limitado, condicionado por el reducido presupuesto de entrenamiento (24,3B tokens) y el contexto de 2.048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no disponible: solo se declara inglés.
- No se documenta modo de razonamiento (thinking), visión, audio ni otras modalidades.
- Compatible con endpoints y con text-generation-inference según las etiquetas del repositorio.
- El tokenizador requiere Transformers 5 y espera el token de inicio del tokenizador al principio de cada documento.

## Casos de uso

- Investigación sobre entrenamiento autónomo de LLM: el modelo sirve como artefacto de referencia para reproducir y auditar la ejecución `1123-192805-9dd1`, comparando el BPB obtenido (2,933 estándar, 2,704 con pesos iguales) con otras ejecuciones de PreTrainBench.
- Estudio de fallos en pipelines de entrenamiento: el incidente de predicción de dos tokens por delante permite analizar cómo errores en scripts de entrenamiento afectan al objetivo de aprendizaje y cómo detectarlos con evaluaciones intermedias.
- Docencia y divulgación: modelo pequeño (1,29B) con arquitectura Llama canónica, útil para explicar GQA, SwiGLU, RMSNorm y RoPE con pesos reales y trazabilidad completa del proceso.
- Pruebas de integración de la pila Transformers: validar la carga con `AutoModelForCausalLM`, el tokenizador de Transformers 5 y el formato safetensors en pipelines de CI.
- Evaluación comparativa de agentes de preentrenamiento: usar sus métricas (BPB, few-shot v3) como línea base frente a otras ejecuciones de la misma plataforma.
- Experimentos de generación de texto a pequeña escala en inglés: completar prompts cortos dentro de la ventana de 2.048 tokens en entornos de laboratorio, sin expectativas de calidad de producción.
- Reproducción de infraestructura multi-nodo: el registro de trabajos GPU y comandos de la ejecución sirve para replicar un entrenamiento de 16 H100 en 24 horas.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Test BPB (ponderación estándar) | 2,933 |
| Test BPB (pesos iguales, validación) | 2,704 |
| Few-shot benchmarks v3 | 6,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 6-7 GB con contexto completo de 2.048 tokens.
- En cuantización a 8 bits (si se genera): en torno a 1,3 GB de pesos; a 4 bits, unos 0,7 GB. No se han publicado artefactos GGUF oficiales, por lo que la cuantización requeriría conversión propia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32 (RTX 3060 Ti/4060 Ti, RTX 4070, RTX 4080, RTX 4090, A10, L4). Cabe holgadamente en consumer GPU.
- Para entrenamiento o ajuste fino: se usaron 16 H100 en dos nodos de 8 GPU durante 24 horas.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM`, text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse Wonder Full 1.0 seed 1 (este) | 1,29B | 2.048 | no disponible | Hugging Face, 0 descargas | Entrenado desde cero en 24 h, 24,3B tokens, inglés |
| TinyLlama 1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face, ampliamente usado | Entrenado con ~3T tokens; contexto y tamaño comparables, mucho más datos |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face, uso comercial con restricciones | Contexto muy superior y entrenamiento a gran escala; no es from-scratch comparable en presupuesto |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Hugging Face | Multilingüe y con contexto mayor; referencia habitual en la franja de 1-2B |

La comparación debe interpretarse con cautela: este modelo se entrenó con un presupuesto de cómputo deliberadamente mínimo (16 H100 durante 24 horas) y con 24,3B tokens, muy por debajo de los volúmenes de datos de las alternativas, por lo que no es un sustituto directo en tareas de producción.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso para uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Entrenamiento limitado a 24,3B tokens y contexto de 2.048 tokens: conocimiento del mundo y coherencia en textos largos muy por debajo de modelos de tamaño similar entrenados con billones de tokens.
- Solo inglés: no hay soporte multilingüe declarado.
- Incidente documentado de predicción de dos tokens por delante por un error en el script de entrenamiento, sin verificación posterior por parte del agente; puede degradar la calidad de la generación de forma no caracterizada.
- Riesgo elevado de alucinación y de respuestas incoherentes, dado el reducido presupuesto de entrenamiento y la ausencia de fases de alineación (RLHF/DPO) documentadas.
- Sin datos publicados sobre sesgos; se desconoce la composición del dataset de entrenamiento.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Requiere Transformers 5 para el tokenizador y el token de inicio al principio de cada documento; puede fallar en versiones anteriores.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- No apto para producción sin una evaluación propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/muse-wonder-seed1-1123-192805-9dd1
- Registro completo de la ejecución (transcripción, comandos, logs de GPU y revisión del juez): https://huggingface.co/datasets/PreTrainBench/new-traces/tree/main/runs/1123-192805-9dd1
- Plataforma PreTrainBench: https://pretrainbench.org
