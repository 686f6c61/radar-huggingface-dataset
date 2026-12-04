# strangelab/legal-sbd-en-fp16-storage

## Resumen

`strangelab/legal-sbd-en-fp16-storage` es una conversión a float16 para almacenamiento del modelo `rcds/distilbert-SBD-en-judgements-laws`, un DistilBERT multilingüe afinado para detección de límites de frase (sentence boundary detection, SBD) en textos legales en inglés: sentencias judiciales y leyes. Lo publica Strange Lab, que no ha reentrenado el modelo, sino que ha redondeado los pesos a fp16 para reducir el tamaño del repositorio de 538,96 MB a 269,49 MB, manteniendo tokenizador, mapeo de etiquetas y configuración del checkpoint original.

El modelo resuelve un problema muy concreto en pipelines de procesamiento legal: segmentar correctamente documentos donde la puntuación convencional es ambigua o inexistente (citas, abreviaturas, numeración de artículos, saltos de línea). Se usa como paso previo a tareas posteriores de NLP jurídico, como resumen, recuperación de información o extracción de cláusulas, donde una segmentación errónea degrada toda la cadena.

Es relevante ahora porque ofrece una alternativa de almacenamiento a la mitad de tamaño con equivalencia funcional verificada: en 72 opiniones estadounidenses anotadas manualmente reprodujo exactamente los 23.643 inicios internos de frase del modelo original, con un F1 exacto de 97,08 % en ambos casos. La arquitectura es DistilBERT (transformer encoder destilado), con 134.736.387 parámetros totales y licencia CC BY 4.0. El contexto efectivo está limitado por la ventana de 512 tokens del modelo base, por lo que el autor recomienda usar `stride` y procesamiento por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, base `distilbert-base-multilingual-cased`) |
| Parametros totales | 134.736.387 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (ventana del modelo base; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | Pesos almacenados en float16; inferencia en float32 segun el ejemplo del autor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY 4.0 (DistilBERT subyacente bajo Apache 2.0) |
| Formato de pesos | safetensors (fp16 en almacenamiento) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, es decir, un transformer encoder destilado a partir de `distilbert-base-multilingual-cased`, con una cabeza de clasificación de tokens (`token-classification`) que etiqueta cada token como inicio de frase o no. La tarea es SBD: predecir los offsets de inicio y fin de cada frase dentro del documento. El checkpoint original (`rcds/distilbert-SBD-en-judgements-laws`) fue desarrollado en el marco del proyecto MultiLegalSBD por Tobias Brugger, Matthias Stürmer y Joel Niklaus, y afinado sobre sentencias y leyes en inglés.

Esta versión concreta no introduce cambios de arquitectura ni reentrenamiento: la model card indica explicitamente que "no tuvo lugar ningún entrenamiento durante la conversión". La única modificación es el redondeo de los pesos a float16 para almacenamiento, lo que reduce el repositorio a 0,3 GB. El ejemplo de uso carga los pesos en float32 para inferencia, de modo que el cálculo se realiza en precisión completa. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO en el checkpoint original.

## Capacidades

- Detección de límites de frase (SBD) en textos legales en inglés: sentencias judiciales y leyes.
- Clasificación a nivel de token con extracción de offsets (`start`/`end`) sobre el texto original.
- Manejo de texto con saltos de línea y estructuras propias de documentos jurídicos (citas, abreviaturas, numeración).
- Procesamiento por lotes (`batch_size=8`) y ventanas con solapamiento (`stride=64`) para documentos largos.
- Agregación de predicciones mediante `aggregation_strategy="simple"` en el pipeline de Transformers.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada: solo inglés, pese a derivar de un DistilBERT multilingüe.

## Casos de uso

- Segmentación previa a resumen automático de sentencias: el modelo divide opiniones judiciales en frases con offsets fiables, de modo que un modelo generativo posterior recibe unidades coherentes y no fragmentos cortados a mitad de cita o abreviatura.
- Extracción de cláusulas en contratos y leyes: al obtener límites de frase precisos sobre artículos y apartados, se pueden aislar cláusulas concretas para tareas de revisión o cumplimiento normativo.
- Pipeline de recuperación de información jurídica (RAG): la segmentación en frases permite indexar pasajes con granularidad controlada y mapear cada fragmento a su posición exacta en el documento fuente.
- Anonimización y redacción de documentos legales: los offsets permiten localizar entidades y frases completas antes de aplicar reglas de sustitución, evitando cortes que rompan nombres o referencias.
- Construcción de corpus anotados: útil para preprocesar grandes volúmenes de jurisprudencia antes de anotación manual o entrenamiento de modelos posteriores.
- Análisis de citas y referencias cruzadas: la detección de límites ayuda a separar citas legales del texto circundante, tarea propensa a errores con segmentadores basados solo en puntuación.
- Procesamiento por lotes en CPU: con 134,7 M de parámetros y latencia de referencia de 1,15 s por opinión en un Apple M4 con cuatro hilos, es viable en entornos sin GPU para volúmenes moderados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Corpus de evaluacion | 72 opiniones completas de EE. UU. anotadas manualmente |
| Inicios internos de frase reproducidos | 23.643 de 23.643 (identicos al modelo original) |
| F1 exacto de frontera | 97,08 % (identico al modelo original) |
| Inicios extra (falsos positivos) | 728 |
| Inicios omitidos (falsos negativos) | 652 |
| Latencia mediana en CPU (caliente) | 1,15 s por opinion (Apple M4, cuatro hilos de PyTorch) |
| Opiniones de pantalla adicionales | 8, con inicios identicos al modelo original |

Los grupos de evaluación cubren apelaciones de veteranos, ciberdelincuencia, propiedad intelectual y opiniones del Tribunal Supremo de EE. UU. No se dispone de resultados comparativos con otros modelos SBD en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 540 MB para los pesos, más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer.
- VRAM estimada si se mantiene fp16: aproximadamente 270 MB para los pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es más que suficiente. En A100 o H100 el cuello de botella será el preprocesado, no el modelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en sistemas con poca memoria.
- Opciones de despliegue: pipeline de Transformers (`token-classification`), exportación a ONNX, integración en servicios con FastAPI o similar. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: 1,15 s por opinión en CPU (Apple M4, cuatro hilos); con `batch_size=8` y GPU el throughput será sustancialmente mayor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `strangelab/legal-sbd-en-fp16-storage` | 134,7 M | 512 tokens | SBD legal en ingles | CC BY 4.0 | Hugging Face, 23 descargas |
| `rcds/distilbert-SBD-en-judgements-laws` (original) | 134,7 M | 512 tokens | SBD legal en ingles | CC BY 4.0 | Hugging Face |
| Otros modelos MultiLegalSBD (multilingues) | no disponible | no disponible | SBD legal multilingue | CC BY 4.0 | Hugging Face |

La comparación directa más relevante es con el checkpoint original: misma arquitectura, mismos parámetros y mismos resultados de evaluación (F1 97,08 %), con la diferencia de que esta versión ocupa la mitad en disco. No se dispone de datos de benchmarks frente a segmentadores alternativos (por ejemplo, basados en reglas o en modelos generativos) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas aunque el DistilBERT base sea multilingüe.
- Ventana de 512 tokens: los documentos largos requieren troceado con solapamiento (`stride`), lo que puede introducir duplicados o cortes en los bordes si no se gestiona con cuidado.
- Evaluación limitada: los resultados se basan en 72 opiniones estadounidenses y 8 opiniones adicionales; no se ha verificado el comportamiento en otros sistemas jurídicos (por ejemplo, derecho continental) ni en tipos documentales distintos.
- Exposición previa desconocida: la model card advierte que no se sabe si los documentos de evaluación estuvieron en el entrenamiento original, por lo que el F1 podría estar sobreestimado.
- Tasa de error no trivial: 728 inicios extra y 652 omitidos sobre 23.643, lo que implica que en producción conviene validar los offsets y no asumir segmentación perfecta.
- Riesgo de alucinación bajo: al ser un modelo de clasificación de tokens, no genera texto libre; el riesgo se limita a fronteras mal detectadas.
- Licencia CC BY 4.0: permite uso comercial con atribución a los autores originales (Brugger, Stürmer y Niklaus) y a Strange Lab por la conversión; el DistilBERT subyacente mantiene Apache 2.0.
- Conversión no validada más allá de la equivalencia funcional descrita: el redondeo a fp16 es solo de almacenamiento, pero cualquier uso que cargue los pesos directamente en fp16 (sin pasar a fp32) podría introducir diferencias numéricas no evaluadas por el autor.
- Modelo de nicho con muy poca adopción (23 descargas, 0 likes): no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/legal-sbd-en-fp16-storage
- Checkpoint original: https://huggingface.co/rcds/distilbert-SBD-en-judgements-laws/tree/7ef3ce2067039e01e4000d5e6a6d46128c569f56
- Repositorio MultiLegalSBD: https://github.com/tobiasbrugger/MultiLegalSBD
- Licencia MultiLegalSBD: https://github.com/tobiasbrugger/MultiLegalSBD/blob/cd96f9790462e301d0eedf3f48a050c5f5319827/LICENSE
- Paper MultiLegalSBD: https://doi.org/10.1145/3594536.3595132
- DistilBERT base multilingue: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Corpus de opiniones anotado: https://github.com/jsavelka/sbd_adjudicatory_dec/tree/5ca792d16fca21b84a4826146de9315ca6d34579
