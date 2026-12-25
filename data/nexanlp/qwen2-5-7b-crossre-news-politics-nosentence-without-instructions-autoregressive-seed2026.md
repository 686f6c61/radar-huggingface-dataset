# NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026

## Resumen

El modelo `qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026` es un ajuste fino completo (full fine-tuning) de Qwen/Qwen2.5-7B-Instruct publicado por NexaNLP. Está especializado en tareas de extracción de relaciones (relation extraction, RE) sobre el subconjunto de noticias y política del dataset CrossRE, en una variante sin prefijo de frase ("without instructions") y entrenado con la semilla 2026. El objetivo es un modelo de dominio que prediga directamente relaciones entre entidades en pares de noticias, sin instrucciones explícitas en la entrada.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes, orientado a reproducir experimentos de CrossRE y no a un uso general. Hereda la arquitectura y el contexto de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros en el repositorio (15,2 GB en safetensors en BF16). Al ser un fine-tuning supervisado sobre un dataset concreto, sus capacidades generales pueden degradarse respecto al modelo base; por tanto, debe evaluarse como extractor de relaciones en el dominio de noticias y política, no como LLM generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2, base Qwen2.5-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en Qwen2.5-7B-Instruct (valor de la familia; no se indica configuración específica en esta ficha) |
| Tipos de cuantización | No se publican cuantizaciones del checkpoint; admite cuantización posterior tipo GPTQ/AWQ/GGUF derivada del formato safetensors |
| Idiomas soportados | No disponibles en la ficha (el modelo base Qwen2.5 soporta multimlenguaje, pero no se declara en esta variante) |
| Licencia | No disponible |
| Formato de pesos | safetensors (15,2 GB en el repositorio) |

## Arquitectura y entrenamiento

El checkpoint es un full fine-tuning del base Qwen2.5-7B-Instruct, un transformer decoder-only denso con normalización RMSNorm y Rotary Position Embeddings (RoPE), orientado a seguir instrucciones en el modelo original. Aquí se ha ajustado sin instrucciones en la entrada (variante "without-instructions" y "no Sentence: prefix"): la tarea consiste en que el modelo prediga las relaciones entre pares de entidades a partir del texto de noticias de política, en modo autoregresivo.

Los datos de entrenamiento se limitan a `fahmidiqbal/crossre_without_instructions_news-politics`, un subconjunto de CrossRE, con semilla 2026 y el campo `without_instruction_ar` según la model card. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, técnicas de alineación (RLHF/DPO) ni hiperparámetros del ajuste. El autor indica que las diez condiciones de evaluación se guardan en el directorio `evaluation/` del repositorio, aunque no se detallan sus métricas en la información proporcionada.

## Capacidades

- Extracción de relaciones (relation extraction) sobre texto de noticias y política en el esquema de CrossRE, sin instrucciones en la entrada.
- Predicción autoregresiva de etiquetas de relación entre pares de entidades en modo "no Sentence: prefix".
- Evaluación reproducible: el repositorio incluye las salidas de las diez condiciones de evaluación.
- Capacidades heredadas del base Qwen2.5-7B-Instruct (generación de texto, razonamiento, código, matemáticas, seguimiento de instrucciones) presentes en el modelo, pero no evaluadas ni garantizadas tras el full fine-tuning.
- Soporte de tool calling / function calling: potencialmente presente por herencia del base, pero no documentado en esta variante.
- Capacidades multilingües: no declaradas en la ficha; el uso recomendado es en inglés para el dominio de CrossRE salvo validación previa.
- Modo de razonamiento extendido (thinking): no documentado.

## Casos de uso

- Extracción de relaciones en corpus periodísticos: usar el modelo para identificar relaciones (por ejemplo, afiliación política, oposición, cooperación) entre entidades en pares de noticias de política, aprovechando que fue entrenado específicamente sobre este esquema.
- Reproducción de experimentos de CrossRE: el directorio `evaluation/` permite cotejar resultados con las diez condiciones originales para validar la reproducibilidad de la semilla 2026.
- Construcción de grafos de conocimiento político: aplicar el modelo sobre un feed de noticias para poblar aristas entre entidades y alimentar una base de datos de relaciones con trazabilidad por documento.
- Generación de datasets sintéticos anotados: el modelo puede etiquetar grandes volúmenes de noticias no etiquetadas para ampliar un conjunto de entrenamiento de RE, filtrando por confianza.
- Investigación en fine-tuning con semillas: comparar este checkpoint (seed 2026) con otras semillas para estudiar la varianza del ajuste en tareas de extracción estructurada.
- Análisis de cobertura mediática: detectar patrones de relación entre actores políticos a lo largo del tiempo mediante inferencia por lotes sobre archivos históricos de prensa.
- Pipeline de monitoreo documental con verificación humana: usar el modelo como primer filtro en un flujo de revisión de noticias, dado que es un modelo pequeño (7,6 B) desplegable en hardware moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las diez condiciones de evaluación están en el directorio `evaluation/` del repositorio, pero no se proporcionan métricas en los metadatos ni en la model card.

| Benchmark | Resultado | Comparación |
|---|---|---|
| CrossRE (10 condiciones) | No disponible (guardado en `evaluation/`) | No disponible |
| MMLU, HumanEval, GSM8K y otros | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB de pesos, con picos de 18-20 GB según longitud de contexto y batch, por lo que cabe en una RTX 4090 de 24 GB en BF16 con secuencias cortas, y con comodidad en A100 40/80 GB y H100.
- Cuantización a 8 bits: unos 8 GB de pesos; a 4 bits (GPTQ/AWQ/GGUF Q4): unos 4-5 GB, lo que permite ejecución en GPU consumer de 8-12 GB como RTX 3060, RTX 3070/4070 o incluso inferencia en CPU con llama.cpp.
- GPU recomendadas: H100 o A100 80 GB para evaluación por lotes de las diez condiciones; L40S o RTX 6000 Ada para producción; RTX 4090 para experimentación individual.
- Opciones de despliegue: vLLM, TGI y NeMo para inferencia servida con safetensors; conversión a GGUF para llama.cpp, Ollama y LM Studio; transformación a GPTQ/AWQ para despliegue cuantizado.
- Latencia y throughput: no disponibles; al ser un modelo denso de 7,6 B, el throughput típico en A100 80 GB con vLLM se sitúa en el orden de miles de tokens por segundo agregados, pero no hay cifras medidas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026` (NexaNLP) | 7,6 B | 32.768 (base) | CrossRE, noticias/política, sin instrucciones | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Propósito general con seguimiento de instrucciones | Qwen License (según base) | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 | Propósito general sin ajuste de instrucciones | Apache 2.0 (según base) | Hugging Face |
| Otros checkpoints CrossRE (no disponibles en la ficha) | No disponible | No disponible | CrossRE | No disponible | No disponible |

No se dispone de resultados de rendimiento para comparar frente a alternativas; la comparación relevante es estructural: este checkpoint es equivalente en tamaño y contexto al base Qwen2.5-7B-Instruct, con una especialización estrecha en RE de noticias.

## Limitaciones y advertencias

- El modelo está sobreajustado a la tarea y al dominio del dataset CrossRE de noticias y política; es previsible que pierda capacidades generales de chat e instrucciones tras el full fine-tuning.
- Licencia no disponible: antes de cualquier uso comercial debe consultarse la licencia del base Qwen2.5-7B-Instruct y la del dataset `fahmidiqbal/crossre_without_instructions_news-politics`; el autor remite a la licencia aplicable del modelo base.
- Riesgo de alucinación en la generación de relaciones: el modelo autoregresivo puede emitir etiquetas plausibles pero incorrectas cuando la relación no es claramente soportada por el texto; se recomienda validación y métricas de precisión en producción.
- Idiomas no declarados: el dominio de entrenamiento es inglés y no hay evidencia de buen comportamiento en castellano.
- No se documentan sesgos concretos; al trabajar sobre noticias políticas, puede heredar sesgos de la fuente y de la anotación de CrossRE.
- Cero descargas y cero likes: no existe validación independiente de la comunidad ni informes de fallos.
- Las diez condiciones de evaluación del directorio `evaluation/` no se resumen en la ficha; no es posible verificar el rendimiento declarado sin ejecutar la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed2026
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
