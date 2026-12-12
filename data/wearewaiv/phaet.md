# wearewaiv/phaet

## Resumen

Phaet es un modelo de visión por computador especializado en patología digital, desarrollado por wearewaiv como un ajuste fino (fine-tune) del modelo base owkin/phikon-v2. Se trata de un encoder de imágenes orientado a la extracción de características (image-feature-extraction), pensado para alimentar pipelines de análisis histopatológico: clasificación de tejidos, recuperación de imágenes similares, detección de patrones tumorales y tareas downstream que requieren representaciones densas de imágenes de portaobjetos completos.

El modelo cuenta con aproximadamente 303 millones de parámetros y se distribuye en formato safetensors con código personalizado (custom_code), lo que implica que su carga requiere confiar en la implementación incluida en el repositorio. Su relevancia actual radica en la creciente demanda de encoders especializados en dominios médicos que sirvan como base para sistemas de apoyo al diagnóstico, donde los modelos genéricos de visión rinden peor que los preentrenados sobre datos histológicos.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia figura como "other", por lo que las condiciones exactas de uso comercial deben consultarse en el repositorio. No se dispone de información publicada sobre idiomas soportados ni sobre el volumen o composición del dataset de ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de visión (finetuned_encoder), basado en owkin/phikon-v2 |
| Parámetros totales | 303.351.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Pipeline | image-feature-extraction |
| Tamaño del repositorio | 1,2 GB |
| Modelo base | owkin/phikon-v2 |
| Código personalizado | sí (custom_code) |
| Descargas | 42 |
| Likes | 2 |

## Arquitectura y entrenamiento

Phaet es un encoder de visión derivado por ajuste fino de owkin/phikon-v2, un modelo de la familia Phikon orientada a patología computacional. La arquitectura subyacente corresponde a un transformer de visión (ViT) adaptado al dominio histológico, con 303 millones de parámetros. El pipeline declarado es image-feature-extraction, lo que indica que su salida principal son embeddings de imagen de alta dimensionalidad, no logits de clasificación.

No se dispone de información publicada sobre el número de tokens o imágenes utilizadas en el ajuste fino, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO (poco habituales en encoders de visión). El tag finetuned_encoder sugiere que el ajuste se orientó a refinar las representaciones del modelo base para una tarea o conjunto de datos concreto, pero los detalles no están disponibles en la información proporcionada. El uso de custom_code implica que la arquitectura exacta puede diferir de la clase estándar de transformers y requiere cargar código remoto.

## Capacidades

- Extracción de características de imágenes histopatológicas: genera embeddings densos utilizables en tareas downstream como clasificación, clustering o recuperación.
- Procesamiento de parches de tejido (tiles) procedentes de portaobjetos completos (WSI), el flujo habitual en patología computacional.
- Base para modelos de clasificación supervisada: los embeddings pueden alimentar cabezas lineales o MLP para detección de tumores, gradación o subtipado.
- Búsqueda y recuperación de imágenes similares (image retrieval) mediante similitud en el espacio de embeddings.
- Análisis no supervisado: agrupamiento de parches por morfología, detección de outliers o segmentación asistida.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, dado que no es un modelo de lenguaje.
- No se ha documentado modo thinking, visión general (fuera de patología), audio ni generación de texto.

## Casos de uso

- Detección asistida de cáncer en portaobjetos: los embeddings de cada parche se clasifican con una cabeza supervisada entrenada sobre las representaciones de Phaet, permitiendo localizar regiones tumorales en WSI con un coste computacional menor que entrenar un ViT desde cero.
- Recuperación de casos similares en archivos hospitalarios: indexar los embeddings de todos los portaobjetos de un servicio de anatomía patológica y usar búsqueda por similitud vectorial para encontrar casos morfológicamente parecidos, útil en segunda opinión y docencia.
- Control de calidad de tinciones: comparar la distribución de embeddings de un lote de portaobjetos con la de un lote de referencia para detectar desviaciones por problemas de tinción o escaneo.
- Preentrenamiento de modelos downstream con pocas etiquetas: al congelar el encoder y entrenar solo una cabeza lineal, se reducen los requisitos de datos anotados, algo crítico en patología donde las anotaciones son costosas.
- Agrupamiento morfológico no supervisado: agrupar miles de parches por tipo de tejido o patrón arquitectural para exploración de cohortes y descubrimiento de subtipos.
- Pipeline de investigación traslacional: extraer características de biobancos completos para asociarlas a variables clínicas o genómicas (por ejemplo, predicción de mutaciones a partir de morfología).
- Filtrado previo en sistemas de triaje: descartar parches sin tejido informativo (fondo, artefactos) antes de pasarlos a modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2-1,5 GB solo para pesos, más activaciones; en fp16/bf16, en torno a 0,6-0,8 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia por lotes pequeños; A100, H100 o L40S para procesar portaobjetos completos a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, siempre que se use fp16 y lotes moderados.
- Opciones de despliegue: transformers con carga de código personalizado (trust_remote_code), exportación a ONNX/TensorRT para producción, o TorchServe; no se ha confirmado soporte en vLLM, llama.cpp ni Ollama (no aplicables a un encoder de visión).
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del tamaño de parche, el lote y la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Licencia | Acceso |
|---|---|---|---|---|
| wearewaiv/phaet | 303 M | Patología (fine-tune de phikon-v2) | other | Restringido (gated) |
| owkin/phikon-v2 | no disponible en esta ficha | Patología | no disponible | no disponible |
| Modelos ViT genéricos (p. ej. ViT-L) | ~300 M | Visión general | variable | Abierto |

No se dispone de datos de rendimiento comparativo entre Phaet y alternativas dentro de la información proporcionada; la comparación se limita a parámetros, dominio y condiciones de acceso.

## Limitaciones y advertencias

- Modelo de dominio específico: entrenado para patología; su uso fuera de imágenes histológicas no está validado y probablemente degrade.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; la licencia "other" debe revisarse antes de cualquier uso comercial o clínico.
- Uso clínico: no es un dispositivo médico; cualquier aplicación en diagnóstico requiere validación regulatoria y supervisión profesional.
- Sesgos: no se ha documentado la composición del dataset de ajuste, por lo que no puede evaluarse el sesgo por tipo de tejido, tinción, escáner o población.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir clasificaciones erróneas si la cabeza downstream no está bien calibrada.
- Dependencia de código personalizado: la carga requiere trust_remote_code, lo que introduce un riesgo de seguridad en entornos de producción.
- Sin información sobre cuantización ni idiomas: no se puede confirmar su comportamiento en despliegues de baja precisión.
- Comunidad reducida: 42 descargas y 2 likes en el momento de la consulta, lo que limita la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Paper referenciado en los tags: arXiv:2607.22861 (no verificable en la información disponible)
