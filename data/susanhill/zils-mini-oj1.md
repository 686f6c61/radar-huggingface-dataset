# SusanHill/zils-mini-oj1

## Resumen

zils-mini-oj1 es un ajuste fino mediante LoRA del modelo OmniJev/OneJev1.6-4B, que a su vez es un fine-tune de Qwen/Qwen3.5-4B. Lo desarrolla el usuario SusanHill y está orientado a tareas de decisión: clasificación, razonamiento breve, detección de emoción e ironía, inferencia de lenguaje natural y enrutamiento de consultas. Con 4.539 millones de parámetros (aproximadamente 4,54 B) y pesos en safetensors, se posiciona en la franja de modelos compactos desplegables en hardware de consumo.

El modelo se entrenó sobre ítems de decisión del split de entrenamiento de conjuntos públicos que cubren tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), análisis de matices (emoción, ironía, sarcasmo, sentimiento) y tareas de lenguaje y recuperación (MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI, CLINC). Es relevante por su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales, y por heredar la arquitectura Qwen3.5, aunque la información publicada sobre el modelo base y sobre el propio ajuste es muy escasa.

La model card es mínima: no detalla hiperparámetros de entrenamiento, composición exacta del dataset, número de tokens vistos ni resultados de evaluación. La ficha que sigue refleja únicamente lo que consta en la información disponible y marca como "no disponible" todo aquello que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B vía OneJev1.6-4B; etiqueta qwen3_5) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-4B, un transformer decoder-only, según la etiqueta `qwen3_5` del repositorio y la cadena de modelos base declarada (OmniJev/OneJev1.6-4B, a su vez fine-tune de Qwen/Qwen3.5-4B). El ajuste se realizó con LoRA sobre ítems de decisión del split de entrenamiento de un conjunto de datasets públicos: Glaive para tool calling; SIQA, PIQA, CSQA, GSM8K y BIG-bench para razonamiento; tareas de emoción, ironía, sarcasmo y sentimiento para análisis de matices; MNLI, ANLI, RTE y STS-B para inferencia de lenguaje; y 20 Newsgroups, Banking77, QNLI y CLINC para clasificación y recuperación.

No se publican detalles sobre el número de tokens de entrenamiento, la mezcla exacta de datos, hiperparámetros de LoRA (rango, alpha, módulos objetivo), ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá del ajuste LoRA. El repositorio incluye código personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en implementaciones del autor y no solo en `transformers` estándar.

## Capacidades

- Generación de texto y razonamiento breve orientado a tareas de decisión.
- Tool calling / function calling, entrenado con datos de Glaive.
- Clasificación y enrutamiento de consultas (Banking77, CLINC, QNLI, 20 Newsgroups).
- Análisis de sentimiento, emoción, ironía y sarcasmo.
- Inferencia de lenguaje natural (MNLI, ANLI, RTE) y similitud semántica (STS-B).
- Razonamiento matemático básico y sentido común (GSM8K, SIQA, PIQA, CSQA, BIG-bench).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible en la información publicada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: clasificar tickets entrantes en categorías predefinidas (facturación, soporte técnico, reclamaciones) usando el entrenamiento sobre Banking77 y CLINC; el modelo puede actuar como clasificador de intención antes de derivar a un LLM mayor.
- Detección de tono en moderación de comunidades: identificar ironía, sarcasmo o sentimiento negativo en comentarios, aprovechando el ajuste sobre datasets de emoción e ironía, para priorizar revisiones humanas.
- Tool calling en agentes ligeros: decidir qué función invocar y con qué argumentos en pipelines de automatización, gracias al entrenamiento con Glaive; adecuado cuando el coste por llamada importa y no se necesita un modelo de 70 B.
- Clasificación de documentos y noticias: asignar temas a artículos o correos usando el ajuste sobre 20 Newsgroups, desplegable en una sola GPU de consumo.
- Filtro de razonamiento previo: resolver preguntas de sentido común o aritmética sencilla (GSM8K, PIQA) como paso intermedio antes de escalar a un modelo mayor, reduciendo coste en cascada.
- Evaluación de entailment en pipelines de RAG: comprobar si un fragmento recuperado implica la respuesta candidata (MNLI, ANLI, RTE) para descartar contexto irrelevante antes de generar.
- Prototipado e investigación: al ser Apache-2.0 y de 4,5 B, sirve para experimentar con ajustes LoRA sobre tareas de decisión sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 9-10 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 16 GB o más.
- Cuantización a 8 bits: aproximadamente 5-6 GB de pesos; a 4 bits: aproximadamente 3 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin compromisos; RTX 3090/4080 (16-24 GB) también viables.
- GPU de consumo: sí cabe en RTX 4090 y, con cuantización, en GPUs de 8-12 GB, siempre que se genere la cuantización por cuenta propia.
- Opciones de despliegue: vLLM o TGI para serving en FP16; llama.cpp/Ollama requerirían conversión a GGUF, no publicada. El uso de `custom_code` exige `trust_remote_code=True` en `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-mini-oj1 | 4,54 B | no disponible | Apache-2.0 | Ajuste LoRA para tareas de decisión; código custom |
| Qwen3.5-4B (base) | ~4 B | no disponible | Apache-2.0 (según Qwen) | Modelo generalista del que deriva |
| OmniJev/OneJev1.6-4B | ~4 B | no disponible | Apache-2.0 | Fine-tune intermedio de Qwen3.5-4B |
| Qwen2.5-3B / 7B | 3 B / 7 B | 32 K / 128 K | Apache-2.0 | Alternativas generalistas consolidadas |

La comparación de rendimiento no es posible: no hay benchmarks publicados para zils-mini-oj1 ni datos verificables de OneJev1.6-4B en la información disponible.

## Limitaciones y advertencias

- No se publican evaluaciones: no hay evidencia cuantitativa de que el ajuste mejore a su modelo base en las tareas declaradas.
- Riesgo de alucinación inherente a los modelos de 4 B, especialmente en razonamiento multi-paso y matemáticas.
- Entrenado sobre splits de entrenamiento de datasets públicos: posible sobreajuste a los formatos y distribuciones de esos conjuntos, con degradación fuera de dominio.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe más allá del heredado de Qwen3.5.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificación.
- El repositorio incluye `custom_code`: auditar el código antes de ejecutarlo en producción, ya que implica ejecución de código del autor.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (Glaive, BIG-bench, etc.) si se redistribuye el modelo.
- Modelo con 21 descargas y 0 likes: madurez y soporte comunitario muy limitados; no recomendable como dependencia crítica sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-oj1
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- Modelo base del anterior (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Glaive (tool calling): https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- BIG-bench: https://github.com/google/BIG-bench
