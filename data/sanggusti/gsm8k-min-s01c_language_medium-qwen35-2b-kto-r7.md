# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7` es un ajuste fino (fine-tuning) del modelo Qwen3.5 de 2B parámetros, desarrollado por el usuario sanggusti y publicado en Hugging Face. El modelo se ha entrenado mediante KTO (Kahneman-Tversky Optimization), una técnica de alineación por preferencias alternativa a RLHF y DPO, sobre el conjunto de datos GSM8K, un benchmark de problemas matemáticos de nivel escolar. El nombre del repositorio sugiere un experimento dentro de una serie de ablaciones (s01c, variante "language_medium", repetición r7) orientado a estudiar el efecto del ajuste por preferencias en razonamiento matemático.

El modelo cuenta con 1.881.825.088 parámetros totales según los pesos en safetensors, lo que corresponde a la variante de aproximadamente 2B del modelo base Qwen3.5. Es un modelo de generación de texto de tipo conversacional, etiquetado con `qwen3_5_text`, lo que indica que emplea la arquitectura de texto de la familia Qwen3.5. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni la licencia, ya que la model card es la plantilla automática de Hugging Face sin cumplimentar.

La relevancia de este modelo es principalmente experimental: sirve como artefacto de investigación para evaluar cómo KTO afecta a las capacidades de razonamiento matemático de un modelo pequeño (2B) y para reproducir experimentos de alineación con preferencias. No está pensado como modelo de producción, dado que no hay documentación sobre datos de entrenamiento, hiperparámetros ni evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Tecnica de alineacion | KTO (Kahneman-Tversky Optimization) |
| Dataset de entrenamiento | GSM8K (segun nombre del repositorio) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de texto de Qwen3.5, una familia de transformers decoder-only con atención causal. El tag `qwen3_5_text` confirma que se emplea la torre de texto, aunque no se especifica en la información disponible si el modelo base es denso o híbrido, ni detalles sobre atención lineal, decodificación especulativa u otras innovaciones. El tamaño de 1,88 B de parámetros es coherente con una variante pequeña de la familia Qwen3.5, pero no se dispone de la ficha técnica oficial del modelo base en la información proporcionada.

El entrenamiento consiste en un ajuste fino con KTO, una variante de optimización por preferencias que modela la utilidad según la teoría de perspectivas de Kahneman y Tversky, y que no requiere pares de preferencia emparejados sino etiquetas binarias de deseabilidad. El nombre del repositorio indica que el conjunto de datos empleado es GSM8K, el benchmark de problemas matemáticos de primaria, y que se trata de una repetición (r7) dentro de una serie de experimentos (s01c). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros (learning rate, batch size, épocas), ni sobre si hubo una fase previa de SFT. La model card no documenta el procedimiento.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento matemático de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K (sin datos de evaluación que lo confirmen).
- No se dispone de información sobre soporte de tool calling ni function calling.
- No se dispone de información sobre capacidades de agente o razonamiento multi-paso más allá del entrenamiento matemático.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades especiales como modo de razonamiento explícito, visión o audio.

## Casos de uso

- Investigación en alineación por preferencias: el modelo sirve como artefacto para estudiar el efecto de KTO sobre un modelo pequeño de 2B, comparando con variantes entrenadas con DPO o RLHF en la misma serie de experimentos.
- Reproducción de experimentos de razonamiento matemático: dado que el nombre indica entrenamiento sobre GSM8K, puede emplearse para reproducir curvas de aprendizaje y evaluar la retención de capacidades matemáticas tras la alineación.
- Evaluación de olvido catastrófico: al ser un ajuste fino sobre un modelo base pequeño, es útil para medir cuánto se degradan capacidades generales tras el entrenamiento con KTO sobre un dataset específico.
- Prototipado de asistentes conversacionales ligeros: con ~1,88 B de parámetros, puede desplegarse en entornos con recursos limitados para pruebas de concepto de chat, siempre que se validen previamente sus respuestas.
- Generación de datos sintéticos para experimentos: puede emplearse para producir borradores de soluciones matemáticas que luego se filtren, como parte de pipelines de aumento de datos en investigación.
- Docencia y formación: sirve como ejemplo práctico de un modelo ajustado con TRL/KTO para cursos sobre fine-tuning y alineación, dado su tamaño manejable y su disponibilidad en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para los pesos, más overhead de activaciones y KV cache (estimación típica de 5-7 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~2 GB para pesos; en 4 bits: ~1 GB para pesos (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 3070, 4060, 4070) puede alojar el modelo en fp16; en cuantización 4 bits cabe en GPUs de 4-6 GB.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama (requiere conversión a GGUF, no publicada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7 | ~1,88 B | no disponible | no disponible | Hugging Face | Ajuste KTO sobre GSM8K, sin documentación |
| Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama | Modelo base instructivo de referencia de tamano similar |
| Qwen2.5-Math-1.5B-Instruct | ~1,54 B | 4.096 tokens | Apache 2.0 | Hugging Face | Especializado en matemáticas, comparable en propósito |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera de otro ecosistema |

La comparación con Qwen2.5 se ofrece como referencia de la generación anterior de la familia, ya que no se dispone de la ficha oficial de Qwen3.5 en la información proporcionada. No se dispone de datos de rendimiento del modelo evaluado para comparar numéricamente.

## Limitaciones y advertencias

- La model card es la plantilla automática de Hugging Face: no documenta datos de entrenamiento, hiperparámetros, evaluación ni uso previsto.
- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se documentan los idiomas soportados; se desconoce si el ajuste KTO degradó capacidades multilingües del modelo base.
- Riesgo elevado de alucinación y de sobreajuste al formato de GSM8K: al haberse entrenado sobre un único benchmark matemático, es probable que el modelo reproduzca patrones del dataset y falle fuera de distribución.
- No hay evaluación publicada: no puede afirmarse que el modelo mejore en matemáticas respecto al base sin datos que lo respalden.
- El nombre del repositorio sugiere un experimento de ablación (repetición r7), por lo que puede tratarse de un checkpoint intermedio o de un artefacto de investigación no destinado a uso general.
- Sin información sobre sesgos: no se puede evaluar el sesgo demográfico, cultural o lingüístico introducido por el dataset GSM8K ni por el modelo base.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r7
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Paper de TRL (Transformer Reinforcement Learning): https://arxiv.org/abs/2404.14710
- Paper de GSM8K: https://arxiv.org/abs/2110.14168
- Calculadora de impacto ambiental ML (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre estimación de emisiones: https://arxiv.org/abs/1910.09700
