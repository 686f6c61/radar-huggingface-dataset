# wearewaiv/phaet

## Resumen

Phaet es un modelo de visión por computador especializado en patología digital, desarrollado por wearewaiv como un ajuste fino (finetune) del modelo base owkin/phikon-v2. Se distribuye a través de Hugging Face con la librería transformers y el pipeline de extracción de características de imagen (image-feature-extraction), lo que lo orienta a la generación de representaciones vectoriales de imágenes histopatológicas más que a la generación de texto.

El modelo cuenta con aproximadamente 303 millones de parámetros en sus pesos completos y un repositorio de 1,2 GB en formato safetensors. Su relevancia radica en que ofrece una alternativa especializada para tareas de análisis de tejidos en el ámbito médico, partiendo de un encoder preentrenado en patología como es Phikon-v2 de Owkin, lo que reduce la necesidad de entrenar desde cero en dominios con datos escasos y costosos de anotar.

El acceso al modelo está restringido (gated) en Hugging Face, por lo que los usuarios deben aceptar condiciones adicionales antes de descargarlo. La licencia se declara como "other", lo que implica condiciones específicas que conviene revisar antes de cualquier uso, especialmente en contextos comerciales o clínicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (finetuned_encoder), basado en owkin/phikon-v2; detalles internos no disponibles |
| Parametros totales | 303.351.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas declaradas) |
| Licencia | other (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Phaet se presenta como un encoder de visión ajustado a partir de owkin/phikon-v2, un modelo base preentrenado para patología digital. La etiqueta "finetuned_encoder" y el pipeline "image-feature-extraction" indican que su función principal es transformar imágenes histopatológicas en representaciones vectoriales útiles para tareas posteriores como clasificación, recuperación o agrupamiento.

No se dispone de información detallada sobre el número de tokens o imágenes de entrenamiento, la composición del dataset de ajuste fino, ni sobre el uso de técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la herencia del encoder base. El modelo incluye código personalizado (custom_code), lo que sugiere que requiere cargar módulos propios al instanciarlo con transformers.

## Capacidades

- Extracción de características de imágenes, orientada a imágenes de patología digital.
- Generación de embeddings para tareas downstream como clasificación de tejidos, detección de patrones o búsqueda por similitud.
- Integración con el pipeline image-feature-extraction de transformers.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión general, audio ni tool calling.
- No se declara soporte multilingüe ni modo de razonamiento explícito.
- El modelo requiere código personalizado (custom_code) para su carga.

## Casos de uso

- Clasificación de tejidos histopatológicos: el modelo genera embeddings de parches o imágenes completas que pueden alimentar un clasificador ligero entrenado para distinguir tipos de tejido o detectar anomalías, aprovechando el preentrenamiento en patología de Phikon-v2.
- Búsqueda por similitud en archivos de biopsias: los vectores extraídos permiten indexar miles de imágenes y recuperar casos morfológicamente similares para revisión o control de calidad.
- Agrupamiento no supervisado de muestras: los embeddings sirven para agrupar imágenes por patrones morfológicos y priorizar la revisión de casos atípicos en un flujo de trabajo clínico o de investigación.
- Preprocesamiento para modelos de diagnóstico: Phaet actúa como extractor de características congelado en pipelines donde un cabezal específico realiza la predicción final, reduciendo el coste de entrenamiento frente a modelos entrenados desde cero.
- Análisis de imágenes en investigación traslacional: en estudios con cohorts de imágenes histológicas, los embeddings permiten análisis exploratorios, reducción de dimensionalidad y visualización de la distribución de muestras.
- Integración en sistemas de gestión de imagen patológica: el pipeline image-feature-extraction de transformers facilita incorporar la extracción de características a servidores de inferencia existentes sin reescribir la infraestructura.
- Evaluación comparativa de encoders: al ser un finetune de Phikon-v2, puede usarse como referencia para medir si el ajuste fino aporta mejoras en tareas concretas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 303 millones de parámetros en precisión completa (fp32) se situaría en torno a 1,2 GB de pesos, y en fp16/bf16 alrededor de 0,6 GB, a lo que habría que sumar la memoria de activaciones según el tamaño de imagen.
- GPU recomendadas: no disponible; por tamaño, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como con A100 o H100 para procesamiento por lotes a mayor escala.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: transformers con el pipeline image-feature-extraction; no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/phaet | 303.351.808 | no disponible | Extracción de características en patología | other (gated) | Hugging Face, acceso restringido |
| owkin/phikon-v2 | no disponible en la información proporcionada | no disponible | Encoder de patología (modelo base) | no disponible | Hugging Face |
| Otros encoders de patología | no disponible | no disponible | Extracción de características | no disponible | no disponible |

La comparación más directa es con owkin/phikon-v2, del que Phaet deriva mediante ajuste fino. No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre datos de patología, puede heredar sesgos de los conjuntos de imágenes utilizados en el modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden producir representaciones poco fiables en dominios o tipos de tejido alejados de los datos de entrenamiento.
- Limitaciones de contexto o idioma: el modelo es de visión y no declara capacidades lingüísticas ni ventana de contexto textual.
- Restricciones de licencia: la licencia "other" y el acceso restringido (gated) implican condiciones adicionales que deben revisarse antes de uso comercial o clínico.
- Caveats para producción: requiere código personalizado (custom_code) para cargarse; no se documentan cuantizaciones ni formatos alternativos a safetensors; el número de descargas (45) y likes (2) es bajo, lo que sugiere una validación comunitaria limitada.
- Uso clínico: no se declara validación regulatoria ni certificación médica; cualquier aplicación en diagnóstico debe someterse a las evaluaciones y aprobaciones correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Referencia arXiv indicada en los tags: arxiv:2607.22861 (no verificada en la información proporcionada)
