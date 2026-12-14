# uncrop/crs-purpose-coder-4b

## Resumen

CRS Purpose Coder 4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario uncrop, especializado en clasificación de proyectos de ayuda al desarrollo según los códigos de propósito del sistema CRS (Creditor Reporting System) de la OCDE. El modelo resuelve un problema concreto: dado el texto descriptivo de un proyecto de cooperación internacional, sugiere un código de propósito de cinco dígitos que determina cómo se contabiliza la actividad en las estadísticas sectoriales de ayuda oficial al desarrollo.

El adaptador se entrenó con datos del dataset uncrop/crs-purpose-coder-data y del repositorio alex-miller/oecd-dac-crs, y se evaluó sobre un conjunto sellado de 2.400 proyectos procedentes de 20 donantes no vistos durante el entrenamiento. Según la model card, alcanza un 60,2% de acierto a nivel de sector (tres primeros dígitos) y un 41,9% a nivel de propósito exacto (cinco dígitos), superando a un clasificador de palabras de referencia.

Es relevante para investigadores y organizaciones que trabajan con datos de ayuda humanitaria y desarrollo, ya que la clasificación manual de códigos CRS es costosa y propensa a inconsistencias. El modelo es un adaptador PEFT (LoRA) de pequeño tamaño (0,2 GB en el repositorio) que requiere el modelo base Qwen3.5-4B para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adapter LoRA sobre transformer Qwen3.5-4B (PEFT) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con los primeros 700 caracteres del texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés, francés, español |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo completo, sino de pesos de adaptación que se cargan junto al modelo base mediante la librería PEFT. La tarea es de clasificación de texto: dado un fragmento de descripción de proyecto, el modelo genera un código de propósito CRS de cinco dígitos.

El entrenamiento utilizó 80.000 filas reales que cubren 112 donantes y 224 códigos. Para mejorar el rendimiento en francés y español, se generaron 12.998 traducciones sintéticas (a partir de 6.500 descripciones en inglés seleccionadas rotando entre 221 códigos) mediante un proceso denominado Adaptive Data. La model card documenta que se probaron tres enfoques de adaptación (generar explicaciones, reescribir en lenguaje neutro y traducir el texto), rechazándose los dos primeros y escalando el tercero. La selección del modelo se realizó sobre 3.750 proyectos de validación y desarrollo, comparando el adaptador de 4B con un clasificador de palabras, un modelo de 2B y variantes con distintas cantidades de traducciones. La variante seleccionada (4c, con 12.990 traducciones) obtuvo un 43,57% de acierto exacto y un 63,36% a nivel de sector en validación.

## Capacidades

- Clasificación de descripciones de proyectos de ayuda al desarrollo en códigos CRS de cinco dígitos (propósito) y tres dígitos (sector).
- Generación de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Soporte multilingüe limitado a inglés, francés y español, con especial refuerzo en las dos últimas lenguas mediante datos de traducción sintética.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación asistida de proyectos en bases de datos de ayuda oficial: un analista introduce la descripción de un proyecto y el modelo sugiere un código CRS que el analista puede validar contra las definiciones vigentes de la OCDE, reduciendo el tiempo de codificación manual.
- Auditoría de coherencia en informes de donantes: el modelo permite comparar el código reportado con la sugerencia del adaptador y detectar posibles discrepancias que merezcan revisión.
- Normalización de datos históricos: organizaciones con registros antiguos de proyectos pueden usar el modelo para asignar códigos CRS a descripciones que carecen de ellos, facilitando análisis sectoriales retrospectivos.
- Análisis sectorial agregado: al clasificar grandes volúmenes de descripciones, el modelo permite construir totales por sector (tres dígitos) con mayor cobertura que un clasificador léxico, según los resultados reportados.
- Procesamiento de proyectos en francés y español: el refuerzo mediante traducciones sintéticas permite clasificar descripciones en estas lenguas con un rendimiento superior al de un clasificador de palabras (38,1% y 33,3% de acierto exacto respectivamente en validación, frente a 22,4% y 22,2%).
- Investigación sobre financiación del desarrollo: investigadores que analizan flujos de ayuda pueden usar el adaptador para etiquetar corpus de proyectos y estudiar la distribución sectorial de la financiación.
- Integración en pipelines de datos humanitarios: el adaptador puede ejecutarse sobre el modelo base Qwen3.5-4B en entornos con GPU de gama media para clasificar lotes de descripciones de forma automatizada.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto de test sellado de 2.400 proyectos de 20 donantes no vistos (120 proyectos por donante):

| Medida | Clasificador de palabras | CRS Purpose Coder | Diferencia |
|---|---:|---:|---:|
| Sector (tres primeros dígitos) | 52,9% (1.270) | 60,2% (1.445) | +175 aciertos |
| Propósito exacto (cinco dígitos) | 36,0% (865) | 41,9% (1.005) | +140 aciertos |

La ganancia en propósito exacto fue de +5,83 puntos porcentuales, con intervalo de confianza del 95% de +3,88 a +7,79 al remuestrear proyectos, y de +3,08 a +8,63 al remuestrear donantes completos (4.000 remuestreos, semilla 0). El adaptador lideró en códigos exactos en 18 de los 20 donantes.

Resultados de selección de modelo sobre 3.750 proyectos de validación y desarrollo:

| Modelo | Propósito exacto | Sector |
|---|---:|---:|
| Clasificador de palabras | 38,96% | 55,23% |
| 4B entrenamiento completo, solo dígitos | 39,44% | 60,35% |
| 2B entrenamiento completo, objetivo nombrado | 42,21% | 62,85% |
| 4B adaptador, solo filas reales (4b) | 41,95% | 62,19% |
| 4B adaptador, 12.990 traducciones (4c) | 43,57% | 63,36% |
| 4B adaptador, 38.983 traducciones (4d) | 42,59% | 61,57% |

Desglose por idioma estimado en validación:

| Idioma | Proyectos | Clasificador de palabras | Solo filas reales | Con 12.990 traducciones |
|---|---:|---:|---:|---:|
| Inglés | 2.995 | 38,8% | 42,1% | 43,3% |
| Francés | 134 | 22,4% | 32,1% | 38,1% |
| Español | 45 | 22,2% | 22,2% | 33,3% |

## Requisitos de hardware

- El adaptador LoRA es de pequeño tamaño (0,2 GB en el repositorio), pero requiere cargar el modelo base Qwen3.5-4B para la inferencia.
- VRAM estimada para el modelo base en precisión completa (FP16): aproximadamente 8 GB; en cuantización de 4 bits, aproximadamente 2,5-3 GB. No se dispone de datos específicos de cuantización para este adaptador en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3070/4060 Ti o superior); para cuantización 4 bits, GPU con 4-6 GB de VRAM podrían ser suficientes.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se cargue el modelo base con cuantización adecuada.
- Opciones de despliegue: la librería PEFT permite cargar el adaptador sobre el modelo base con Transformers. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito exacto (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRS Purpose Coder 4B (adaptador) | 4B (base) + LoRA | No disponible | 41,9% | Apache 2.0 | Hugging Face |
| Clasificador de palabras (TF-IDF) | No aplica | No aplica | 36,0% | No disponible | Baseline interno |
| Modelo 2B entrenamiento completo | 2B | No disponible | 42,21% (validación) | No disponible | No disponible |

La comparativa se limita a los modelos evaluados en la model card. No se dispone de información sobre otros adaptadores o modelos especializados en códigos CRS para una comparación más amplia.

## Limitaciones y advertencias

- El rendimiento es moderado: un 41,9% de acierto en propósito exacto implica que más de la mitad de las sugerencias no coinciden con el código reportado. El modelo debe usarse como asistencia, no como sustituto de la validación humana.
- Los códigos de referencia provienen de nombres de propósito reportados; una discrepancia no implica necesariamente un error de reporte.
- El modelo se evaluó con los primeros 700 caracteres del texto, lo que puede limitar su rendimiento en descripciones largas.
- El soporte multilingüe se basa en traducciones sintéticas, con un rendimiento inferior en francés (38,1%) y español (33,3%) frente al inglés (43,3%) en validación.
- El conjunto de test cubre solo 20 donantes, por lo que la generalización a otros contextos no está garantizada.
- No se documentan sesgos específicos, pero al tratarse de un adaptador sobre un modelo base, puede heredar sesgos de Qwen3.5-4B.
- Riesgo de alucinación inherente a los modelos generativos: el modelo podría generar códigos que no correspondan a ninguna categoría CRS válida, aunque la tarea está acotada a la generación de códigos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que deben verificarse.
- El adaptador requiere el modelo base para funcionar; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncrop/crs-purpose-coder-4b
- Dataset de entrenamiento y predicciones: https://huggingface.co/datasets/uncrop/crs-purpose-coder-data
- Dataset OCDE DAC CRS: https://huggingface.co/datasets/alex-miller/oecd-dac-crs
- Demo en Spaces: https://huggingface.co/spaces/uncrop/crs-purpose-coder
- Notebook de reproducción en Kaggle: https://www.kaggle.com/code/automationbyrajeev/crs-purpose-coder-repro
- Modelo en Kaggle: https://www.kaggle.com/models/automationbyrajeev/crs-purpose-coder
- Definiciones de códigos CRS de la OCDE: https://development-finance-codelists.oecd.org/CodesList.aspx
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
