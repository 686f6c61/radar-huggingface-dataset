# wearewaiv/phaet

## Resumen

Phaet es un encoder de visión especializado en patología digital, desarrollado por wearewaiv como un ajuste fino (fine-tuning) del modelo base owkin/phikon-v2. Está diseñado para la extracción de características de imágenes histopatológicas, una tarea fundamental en pipelines de análisis computacional de tejidos y diagnóstico asistido por IA. El modelo cuenta con aproximadamente 303 millones de parámetros y se distribuye en formato safetensors con código personalizado, lo que indica que su arquitectura y tokenizador requieren configuración específica más allá del pipeline estándar de transformers.

Con 103 descargas y 2 likes en el Hub, Phaet es un modelo de nicho orientado a investigadores y equipos de patología computacional que necesitan representaciones vectoriales de alta calidad para tareas descendentes como clasificación de tejidos, detección de tumores o recuperación de imágenes similares. Su relevancia radica en que hereda el preentrenamiento de Phikon-v2 —un encoder entrenado sobre grandes volúmenes de imágenes de patología— y lo especializa mediante ajuste fino supervisado, aunque los detalles concretos del dataset de ajuste no están disponibles en la información proporcionada.

El acceso al modelo está restringido (gated) en Hugging Face, lo que implica que los usuarios deben aceptar las condiciones de uso antes de descargar los pesos. La licencia es de tipo "other", lo que obliga a revisar los términos específicos del repositorio antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de visión basado en transformer (fine-tuning de owkin/phikon-v2) |
| Parámetros totales | 303.351.808 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual definido) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Phaet se construye sobre owkin/phikon-v2, un encoder de visión para patología desarrollado por Owkin. El ajuste fino se realiza con el framework transformers y requiere código personalizado (tag `custom_code`), lo que sugiere que la arquitectura incluye componentes específicos no cubiertos por la implementación estándar. El pipeline declarado es `image-feature-extraction`, lo que confirma que el modelo está optimizado para producir embeddings de imágenes histopatológicas en lugar de generar texto o clasificaciones directas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se emplearon técnicas como RLHF o DPO (poco habituales en modelos de visión). Tampoco se especifican innovaciones técnicas adicionales más allá de las heredadas del modelo base. El tag `finetuned_encoder` indica que se trata de un encoder ajustado, probablemente con objetivos de aprendizaje contrastivo o supervisado para tareas de patología.

## Capacidades

- Extracción de características (embeddings) de imágenes histopatológicas para tareas descendentes.
- Generación de representaciones vectoriales aptas para clasificación, recuperación y agrupamiento de tejidos.
- Integración en pipelines de transformers con código personalizado.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, razonamiento lingüístico, tool calling ni agentes.
- No dispone de capacidades multilingües ni de visión general fuera del dominio de patología.
- No se ha documentado soporte para modos de pensamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Clasificación de tejidos en investigación oncológica: el modelo genera embeddings de parches histopatológicos que pueden alimentar un clasificador lineal o una red neuronal para distinguir tejido tumoral de tejido sano, aprovechando el preentrenamiento de Phikon-v2 en grandes volúmenes de imágenes de patología.
- Recuperación de imágenes similares (image retrieval): los vectores producidos permiten construir índices vectoriales para buscar casos histológicamente similares en bases de datos de biobancos, útil en estudios de casos raros.
- Control de calidad en digitalización de portaobjetos: los embeddings pueden detectar parches con artefactos, desenfoque o tinción deficiente comparando su representación con la de parches de referencia.
- Segmentación asistida por características: los embeddings por parche se pueden combinar con cabezales de segmentación para delimitar regiones de interés en imágenes de tejido completo (WSI).
- Análisis de biomarcadores morfológicos: el modelo puede servir como extractor de características para predecir la expresión de biomarcadores a partir de morfología tisular, integrado en pipelines de pathomics.
- Agrupamiento no supervisado de fenotipos tisulares: los embeddings permiten aplicar clustering (por ejemplo, k-means o UMAP) para descubrir subtipos morfológicos en cohortes de pacientes sin etiquetas previas.
- Preprocesamiento para modelos de visión-lenguaje en patología: los vectores de Phaet pueden actuar como entrada visual para modelos que generan informes descriptivos, separando la extracción de características de la generación textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (303 M de parámetros × 4 bytes), más memoria para activaciones y el pipeline de imagen; se recomienda al menos 4 GB de VRAM para procesar lotes pequeños de parches.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB para pesos, con margen adicional para activaciones; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM, como RTX 3060, RTX 4070 o RTX 4090; para procesamiento por lotes de imágenes de tejido completo se recomienda A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el tag `custom_code`); no se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un encoder de visión y no un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phaet (wearewaiv) | 303 M | No disponible | No disponible | Other (gated) | Hugging Face, acceso restringido |
| Phikon-v2 (Owkin) | No disponible en la información | No disponible | No disponible | No disponible en la información | Hugging Face (modelo base) |
| Otros encoders de patología (p. ej., UNI, Virchow) | No disponible en la información | No disponible | No disponible | No disponible en la información | No disponible en la información |

La comparativa se limita al modelo base Phikon-v2, del que Phaet es un fine-tuning. No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de patología, puede heredar sesgos de los datasets de entrenamiento de Phikon-v2 (por ejemplo, sesgos de tinción, escáner o población).
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir representaciones poco fiables en dominios fuera de la patología o con imágenes de baja calidad.
- Limitaciones de contexto o idioma: el modelo no procesa texto; no tiene capacidades lingüísticas ni contexto textual.
- Restricciones de licencia: licencia "other" con acceso restringido (gated); es obligatorio aceptar las condiciones en Hugging Face y revisar los términos antes de cualquier uso comercial o clínico.
- Caveats para producción: requiere `trust_remote_code=True` por el código personalizado, lo que implica revisar el código antes de ejecutarlo; no se ha documentado validación clínica ni rendimiento en tareas específicas; el número de descargas (103) sugiere una validación comunitaria limitada.
- El modelo no debe utilizarse como herramienta de diagnóstico clínico sin validación regulatoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Paper referenciado (arXiv:2607.22861): https://arxiv.org/abs/2607.22861
