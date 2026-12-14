# zhongys97/MedCoast-PRM-dsim0.8-a0.0

## Resumen

MedCoast PRM es una familia de modelos de recompensa de proceso (process reward model, PRM) por pares, especializados en preguntas y respuestas médicas. Está desarrollado por el usuario zhongys97 y se obtiene mediante fine-tuning del encoder `answerdotai/ModernBERT-base`. Su función no es generar texto, sino puntuar cadenas de razonamiento parciales para evaluar y guiar la calidad de respuestas médicas en pipelines de verificación o de búsqueda de respuestas.

El repositorio `MedCoast-PRM-dsim0.8-a0.0` corresponde a uno de los nueve checkpoints publicados, concretamente el que combina un valor de similitud `dsim=0.8` y un parámetro `a=0.0`. Según la model card, este checkpoint alcanza una precisión por pares de validación de 0.6035, el segundo mejor de la familia por detrás de la variante `dsim=0.85, a=0.0` (0.6093). Es relevante ahora porque los PRM se han consolidado como una pieza clave para el filtrado de datos y el reranking en dominios de alto riesgo como el sanitario.

La arquitectura subyacente es ModernBERT-base, un transformer encoder con atención de contexto largo, aunque la entrada del PRM está limitada explícitamente a 2048 tokens. Los checkpoints se distribuyen como ficheros `.pt` (no safetensors ni GGUF) que contienen un `state_dict` en fp32 junto con su configuración, y están pensados exclusivamente para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) adaptado como process reward model |
| Parametros totales | no disponible (heredados de ModernBERT-base; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (limite de entrada del PRM) |
| Tipos de cuantizacion | no disponible (checkpoints en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (dict con `model_state` en fp32 y `config`) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT, y se fine-tunea como PRM por pares: dadas dos cadenas de razonamiento parciales, el modelo produce una puntuación que permite decidir cuál es preferible. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset; únicamente indica que está orientado a QA médico y que la entrada se trunca a 2048 tokens.

La familia se organiza en una rejilla de hiperparámetros con dos ejes: `dsim` (0.75, 0.8, 0.85) y `a` (0.0, 0.5, 1.0). La precisión por pares en validación decrece de forma monótona al aumentar `a` para cada valor de `dsim`, y mejora ligeramente al aumentar `dsim` cuando `a=0.0`. No se documentan detalles sobre RLHF, DPO ni innovaciones de decodificación, ya que el modelo no genera texto. El uso previsto requiere la clase `PRMScorer` del repositorio de código MedCoast, que carga el `state_dict` sobre ModernBERT-base.

## Capacidades

- Puntuación de cadenas de razonamiento parciales en contextos de QA médico (scoring por pares).
- Reranking de respuestas o trayectorias de razonamiento generadas por otros modelos.
- Filtrado de datos de entrenamiento en dominios sanitarios mediante puntuaciones de preferencia.
- Evaluación automática de la calidad de razonamientos intermedios, no solo del resultado final.
- Integración en pipelines de búsqueda de respuestas o de verificación con la clase `PRMScorer`.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Reranking de respuestas médicas: dado un conjunto de candidatas generadas por un LLM, el PRM puntúa cada razonamiento parcial y permite seleccionar la trayectoria más fiable antes de mostrar la respuesta final.
- Filtrado de datasets de instrucciones médicas: se puntúan pares de razonamientos y se descartan los de menor calidad para construir datasets de entrenamiento más limpios.
- Verificación de cadenas de razonamiento en asistentes clínicos: el modelo actúa como juez intermedio que detecta pasos débiles en el razonamiento antes de que el sistema emita una recomendación.
- Evaluación de modelos generativos en benchmarks médicos: se usa como métrica automática de calidad de razonamiento, complementaria a la exactitud de la respuesta final.
- Búsqueda de respuestas (answer search) sobre candidatos: combinado con un generador, el PRM guía la exploración de múltiples cadenas y reduce el coste frente a un verificador generativo.
- Análisis de errores en producción: al puntuar cadenas parciales, permite identificar en qué paso del razonamiento falla el sistema y priorizar mejoras.

## Benchmarks y rendimiento

La model card proporciona la precisión por pares en validación para los nueve checkpoints de la familia. No se aportan resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Checkpoint | dsim | a | Precision por pares (val) |
|---|---|---|---|
| medcoast_prm_dsim0.75_a0.0.pt | 0.75 | 0.0 | 0.5995 |
| medcoast_prm_dsim0.75_a0.5.pt | 0.75 | 0.5 | 0.5757 |
| medcoast_prm_dsim0.75_a1.0.pt | 0.75 | 1.0 | 0.5225 |
| medcoast_prm_dsim0.8_a0.0.pt | 0.8 | 0.0 | 0.6035 |
| medcoast_prm_dsim0.8_a0.5.pt | 0.8 | 0.5 | 0.5590 |
| medcoast_prm_dsim0.8_a1.0.pt | 0.8 | 1.0 | 0.5143 |
| medcoast_prm_dsim0.85_a0.0.pt | 0.85 | 0.0 | 0.6093 |
| medcoast_prm_dsim0.85_a0.5.pt | 0.85 | 0.5 | 0.5411 |
| medcoast_prm_dsim0.85_a1.0.pt | 0.85 | 1.0 | 0.5101 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de ModernBERT-base y almacenarse en fp32, el checkpoint es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia en fp32; para lotes grandes se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: la model card solo documenta el uso mediante `PRMScorer` del repositorio MedCoast; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente compatible con esos motores sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedCoast PRM (este) | PRM sobre ModernBERT-base | 2048 tokens | apache-2.0 | Hugging Face, formato `.pt` |
| Otros PRM médicos | no disponible | no disponible | no disponible | no disponible |
| Verificadores generativos (LLM judge) | LLM decoder | variable | variable | amplia |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente un scorer de razonamiento; no genera texto ni responde preguntas por sí mismo.
- La entrada está limitada a 2048 tokens, lo que puede truncar razonamientos médicos largos.
- La precisión por pares en validación ronda el 0.60, lo que implica una tasa de error considerable para uso clínico directo.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta evaluar su robustez.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de puntuaciones poco fiables en dominios alejados del QA médico de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero el modelo no está validado para decisiones clínicas reales.
- El formato `.pt` requiere el código MedCoast (`model/prm_scorer.py`) y no es directamente portable a motores de inferencia estándar.
- No se especifican idiomas soportados; se asume inglés por el modelo base, pero no está confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/zhongys97/MedCoast-PRM-dsim0.8-a0.0
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Repositorio de código MedCoast (referenciado en la model card, ruta `model/prm_scorer.py`): no disponible como URL directa
