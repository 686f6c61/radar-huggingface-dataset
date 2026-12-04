# VictorYeste/social-focus-personal-focus-deberta-baseline

## Resumen

El modelo `social-focus-personal-focus-deberta-baseline` es un clasificador de texto multi-etiqueta desarrollado por Víctor Yeste (en colaboración con Paolo Rosso) que detecta dos valores humanos de orden superior según la teoria de valores de Schwartz: **Social Focus** y **Personal Focus**. Se construye sobre `microsoft/deberta-base` y se entrena sobre la porción en inglés, traducida automáticamente, del corpus ValueEval'24 / ValuesML. El modelo colapsa las anotaciones originales de "attained" y "constrained" en una única etiqueta binaria por valor (expresado o no expresado), produciendo dos probabilidades independientes por oración de entrada.

Se trata de la línea base textual del trabajo publicado en los artículos *Measuring Human Values in Text With Classifiers: Decision Rules, Bias, and Group Comparisons* (arXiv:2601.14172) y *Do Schwartz Higher-Order Values Help Sentence-Level Human Value Detection? When Hard Gating Hurts* (arXiv:2602.00913). Su relevancia radica en que sirve como punto de partida reproducible para investigación sobre detección de valores y lenguaje moral en discurso periodístico y político, así como para estudiar clasificación multi-etiqueta bajo desequilibrio de clases.

El modelo tiene 138,6 millones de parámetros, una licencia Apache 2.0 y un tamaño de repositorio de 0,6 GB. No es un modelo generativo: su única función es la clasificación de una sola oración en inglés, con una arquitectura personalizada (`EnhancedDebertaForSequenceClassification`) que requiere `trust_remote_code=True` para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-base) con cabeza de clasificación personalizada (`EnhancedDebertaForSequenceClassification`) |
| Parametros totales | 138.603.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de DeBERTa-base; el autor no la declara explícitamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-base`, un transformer encoder con atención desacoplada, y le añade una cabeza de clasificación multi-etiqueta implementada como código personalizado (`EnhancedDebertaForSequenceClassification`), que según la model card acepta "extra feature inputs" además de la entrada textual. La salida son dos logits (Social Focus y Personal Focus) sobre los que se aplica una sigmoid para obtener probabilidades independientes en [0,1].

El entrenamiento se realizó sobre la porción en inglés del corpus ValueEval'24 / ValuesML, que fue traducida automáticamente al inglés. Las 19 etiquetas originales del continuo refinado de Schwartz se agrupan en dos valores de orden superior: Social Focus (que agrupa Security: societal, Tradition, Conformity: rules, Conformity: interpersonal, Humility, Benevolence: caring, Benevolence: dependability, Universalism: concern, Universalism: nature y Universalism: tolerance) y Personal Focus (Self-direction: thought, Self-direction: action, Stimulation, Hedonism, Achievement, Power: dominance, Power: resources, Face y Security: personal). Las anotaciones "attained" y "constrained" se colapsan en una única etiqueta binaria por valor. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (lo más probable es que no, al tratarse de un clasificador supervisado). La model card menciona explícitamente el estudio de clasificación multi-etiqueta bajo desequilibrio de clases como contexto metodológico.

## Capacidades

- Clasificación multi-etiqueta de una sola oración en inglés en dos valores de orden superior: Social Focus y Personal Focus.
- Salida de probabilidades calibradas (vía sigmoid) para cada uno de los dos valores, permitiendo umbrales ajustables por el usuario.
- Detección de lenguaje moral y de valores en discurso periodístico y político.
- Capacidad de servir como línea base reproducible para experimentos sobre la teoria de valores de Schwartz en PLN.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de pensamiento (thinking mode).
- No procesa visión ni audio.
- Capacidad multilingüe limitada al inglés (el corpus original fue traducido automáticamente al inglés).

## Casos de uso

- **Análisis de discurso político**: clasificar titulares y párrafos de noticias políticas en inglés para medir la prevalencia de valores de enfoque social (tradición, conformidad, benevolencia, universalismo) frente a valores de enfoque personal (autodirección, estimulación, logro, poder). El modelo devuelve probabilidades por oración, lo que permite agregar métricas a nivel de artículo o de medio.

- **Investigación en teoria de valores de Schwartz**: utilizar el modelo como línea base en experimentos que comparen arquitecturas, estrategias de agrupación de etiquetas o técnicas de mitigación de desequilibrio de clases, tal como se describe en los artículos asociados.

- **Monitorización de contenido moral en redes sociales**: procesar oraciones individuales de publicaciones en inglés para detectar la presencia de valores sociales o personales, con umbral configurable, y construir series temporales de prevalencia de valores en un corpus.

- **Análisis de sesgo en clasificadores de valores**: emplear el modelo como referencia para estudiar cómo las decisiones de diseño (colapso de etiquetas, traducción automática, agrupación en valores de orden superior) afectan a las predicciones y a las comparaciones entre grupos, tema central del paper arXiv:2601.14172.

- **Filtrado y enriquecimiento de datasets**: etiquetar automáticamente oraciones de un corpus en inglés con las dos dimensiones de valor para priorizar subconjuntos de datos en estudios posteriores o para construir conjuntos de entrenamiento con supervisión débil.

- **Docencia y experimentación en PLN**: servir como ejemplo práctico de clasificación multi-etiqueta con DeBERTa, código personalizado y `trust_remote_code=True`, útil en cursos y talleres sobre transformers y análisis de valores.

## Benchmarks y rendimiento

La model card declara un `model-index` con la lista de resultados vacía (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 138,6 M de parámetros en precisión FP32, los pesos ocupan aproximadamente 0,55 GB; en FP16, unos 0,28 GB. Con activaciones y overhead de PyTorch, la inferencia cabe holgadamente en GPUs con 2 GB o más de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090). Para lotes grandes o despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- **¿Cabe en GPU consumer?**: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también puede ejecutarse en CPU para volúmenes moderados.
- **Opciones de despliegue**: al requerir `trust_remote_code=True` y código personalizado, no es compatible directamente con `pipeline("text-classification")` ni con herramientas que esperen arquitecturas estándar. El despliegue recomendado es mediante `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `VictorYeste/social-focus-personal-focus-deberta-baseline` | 138,6 M | no disponible | Clasificación multi-etiqueta de valores de Schwartz (2 etiquetas de orden superior) | apache-2.0 | Hugging Face |
| `microsoft/deberta-base` | 139 M (aprox.) | 512 tokens (estándar DeBERTa) | Modelo base de lenguaje, sin cabeza de clasificación de valores | MIT | Hugging Face |
| Clasificadores ValueEval'24 / ValuesML de referencia | no disponible | no disponible | Detección de las 19 etiquetas del continuo de Schwartz | no disponible | no disponible |

La comparación directa con otros clasificadores de valores del corpus ValueEval'24 / ValuesML no está disponible en la información proporcionada. El modelo base `microsoft/deberta-base` sirve como referencia arquitectónica, pero no realiza la tarea de detección de valores sin un entrenamiento adicional.

## Limitaciones y advertencias

- **Sesgos conocidos**: el modelo se entrena sobre la porción en inglés de un corpus traducido automáticamente, lo que puede introducir sesgos de traducción y de dominio (noticias y texto político). El propio artículo asociado estudia sesgos y comparaciones entre grupos, lo que sugiere que el autor reconoce limitaciones en este aspecto.
- **Riesgo de alucinación**: al ser un clasificador y no un modelo generativo, no "alucina" en el sentido habitual, pero puede producir falsos positivos y falsos negativos, especialmente bajo desequilibrio de clases.
- **Limitaciones de contexto e idioma**: solo admite inglés y una sola oración como entrada; no está diseñado para documentos largos ni para otros idiomas.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, pero la model card indica explícitamente que el modelo no fue entrenado ni auditado para decisiones de alto riesgo o seguridad crítica.
- **Caveat para producción**: requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; debe revisarse el código antes de desplegarlo en entornos de producción. Además, el umbral de decisión (por defecto 0,50 en el ejemplo) debe calibrarse según el caso de uso.
- **Madurez**: el modelo tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/VictorYeste/social-focus-personal-focus-deberta-baseline
- Paper arXiv:2601.14172: https://arxiv.org/abs/2601.14172
- Paper arXiv:2602.00913: https://arxiv.org/abs/2602.00913
- DOI: https://doi.org/10.57967/hf/8486
- Modelo base: https://huggingface.co/microsoft/deberta-base
