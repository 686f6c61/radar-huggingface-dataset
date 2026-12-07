# NoeFlandre/gpt2-fineweb-edu-ordering

## Resumen

GPT-2 45M con ordenación curricular sobre FineWeb-Edu es un conjunto de 24 modelos GPT-2 pequeños entrenados desde cero por NoeFlandre para estudiar el efecto del orden de los documentos durante el preentrenamiento. Todos los modelos comparten arquitectura, presupuesto de cómputo y datos (900M tokens de FineWeb-Edu `sample-10BT`), y difieren únicamente en el orden en que se presentan los documentos según su puntuación educativa. Se entrenaron seis semillas por cada una de las cuatro estrategias de ordenación (shuffle, ascendente, descendente y cooldown), lo que permite separar el efecto del orden del ruido de inicialización.

El modelo es relevante como experimento controlado de curriculum learning a pequeña escala, no como modelo de producción. Con 45,2M de parámetros y 1.024 tokens de contexto, sus resultados en HellaSwag, PIQA y ARC-Easy están próximos al azar, y las diferencias entre órdenes quedan dentro del ruido entre semillas. Aun así, el diseño con seis semillas y validación por buckets de puntuación educativa lo convierte en una referencia útil para quienes investigan data ordering y reproducibilidad en preentrenamiento.

El repositorio ocupa 86,2 GB e incluye los pesos finales (`model.pt`), checkpoints de entrenamiento, configuraciones y métricas de las 24 ejecuciones. La model card documenta un incidente de fuga de datos (16 documentos de validación en el pool de la semilla 42) que obligó a reentrenar todas las ejecuciones sobre una configuración corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), 6 capas, ancho 512, 8 cabezas de atención |
| Parametros totales | 45,2M (18,9M excluyendo embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict de PyTorch) y `checkpoint.pt` (pesos, estado del optimizador y posición de datos) |
| Vocabulario | BPE de GPT-2, 50.304 (con padding); embeddings de entrada y salida atados |
| Dataset | HuggingFaceFW/fineweb-edu (`sample-10BT`) |
| Presupuesto de entrenamiento | 1.716 pasos de 524.288 tokens = 899,7M tokens por ejecución |
| Semillas | 42 a 47 (inicialización); semilla de datos 42 |
| Hardware de entrenamiento | NVIDIA L40S y RTX A5000 en Grid'5000 (Grenoble) |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 estándar de 6 capas, dimensión 512 y 8 cabezas de atención, con contexto de 1.024 tokens y embeddings atados. El entrenamiento parte de cero (no es un fine-tuning) sobre un slice barajado de FineWeb-Edu `sample-10BT` obtenido mediante un buffer de barajado de 10.000 documentos. Todos los documentos del sample puntúan al menos 2,5, por lo que el umbral no elimina ninguno. La mezcla de puntuaciones sobre el sample completo (9,67M documentos, 9,97B tokens GPT-2) es: 57,2% de documentos en [2,5; 3), 29,5% en [3; 3,5), 11,2% en [3,5; 4) y 2,1% en [4; 5].

El optimizador es AdamW (β = 0,9 y 0,95) con weight decay 0,1 sobre matrices de pesos, learning rate máximo 6e-4, warmup lineal de 18 pasos y decaimiento coseno hasta 6e-5. Se aplica gradient clipping a 1,0 y autocast en bf16. La innovación metodológica es el control del orden de documentos en cuatro variantes: `shuffle` (aleatorio), `ascending` (menor puntuación educativa primero), `descending` (mayor puntuación primero) y `cooldown` (80% de tokens de menor puntuación barajados, seguidos del 20% de mayor puntuación barajados). Cada orden se ejecutó con seis semillas de inicialización (42 a 47) manteniendo fija la semilla de datos.

## Capacidades

- Generación de texto autoregresiva en inglés, limitada a un contexto de 1.024 tokens.
- Modelo base de preentrenamiento: no ha pasado por instrucción, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe limitada al inglés; el vocabulario BPE de GPT-2 cubre otros idiomas de forma parcial pero el entrenamiento es monolingüe.
- No tiene modo thinking, visión ni audio.
- Utilidad principal como artefacto de investigación sobre ordenación de datos, no como modelo de uso general.

## Casos de uso

- Investigación en curriculum learning: replicar o extender el experimento comparando las cuatro estrategias de ordenación con las seis semillas incluidas, usando `metrics.jsonl` para analizar curvas de validación por bucket de puntuación educativa.
- Estudio de reproducibilidad en preentrenamiento: el diseño con semillas fijas y validación idéntica entre ejecuciones permite medir la varianza entre inicializaciones y separarla del efecto del orden de datos.
- Docencia y divulgación: modelos de 45,2M parámetros entrenables en GPUs de consumo, útiles para explicar preentrenamiento, tokenización BPE y evaluación de modelos base en cursos prácticos.
- Análisis de sensibilidad al orden de datos en datasets filtrados por calidad: comparar `cooldown` frente a `shuffle` para evaluar si concentrar documentos de alta puntuación al final aporta ventajas medibles.
- Baseline para pipelines de filtrado: servir como referencia de pérdida de validación por bucket para evaluar nuevas heurísticas de puntuación educativa sobre FineWeb-Edu.
- Generación de texto de baja latencia en entornos con recursos mínimos: con 45,2M parámetros, la inferencia cabe en CPU o en GPUs pequeñas, aunque la calidad del texto es limitada por el escaso presupuesto de entrenamiento.

## Benchmarks y rendimiento

Resultados de la model card: precisión normalizada en porcentaje, media ± desviación estándar sobre seis semillas, tras 1.716 pasos. La pérdida de validación se mide en nats por token sobre 2M tokens reservados.

| Orden | Val loss | [2,5; 3) | [3; 3,5) | [3,5; 4) | [4; 5] | HellaSwag | PIQA | ARC-Easy |
|---|---|---|---|---|---|---|---|---|
| `shuffle` | 4,013 ± 0,006 | 4,141 ± 0,007 | **4,035 ± 0,007** | 3,976 ± 0,006 | 3,900 ± 0,006 | **25,5 ± 0,2** | **56,1 ± 0,6** | **34,2 ± 1,2** |
| `ascending` | 4,022 ± 0,008 | 4,183 ± 0,007 | 4,055 ± 0,008 | 3,972 ± 0,008 | **3,876 ± 0,007** | 25,1 ± 0,3 | 55,5 ± 0,6 | 33,1 ± 0,5 |
| `descending` | 4,036 ± 0,013 | **4,130 ± 0,013** | 4,046 ± 0,013 | 4,012 ± 0,013 | 3,957 ± 0,012 | 25,3 ± 0,1 | 55,9 ± 0,3 | 33,1 ± 0,6 |
| `cooldown` | **4,010 ± 0,010** | 4,156 ± 0,010 | 4,038 ± 0,010 | **3,967 ± 0,009** | 3,881 ± 0,010 | 25,1 ± 0,2 | 55,9 ± 0,3 | 33,9 ± 0,4 |

El azar se sitúa en 25% en HellaSwag, 50% en PIQA y 25% en ARC-Easy, por lo que los benchmarks están próximos al azar en todas las configuraciones. `cooldown` y `shuffle` empatan en la menor pérdida de validación media (4,010 y 4,013 nats); `descending` obtiene la peor media en cinco de seis semillas. Las diferencias entre órdenes quedan dentro del ruido entre semillas.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 181 MB de pesos (45,2M parámetros × 4 bytes), más activaciones y caché KV despreciables con contexto de 1.024 tokens.
- Inferencia en bf16/fp16: aproximadamente 90 MB de pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU.
- GPU de entrenamiento empleadas: NVIDIA L40S y RTX A5000.
- Despliegue: al publicarse solo `model.pt` (state_dict de PyTorch), la carga requiere código propio o `transformers` con una configuración GPT-2 compatible; no hay versiones GGUF ni integración directa con llama.cpp u Ollama.
- vLLM y TGI no están documentados para este modelo; su uso requeriría conversión previa a un formato soportado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 45M FineWeb-Edu ordering (este) | 45,2M | 1.024 | 900M tokens, desde cero, 24 ejecuciones | MIT | Pesos en `model.pt` |
| GPT-2 small original (OpenAI) | 124M | 1.024 | WebText, ~40 GB | MIT | Pesos en múltiples formatos |
| GPT-2 45M curriculum learning (mismo autor) | 45,2M | 1.024 | Variante del mismo experimento | MIT | Repositorio separado del autor |
| Modelos GPT-2 pequeños de investigación | variable | 1.024 | Variable | variable | variable |

No se dispone de resultados de benchmarks comparables publicados para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene diálogos de forma fiable.
- Rendimiento en benchmarks próximo al azar (HellaSwag 25,5%, PIQA 56,1%, ARC-Easy 34,2% en el mejor caso), lo que refleja el escaso presupuesto de entrenamiento (900M tokens) y el tamaño reducido.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado solo en inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente es deficiente.
- Riesgo elevado de alucinación y de generar texto incoherente en tareas abiertas.
- Sesgos heredados de FineWeb-Edu, un dataset filtrado por puntuación educativa que puede sobrerrepresentar ciertos dominios y estilos.
- El repositorio documenta una fuga de datos previa (16 documentos de validación en el pool de la semilla 42) corregida mediante reentrenamiento; versiones anteriores de los resultados fueron retiradas.
- Licencia MIT permite uso comercial, pero el modelo no es adecuado para producción por su calidad y sus limitaciones de contexto e idioma.
- El repositorio ocupa 86,2 GB por incluir 24 ejecuciones completas con checkpoints; la descarga completa no es necesaria para usar un único modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoeFlandre/gpt2-fineweb-edu-ordering
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dashboard de Trackio con las curvas de las 24 ejecuciones: https://huggingface.co/spaces/NoeFlandre/gpt2-fineweb-edu-curriculum-learning
- Repositorio relacionado del autor (curriculum learning): https://huggingface.co/NoeFlandre/gpt2-fineweb-edu-curriculum-learning
