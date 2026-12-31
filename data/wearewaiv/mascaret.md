# wearewaiv/mascaret

## Resumen

Mascaret es un modelo de visión por computador especializado en patología digital, desarrollado por wearewaiv como un ajuste fino (finetune) del encoder kaiko-ai/midnight. Se distribuye en Hugging Face como un modelo de extracción de características de imagen (pipeline `image-feature-extraction`), pensado para convertir recortes de tejido histológico en representaciones vectoriales útiles para tareas posteriores como clasificación, búsqueda por similitud o entrenamiento de clasificadores de bajo coste.

El modelo cuenta con aproximadamente 1.136 millones de parámetros en sus pesos completos y un repositorio de 4,6 GB en formato safetensors, lo que lo sitúa en la categoría de encoders de visión de tamaño medio-grande. Su relevancia radica en que reutiliza un backbone especializado en imagen médica (midnight) y lo adapta al dominio concreto de patología, un nicho donde los modelos genéricos de visión rinden peor por la naturaleza de las imágenes (texturas, tinciones, escala microscópica) y donde la licencia y el acceso restringido condicionan su uso en producción.

La ficha se apoya únicamente en la información pública disponible en el Hub; no se han encontrado detalles sobre el dataset de ajuste, hiperparámetros ni métricas de evaluación, que se indican como no disponibles a lo largo del documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de visión (custom_code), ajustado desde kaiko-ai/midnight |
| Parametros totales | 1.136.480.768 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, sin contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas declaradas) |
| Licencia | other (acceso restringido/gated en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es un encoder de visión con código personalizado (`custom_code`), derivado mediante ajuste fino de kaiko-ai/midnight, un modelo base orientado a imagen médica. El pipeline específico es `image-feature-extraction`, lo que confirma que la salida principal son embeddings de imagen y no predicciones etiquetadas. No se dispone de información pública sobre el número de capas, dimensión de los embeddings, resolución de entrada o tamaño de parche.

Tampoco se han publicado detalles sobre el proceso de entrenamiento: volumen de imágenes de patología utilizadas, composición del dataset, técnicas de aumento de datos, número de épocas, funciones de pérdida ni si hubo fases de ajuste supervisado o auto-supervisado. La única referencia proporcionada es el identificador arXiv:2607.22861, que apunta a un artículo asociado, pero su contenido no está incluido en la información disponible para esta ficha.

## Capacidades

- Extracción de características (embeddings) de imágenes de patología para uso downstream.
- Generación de representaciones vectoriales aptas para clasificación, clustering y búsqueda por similitud.
- Integración con la librería `transformers` mediante carga estándar y ejecución del pipeline `image-feature-extraction`.
- Compatible con `endpoints_compatible` en Hugging Face, lo que permite invocación mediante la API de Inference Endpoints.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No se declaran capacidades de visión generativa, audio o thinking mode; el modelo es exclusivamente un encoder de imagen.

## Casos de uso

- Búsqueda por similitud en repositorios de histología: el modelo transforma cada imagen en un vector de alta dimensión que puede indexarse en una base vectorial (por ejemplo, FAISS o Milvus) para recuperar imágenes morfológicamente parecidas a partir de una consulta del patólogo.
- Clasificación de tejidos y patrones: a partir de los embeddings extraídos se puede entrenar un clasificador ligero (regresión logística, MLP, por ejemplo) que distinga tejido tumoral de tejido sano o identifique patrones histológicos concretos, reduciendo el número de anotaciones necesarias.
- Preprocesado para modelos de visión-lenguaje en patología: los embeddings de Mascaret pueden actuar como encoders de imagen en pipelines multimodales, alimentando modelos de VLM con representaciones específicas del dominio antes de realizar la fase de razonamiento textual.
- Detección de casos atípicos: usando distancia entre embeddings sobre cohortes anonimizadas, se pueden señalar imágenes que se alejan del cluster esperado, útil para control de calidad en laboratorios de anatomía patológica.
- Agrupamiento no supervisado de cohortes: clustering sobre los embeddings para descubrir subtipos morfológicos sin etiquetas previas, como paso exploratorio en estudios de investigación.
- Sistemas de cribado asistido: alimentar un clasificador aguas abajo que señale recortes candidatos a revisión humana, con la ventaja de que el humano valida los casos dudosos y el modelo reduce el tiempo de triaje.
- Extracción masiva de características para entrenamiento de modelos propios: usar el encoder como extractor congelado (feature extractor) y reutilizar sus embeddings en modelos propios que no requieran acceso al backbone completo.
- Integración vía Inference Endpoints: desplegar el modelo en un endpoint gestionado de Hugging Face para consultas remotas de embeddings desde aplicaciones de investigación o clínicas, con la ventaja de que el acceso restringido se gestiona desde la propia infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.136 millones de parámetros en fp16, los pesos ocupan aproximadamente 2,3 GB; el pico real depende del tamaño de la imagen de entrada y del tamaño de lote. Con cuantización a 8 bits se reduciría a unos 1,15 GB de pesos; con 4 bits, a unos 0,6 GB, pero no se han publicado cuantizaciones oficiales del modelo.
- GPU recomendadas: por tamaño, el modelo cabe en GPUs profesionales y consumer de gama alta. Una NVIDIA RTX 4090, A100 40 GB, H100 80 GB o L40S pueden alojarlo con holgura en fp16. Una RTX 3090 o 4080 de 16-24 GB también resultaría suficiente para inferencia con lotes pequeños.
- GPU consumer: el modelo cabe en consumer GPU con 16 GB o más en fp16; con 8 GB sería necesario recurrir a cuantización, opción no publicada por el autor.
- Opciones de despliegue: el modelo está etiquetado como compatible con `transformers` y con Inference Endpoints de Hugging Face. No hay evidencia de soporte oficial en vLLM, llama.cpp, Ollama ni TGI, dado que se trata de un encoder de visión con código personalizado.
- Latencia y throughput: no disponibles. El rendimiento dependerá del tamaño de la imagen de entrada, del lote y de la GPU; no se han publicado mediciones por el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| wearewaiv/mascaret | Encoder de visión, finetune de kaiko-ai/midnight | 1.136 M | No disponible | other | Gated (restringido) |
| kaiko-ai/midnight (modelo base) | Encoder de visión para imagen médica | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion |
| Encoders de imagen genéricos tipo SigLIP/ViT | Encoder de visión genérico | Depende del modelo | No disponible | Según modelo | Abiertos en general |

Mascaret es un ajuste fino de kaiko-ai/midnight, por lo que su comparación más directa es con su propio modelo base: Mascaret está adaptado al dominio de patología mientras que midnight es el modelo pionero sobre el que se construye. Frente a encoders genéricos (SigLIP, ViT estándar), la ventaja esperada está en la representación de texturas histológicas, aunque no se han publicado comparaciones cuantitativas que lo confirmen en la información disponible.

## Limitaciones y advertencias

- Licencia `other` y acceso restringido (gated): es necesario aceptar las condiciones del autor en Hugging Face antes de descargar el modelo, y los términos de uso comercial deben revisarse en el acuerdo de licencia, no se recogen en la información disponible.
- No se han publicado datos sobre sesgos: el modelo se entrenó con imágenes médicas y puede reflejar los sesgos y la distribución de las fuentes del dataset de entrenamiento (hospital, colorantes, dispositivos de captura, población).
- Riesgo de alucinación: al ser un encoder de visión, no genera texto, por lo que no hay alucinación en el sentido de texto inventado; sin embargo, puede producir embeddings poco representativos en dominios alejados del de entrenamiento, lo que redundaría en falsos positivos o falsos negativos en la tarea aguas abajo.
- Limitaciones de dominio: no hay información sobre los tejidos, tinciones o resoluciones para los que el modelo es válido; se recomienda validar en el dominio específico de cada despliegue.
- No hay contexto de texto ni capacidades lingüísticas, por lo que no debe utilizarse como modelo multimodal completo.
- Uso en entorno clínico: el modelo no está declarado como dispositivo médico ni se han publicado estudios de validación clínica en la información disponible; su uso debe considerarse como herramienta de investigación o apoyo, no como diagnóstico autónomo.
- Advertencia de producción: la falta de cuantizaciones oficiales, de benchmarks y de soporte en motores de inferencia comunes implica trabajo adicional de integración y validación antes de llevarlo a un entorno productivo.
- La referencia arXiv:2607.22861 no está analizada en esta ficha porque su contenido no forma parte de la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/mascaret
- Modelo base: https://huggingface.co/kaiko-ai/midnight
- Artículo arXiv asociado: https://arxiv.org/abs/2607.22861
- Autor: https://huggingface.co/wearewaiv
