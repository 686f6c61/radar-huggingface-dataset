# RandomArx/antielite-matched_mbert-cased

## Resumen

RandomArx/antielite-matched_mbert-cased es un clasificador de texto binario especializado en detectar anti-elitismo (`antielite`) en publicaciones, desarrollado por el usuario RandomArx. Se trata de un fine-tuning de `google-bert/bert-base-multilingual-cased`, el encoder BERT multilingüe de Google con arquitectura transformer y aproximadamente 178 millones de parámetros, adaptado mediante la libreta `07_matched_budget_antielite.ipynb` para la tarea de clasificación de secuencias.

La característica metodológica central es el entrenamiento con presupuesto equilibrado (matched budget): cada conjunto de entrenamiento, tanto el multilingüe `all` que agrupa 25 idiomas como cada uno de los conjuntos por idioma individual, contiene exactamente el mismo número de publicaciones positivas y negativas, tomando el mayor volumen que cada idioma puede aportar. El entrenamiento y la parada temprana emplean únicamente las muestras equilibradas, mientras que la evaluación se realiza sobre el conjunto de test completo sin reequilibrar.

El repositorio no contiene un único modelo, sino múltiples subcarpetas correspondientes a cada combinación de conjunto de entrenamiento y semilla (42 a 46), con la convención `<training set>_s<seed>/`. Cada subcarpeta incluye su propio README con la tasa de aprendizaje y los detalles del ajuste. Es relevante para investigadores que trabajen en detección de discurso populista y anti-elitista en redes sociales multilingües, aunque el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tuning para clasificación de secuencias |
| Parametros totales | Aproximadamente 178 millones (heredados de bert-base-multilingual-cased) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 25 idiomas en el conjunto de entrenamiento multilingüe `all`; lista concreta no disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos de transformers (safetensors o PyTorch, no especificado) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-multilingual-cased`, un transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado de forma multilingüe. Sobre esta base se añade una cabeza de clasificación de secuencias con dos etiquetas (0 = no anti-elitista, 1 = anti-elitista) y se realiza un fine-tuning supervisado sobre datos anotados de publicaciones.

La innovación metodológica es el esquema de matched budget: para cada uno de los 25 idiomas y para el conjunto agregado `all`, se construye un conjunto de entrenamiento con igual número de ejemplos positivos y negativos, limitado por el idioma con menor disponibilidad de la clase minoritaria. Esto evita el desbalance de clases y permite comparaciones justas entre idiomas y entre el modelo monolingüe y el multilingüe. El entrenamiento y la parada temprana usan solo esas muestras equilibradas, mientras que la evaluación se hace sobre el test completo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Clasificación binaria de texto: distingue publicaciones con contenido anti-elitista (etiqueta 1) de las que no lo son (etiqueta 0).
- Procesamiento multilingüe: el conjunto `all` cubre 25 idiomas, y existen submodelos por idioma individual.
- Manejo de textos de hasta 512 tokens, adecuado para publicaciones de redes sociales y párrafos cortos.
- Inferencia estándar de transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`, con carga por subcarpeta.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas: clasificar publicaciones entrantes para señalar discurso anti-elitista y derivarlas a revisión humana, usando el submodelo del idioma correspondiente o el conjunto `all`.
- Investigación en ciencias sociales: etiquetar grandes corpus de redes sociales en varios idiomas para estudiar la prevalencia de retórica anti-elitista a lo largo del tiempo y entre países.
- Monitorización de discurso político: analizar cuentas y hilos de debate para cuantificar la intensidad de mensajes contra las élites durante campañas electorales.
- Filtrado previo en pipelines de análisis: usar el clasificador como primera etapa barata (encoder de 178 M de parámetros) antes de modelos generativos más costosos que requieran contexto adicional.
- Estudios comparativos multilingües: aprovechar los submodelos por idioma y el modelo `all` para medir si el rendimiento en un idioma concreto mejora al entrenar solo con datos de ese idioma.
- Construcción de datasets etiquetados: preanotar corpus nuevos con el clasificador y revisar manualmente las predicciones de alta confianza para acelerar el etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 para 178 M de parámetros, y alrededor de 0,4 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño y se usarían solo por agregación de peticiones.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, o exportación a GGUF para llama.cpp; no se documenta soporte específico de vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-matched_mbert-cased | ~178 M | 512 | Clasificación anti-elitismo | No disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-cased | ~178 M | 512 | Encoder multilingüe base | Apache 2.0 | Hugging Face, ampliamente usado |
| xlm-roberta-base | ~278 M | 512 | Encoder multilingüe base | MIT | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad ni de informes independientes de calidad.
- Riesgo de sesgo: el modelo se entrena sobre anotaciones de anti-elitismo cuya definición y criterios de anotación no se detallan, lo que puede introducir sesgos culturales o lingüísticos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en idiomas con pocos ejemplos.
- Lista completa de idiomas no disponible; solo se sabe que son 25 en el conjunto `all`.
- Límite de 512 tokens: textos más largos deben truncarse o segmentarse, lo que puede perder contexto relevante.
- El repositorio contiene múltiples subcarpetas; es necesario seleccionar explícitamente la combinación de conjunto y semilla, lo que añade complejidad operativa.
- Sin información sobre calibración de probabilidades ni umbrales recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/antielite-matched_mbert-cased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
