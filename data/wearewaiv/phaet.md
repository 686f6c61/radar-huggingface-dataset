# wearewaiv/phaet

## Resumen

Phaet es un codificador de visión finetuneado para patología computacional, desarrollado por wearewaiv a partir del modelo base owkin/phikon-v2. Está orientado a extracción de características de imagen (image-feature-extraction): transforma recortes histopatológicos en representaciones vectoriales que pueden usarse para clasificación, recuperación por similitud o como base de modelos predictivos aguas abajo. Su relevancia actual radica en que reutiliza un encoder sanitario ya preentrenado en dominios histológicos y lo especializa, reduciendo la necesidad de entrenar desde cero en un ámbito con datos escasos y costosos de anotar.

El modelo tiene aproximadamente 303 millones de parámetros según los metadatos del Hub, se distribuye en formato safetensors con código personalizado (custom_code) y requiere transformers para su carga. El repositorio ocupa 1,2 GB y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La ficha se basa únicamente en la información pública disponible del Hub y en la referencia al preprint arXiv:2607.22861; no hay datos publicados de entrenamiento, benchmarks ni requisitos de hardware específicos más allá de los derivados del tamaño del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder de visión (finetuned_encoder); detalles internos no disponibles |
| Parametros totales | 303.351.808 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual especificado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; sin idiomas declarados) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (con custom_code y transformers) |

## Arquitectura y entrenamiento

Phaet es un encoder de visión derivado mediante finetune de owkin/phikon-v2, un modelo base de la familia Phikon orientada a histopatología. La tarea declarada en el Hub es image-feature-extraction, lo que confirma que su salida son embeddings de imagen y no predicciones directas de clase. El modelo requiere código personalizado (custom_code) para su carga en transformers, lo que implica que su implementación incluye componentes propios no estándar en la librería.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset de finetune, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en encoders de visión). Tampoco hay detalle sobre innovaciones técnicas específicas más allá de la referencia al preprint arXiv:2607.22861, que no se ha podido consultar en la información proporcionada. Cualquier afirmación sobre la arquitectura interna concreta (tipo de atención, resolución de entrada o estrategia de parcheado) queda fuera de lo disponible.

## Capacidades

- Extracción de características de imágenes histopatológicas: genera embeddings vectoriales a partir de recortes de tejido.
- Base para clasificación aguas abajo: los embeddings pueden alimentar clasificadores lineales o cabezales específicos de tarea.
- Recuperación por similitud: búsqueda de imágenes o regiones morfológicamente parecidas mediante distancia entre embeddings.
- Especialización en dominio sanitario/patología por herencia del modelo base Phikon-v2.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se declaran capacidades de generación de texto, tool calling, agentes, modo de razonamiento ni procesamiento de audio.
- Capacidades multilingües: no aplica ni está declarado.

## Casos de uso

- Búsqueda de imágenes patológicas por similitud: indexar los embeddings de miles de recortes y recuperar los más cercanos a una consulta, útil para sistemas de apoyo al diagnóstico basados en casos previos.
- Clasificación de tejido con cabezales ligeros: congelar el encoder y entrenar un clasificador lineal sobre los embeddings para tareas como subtipado tumoral o detección de metástasis, aprovechando que el finetune ya adapta las representaciones al dominio.
- Construcción de features para modelos multimodales: usar los embeddings como entrada visual de un modelo que combine imagen histológica con informes clínicos o datos genómicos.
- Detección de artefactos o regiones de interés: agrupar embeddings por similitud para localizar parches anómalos o de baja calidad antes de un pipeline de análisis.
- Aprendizaje por transferencia en entornos con pocas anotaciones: al partir de un encoder especializado, se reduce el coste de entrenamiento frente a inicializar desde ImageNet o ViT genéricos.
- Pipeline de preprocesado en investigación traslacional: extraer embeddings de cohortes completas y almacenarlos para análisis exploratorio, clustering o reducción de dimensionalidad (UMAP, t-SNE).
- Integración en servicios de inferencia con endpoints compatibles de Hugging Face, siempre que se cumpla la condición de acceso restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo de pesos (303 M de parámetros), más activaciones según resolución de imagen; no hay cifras oficiales.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB de pesos, más memoria de activaciones.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño cabe en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problemas de memoria.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 4-8 GB o más, dependiendo del tamaño de lote y resolución de entrada.
- Opciones de despliegue: transformers con custom_code (requerido), endpoints compatibles de Hugging Face; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/phaet | 303 M | No disponible | Image-feature-extraction en patología | other (gated) | Hugging Face, acceso restringido |
| owkin/phikon-v2 | No disponible en esta ficha | No disponible | Encoder de patología (modelo base) | No disponible en esta ficha | Hugging Face |
| owkin/phikon (v1) | No disponible en esta ficha | No disponible | Encoder de patología | No disponible en esta ficha | Hugging Face |
| ViT genéricos (ImageNet) | Variable (p. ej. ~86 M en ViT-B/16) | No aplica | Visión general | Variable | Amplia |

No se dispone de datos de rendimiento comparativo entre Phaet y los modelos de la tabla; la comparación se limita a parametrazgo, tarea y disponibilidad según la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar el modelo; esto puede bloquear pipelines automáticos en producción.
- Licencia "other": no se detallan los términos en la información disponible; es imprescindible revisar el acuerdo de acceso antes de cualquier uso comercial o clínico.
- Modelo de visión especializado: no genera texto ni soporta conversación; no debe esperarse razonamiento, tool calling ni capacidades de agente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir clasificaciones erróneas si se usan sin validación aguas abajo.
- Sesgos: no hay información sobre la composición del dataset de finetune ni sobre posibles sesgos por tipo de tejido, tinción o centro de origen.
- No es un dispositivo médico ni está declarado como tal; cualquier uso clínico requiere validación regulatoria independiente.
- Requiere código personalizado (custom_code), lo que puede complicar la exportación a otros runtimes (ONNX, TensorRT) o entornos sin transformers.
- Idiomas y contexto: no aplica; no se declaran metadatos al respecto.
- Ausencia de benchmarks publicados: no es posible comparar objetivamente su rendimiento con alternativas sin evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Preprint referenciado: https://arxiv.org/abs/2607.22861
