# RandomArx/populist-matched_mmbert-small

## Resumen

`RandomArx/populist-matched_mmbert-small` es un clasificador de texto binario especializado en detectar discurso populista (`populist` frente a no populista). Lo desarrolla el usuario RandomArx y se construye mediante fine-tuning del modelo multilingüe `jhu-clsp/mmBERT-small` de JHU CLSP. El repositorio no contiene un único modelo, sino una colección de modelos fine-tuneados organizados en subcarpetas `<conjunto_de_entrenamiento>_s<semilla>/`, donde el conjunto puede ser `all` (las 25 lenguas del corpus) o una lengua concreta, y la semilla va de 42 a 46.

La característica metodológica distintiva es el "matched budget": cada conjunto de entrenamiento (tanto el multilingüe como cada una de las 25 lenguas) contiene exactamente el mismo número de publicaciones positivas y negativas, igual al presupuesto máximo que puede aportar la lengua con menos muestras. El entrenamiento y la parada temprana usan solo las muestras emparejadas, mientras que la evaluación se hace sobre el conjunto de test completo. El objetivo es evitar que el desequilibrio de clases o el distinto volumen de datos por lengua sesguen la comparación entre lenguas.

Se trata de un modelo de investigación pequeño (variante "small" de mmBERT), pensado para experimentación en clasificación de discurso político multilingüe más que para despliegue comercial a gran escala. No se han publicado datos de licencia, idiomas explícitos ni benchmarks en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like), base `jhu-clsp/mmBERT-small` |
| Parametros totales | no disponible (variante "small" de mmBERT; cifra exacta no publicada en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar vía transformers/GGUF, no documentada por el autor) |
| Idiomas soportados | 25 lenguas en el corpus de entrenamiento (lista no detallada en la información disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estándar de transformers) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder tipo BERT multilingüe de la familia mmBERT desarrollada por JHU CLSP, y se fine-tunea para clasificación de secuencias con dos etiquetas (1 = populista). Sobre la arquitectura base concreta (número de capas, dimensión oculta, mecanismo de atención) no hay datos en la información proporcionada más allá de que es un encoder transformer "small".

El aspecto técnico más relevante es el esquema de "matched budget": para cada una de las 25 lenguas y para el conjunto agregado `all`, se construye un conjunto de entrenamiento con idéntico número de ejemplos positivos y negativos, fijado por la lengua con menor disponibilidad. El entrenamiento y la parada temprana emplean exclusivamente esas muestras emparejadas, mientras que el test se evalúa sobre el conjunto de test completo. Se generan cinco semillas (42-46) por conjunto de entrenamiento, lo que permite estimar la varianza del fine-tuning. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset, ni uso de RLHF/DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación binaria de texto: etiqueta 1 = populista, etiqueta 0 = no populista.
- Clasificación multilingüe: modelos entrenados sobre el conjunto `all` (25 lenguas) y modelos monolingües por lengua.
- Evaluación controlada por presupuesto: cada subcarpeta corresponde a una configuración reproducible (conjunto de entrenamiento y semilla).
- Integración con el ecosistema transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer` con `subfolder`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador de secuencias, no un modelo generativo.
- Capacidad multilingüe limitada a las 25 lenguas del corpus; no se especifica cuáles.

## Casos de uso

- Investigación comparativa multilingüe sobre populismo: usar los modelos `all_s42` a `all_s46` y los monolingües para comparar el rendimiento entre lenguas bajo un presupuesto de entrenamiento idéntico, aislando el efecto del tamaño de datos.
- Análisis de discurso político en corpus de redes sociales: clasificar publicaciones como populistas o no populistas para estudios de comunicación política, con la ventaja de disponer de variantes por lengua.
- Etiquetado asistido de datasets: preetiquetar grandes corpus multilingües antes de una revisión humana, usando el modelo `all` como primera pasada.
- Monitorización de medios: filtrar y cuantificar retórica populista en flujos de noticias o posts por lengua, desplegando el submodelo correspondiente.
- Reproducibilidad de experimentos: las cinco semillas por configuración permiten calcular intervalos de confianza en las métricas y detectar inestabilidad del fine-tuning.
- Baseline para nuevos clasificadores: servir como referencia "matched budget" frente a modelos entrenados con datasets desequilibrados o de distinto tamaño por lengua.
- Estudio metodológico del desequilibrio de clases: comparar el efecto del emparejamiento positivo/negativo frente a entrenamiento con distribución natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un encoder "small" (cientos de millones de parámetros como máximo), la inferencia en fp32 requiere del orden de 1-2 GB y en fp16/bf16 alrededor de 0,5-1 GB, aunque la cifra exacta no está confirmada en la información proporcionada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia; para fine-tuning, una RTX 4090 o A100 acelera el proceso pero no es imprescindible por el tamaño reducido.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, dado el tamaño "small" del modelo base.
- Opciones de despliegue: transformers (nativo), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente ONNX o llama.cpp tras conversión (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RandomArx/populist-matched_mmbert-small` | no disponible (small) | no disponible | Clasificación de populismo, 25 lenguas | no disponible | Hugging Face (0 descargas) |
| `jhu-clsp/mmBERT-small` (base) | no disponible (small) | no disponible | Encoder multilingüe general | no disponible en la información | Hugging Face |
| Clasificadores de populismo basados en XLM-R | no disponible | 512 tokens típicamente | Clasificación multilingüe | variable según autor | Hugging Face / papers |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Modelo de investigación con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de robustez fuera del corpus de entrenamiento.
- Riesgo de sesgo: la definición de "populismo" es inherentemente subjetiva y depende del esquema de anotación del corpus original, no documentado en la información disponible.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos/negativos en la clasificación, especialmente en dominios distintos al de entrenamiento.
- Idiomas: solo se garantiza cobertura para las 25 lenguas del corpus; el rendimiento en otras lenguas no está evaluado.
- Contexto máximo no documentado: textos largos pueden truncarse sin que el autor lo advierta.
- El "matched budget" reduce el volumen de entrenamiento por lengua, lo que puede penalizar el rendimiento absoluto frente a modelos entrenados con todos los datos disponibles.
- Sin métricas publicadas: no es posible comparar su calidad con alternativas antes de evaluarlo en el propio corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/populist-matched_mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
