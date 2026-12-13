# wearewaiv/mascaret

## Resumen

Mascaret es un modelo de visión por computador especializado en patología digital, desarrollado por el equipo wearewaiv. Se trata de un encoder afinado (finetuned_encoder) a partir del modelo base kaiko-ai/midnight, orientado a la extracción de características de imágenes histopatológicas. Con aproximadamente 1.136 millones de parámetros (1,14 B) y un tamaño de repositorio de 4,6 GB, el modelo se distribuye en formato safetensors y requiere transformers con código personalizado (custom_code) para su carga.

El modelo resuelve el problema de representar de forma compacta y semánticamente rica imágenes de tejidos (whole-slide images y parches histológicos), una tarea fundamental en pipelines de patología computacional: búsqueda por similitud, clasificación de subtipos tumorales, recuperación de casos similares y entrenamiento de clasificadores aguas abajo con menos datos etiquetados. Al derivar de midnight, hereda la arquitectura y el preentrenamiento de un encoder patológico ya establecido, y el ajuste fino lo especializa para tareas concretas de extracción de features.

Es relevante ahora porque la patología digital necesita encoders robustos y reutilizables que funcionen como backbone en sistemas de diagnóstico asistido, y porque el acceso está restringido (gated), lo que obliga a aceptar condiciones de uso antes de la descarga, un detalle crítico para equipos que evalúan su integración en producción. La licencia es "other", por lo que las condiciones exactas deben consultarse en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (finetuned_encoder) derivado de kaiko-ai/midnight; requiere custom_code |
| Parametros totales | 1.136.480.768 (aprox. 1,14 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual definido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; sin capacidades linguisticas declaradas) |
| Licencia | other (consultar condiciones en la model card) |
| Formato de pesos | safetensors |
| Pipeline | image-feature-extraction |
| Tamano del repositorio | 4,6 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

Mascaret es un encoder de visión afinado sobre kaiko-ai/midnight, un modelo base orientado a patología. La información disponible no detalla la arquitectura interna exacta (tipo de transformer visual, resolución de entrada, estrategia de parcheado ni mecanismo de atención), más allá de que se trata de un encoder de extracción de características y que requiere código personalizado para cargarse con transformers. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de alineación como RLHF o DPO, que en un encoder visual no serían el mecanismo habitual.

La innovación relevante es el propio ajuste fino sobre un backbone patológico preentrenado: en lugar de entrenar desde cero, se parte de representaciones ya adaptadas al dominio histológico y se especializan para la tarea objetivo. El repositorio referencia el paper arXiv:2607.22861, que presumiblemente documenta el método, aunque los detalles técnicos no están incluidos en la información proporcionada.

## Capacidades

- Extracción de características (embeddings) de imágenes de patología digital.
- Generación de representaciones vectoriales para búsqueda por similitud y recuperación de imágenes.
- Soporte como backbone para clasificación aguas abajo (subtipos tumorales, tejido sano frente a patológico, etc.).
- Procesamiento de parches histológicos e imágenes de tejido en pipelines de visión.
- Integración con transformers mediante código personalizado (custom_code).
- Compatibilidad declarada con endpoints (endpoints_compatible).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Búsqueda de casos similares en archivos histopatológicos: los embeddings generados permiten indexar parches y recuperar imágenes morfológicamente parecidas mediante búsqueda vectorial, útil para revisión de casos y control de calidad.
- Clasificación de subtipos tumorales: usar el encoder como extractor congelado y entrenar una cabeza de clasificación ligera sobre los embeddings, reduciendo la necesidad de grandes volúmenes de datos etiquetados.
- Detección de artefactos y control de calidad de portaobjetos: representar cada parche y detectar outliers (tejido quemado, pliegues, burbujas) mediante distancias en el espacio de embeddings.
- Sistemas de diagnóstico asistido: integrar el encoder en un pipeline que alimente a un clasificador o a un patólogo para priorizar casos sospechosos.
- Agrupamiento no supervisado de tejidos: agrupar parches por similitud para descubrir patrones morfológicos o estratificar cohortes de investigación.
- Preentrenamiento y ajuste de modelos aguas abajo: servir como inicialización para tareas de segmentación o detección en patología computacional, aprovechando el preentrenamiento en dominio.
- Recuperación aumentada en investigación traslacional: construir índices de embeddings para cruzar imágenes con metadatos clínicos y facilitar estudios retrospectivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 4,5 GB solo para pesos, más memoria para activaciones y lote; en fp16/bf16, en torno a 2,3 GB de pesos.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño, una GPU con 8-16 GB (RTX 3090, RTX 4090, A10, L4) debería ser suficiente para inferencia en precisión reducida.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que se use precisión reducida y lotes moderados.
- Opciones de despliegue: transformers con custom_code (requerido); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/mascaret | 1,14 B | no aplica | Extracción de features en patología | other (gated) | Hugging Face, acceso restringido |
| kaiko-ai/midnight | no disponible en la informacion | no aplica | Encoder patológico base | no disponible | Hugging Face |
| Otros encoders de patología (p. ej. UNI, Virchow, Prov-GigaPath) | no disponible en la informacion | no aplica | Extracción de features en patología | no disponible | no disponible |

La comparación cuantitativa con alternativas no puede realizarse con los datos proporcionados; se indica "no disponible" para los modelos comparables.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar; esto puede bloquear pipelines automatizados.
- Licencia "other": las condiciones de uso comercial no están claras en la información disponible y deben revisarse en la model card antes de usarlo en producción.
- Modelo especializado en patología: no es un modelo de propósito general; su uso fuera del dominio histológico probablemente degrade la calidad de los embeddings.
- Riesgo de sesgo de dominio: el ajuste fino sobre un dataset concreto puede no generalizar a otras tinciones, escáneres o poblaciones no representadas.
- Sin información sobre sesgos demográficos ni sobre robustez frente a artefactos de preparación.
- No se documentan límites de resolución de entrada ni de tamaño de parche.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de representaciones erróneas que propaguen errores a clasificadores aguas abajo.
- Requiere custom_code: la carga con transformers puede romperse con actualizaciones de la librería, lo que exige fijar versiones en producción.
- Sin benchmarks publicados en la información disponible: no se puede validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Paper referenciado: arXiv:2607.22861 (https://arxiv.org/abs/2607.22861)
