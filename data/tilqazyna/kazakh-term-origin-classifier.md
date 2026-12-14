# TilQazyna/kazakh-term-origin-classifier

## Resumen

El kazakh-term-origin-classifier es un modelo de clasificación de texto desarrollado por TilQazyna que determina el origen etimológico de términos en kazajo. Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-base, un transformer encoder multilingüe derivado de ModernBERT, adaptado específicamente para la tarea de clasificar si un término kazajo es de origen nativo, ruso, árabe, persa u otras procedencias. El modelo cuenta con aproximadamente 307,5 millones de parámetros y está entrenado sobre el dataset TilQazyna/kazakh-term-origin.

La relevancia de este modelo radica en su especialización: el kazajo, como muchas lenguas túrquicas de Asia Central, ha incorporado préstamos de diversas fuentes a lo largo de su historia (árabe y persa por influencia islámica, ruso por la etapa soviética, y más recientemente anglicismos). Un clasificador automático de origen etimológico facilita tareas de normalización terminológica, documentación lingüística y desarrollo de recursos para el procesamiento del kazajo, un idioma con cobertura limitada en herramientas NLP.

El modelo se distribuye bajo licencia Apache 2.0, está pensado exclusivamente para kazajo (código de idioma `kk`) y se publica con acceso restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de su descarga. Su pipeline es text-classification y es compatible con Text Embeddings Inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.533.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (kk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder basado en la arquitectura ModernBERT adaptado al multilingüismo por el grupo JHU CLSP. ModernBERT introduce mejoras sobre el transformer encoder clásico, como rotatory positional embeddings (RoPE), atención con ventana local combinada con capas de atención global, y un preentrenamiento más eficiente. Sobre esta base, TilQazyna ha realizado un fine-tuning supervisado para una tarea de clasificación multiclase de origen etimológico de términos kazajos.

El entrenamiento utiliza el dataset TilQazyna/kazakh-term-origin, aunque no se dispone de información pública sobre el número de tokens, la composición exacta del corpus, el balance de clases ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas de clasificación). Tampoco se documentan innovaciones técnicas adicionales más allá del propio fine-tuning sobre mmBERT.

## Capacidades

- Clasificación de texto: asigna a un término kazajo una etiqueta de origen etimológico (nativo, ruso, árabe, persa u otras categorías definidas en el dataset).
- Procesamiento de kazajo: entrenado y evaluado específicamente para este idioma, con vocabulario y tokenización adaptados vía mmBERT.
- Clasificación de secuencias cortas: adecuado para términos, palabras o sintagmas más que para documentos largos.
- Integración en pipelines: compatible con la librería transformers, Text Embeddings Inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente discriminativo.
- Capacidades multilingües: limitadas al kazajo según la model card; no se declara soporte para otros idiomas.
- Sin capacidades de visión, audio ni modo thinking.

## Casos de uso

- Normalización terminológica en traducción: clasificar automáticamente términos kazajos por origen para decidir estrategias de traducción o transliteración (por ejemplo, tratar de forma distinta préstamos rusos frente a arabismos).
- Construcción de glosarios técnicos: procesar corpus de terminología kazaja y etiquetar cada entrada por procedencia etimológica, facilitando la creación de diccionarios especializados.
- Documentación lingüística y lexicografía: apoyar a lingüistas en el análisis del sustrato léxico del kazajo, cuantificando la proporción de préstamos por fuente histórica.
- Filtrado y limpieza de corpus: en pipelines de curación de datos para entrenar otros modelos en kazajo, identificar y separar términos según su origen para análisis de sesgo o cobertura léxica.
- Enseñanza de kazajo como lengua extranjera: generar materiales didácticos que expliquen el origen de vocabulario, útil para estudiantes que ya conocen ruso o lenguas túrquicas.
- Investigación en contacto de lenguas: analizar grandes colecciones de textos kazajos para estudiar la evolución histórica de los préstamos y su distribución por dominio.
- Preprocesamiento en sistemas de corrección ortográfica o lematización: usar la etiqueta de origen como característica auxiliar en herramientas de normalización del kazajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en precisión completa (fp32) para los 307,5 M de parámetros; alrededor de 0,6 GB en fp16 y 0,3-0,4 GB en cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4, L4, RTX 3060 o superiores ofrecen holgura. Para lotes grandes, A10G o A100 mejoran el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia de baja latencia en secuencias cortas.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (TEI), endpoints de Hugging Face; también es posible exportarlo a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 307 M de parámetros sobre secuencias cortas, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TilQazyna/kazakh-term-origin-classifier | 307,5 M | no disponible | Clasificación de origen etimológico | kk | Apache 2.0 | Gated en HF |
| jhu-clsp/mmBERT-base (modelo base) | ~307 M | no disponible | Encoder multilingüe general | Multilingüe | no disponible | Público en HF |
| BERT-base multilingüe | 178 M | 512 tokens | Encoder multilingüe general | 104 idiomas | Apache 2.0 | Público en HF |

No se conocen clasificadores públicos especializados en origen etimológico del kazajo con los que comparar directamente; la comparativa se limita al modelo base y a encoders multilingües genéricos.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo, lo que puede complicar la automatización en CI/CD.
- Alcance lingüístico estrecho: solo soporta kazajo; su uso con otros idiomas túrquicos o con texto mixto kazajo-ruso no está validado.
- Tarea discriminativa: no genera texto ni razona; no debe emplearse para aplicaciones generativas.
- Riesgo de error en términos ambiguos: los préstamos con etimología discutida o dobletes pueden clasificarse de forma inconsistente; no se documenta la precisión por clase.
- Sesgos del dataset: al entrenarse sobre TilQazyna/kazakh-term-origin, puede heredar desequilibrios de clase o sesgos de anotación no documentados públicamente.
- Sin datos de evaluación publicados: no hay benchmarks que permitan estimar la fiabilidad en producción; se recomienda validar sobre un conjunto propio antes de desplegarlo.
- Longitud de contexto desconocida: al estar orientado a términos, no se garantiza un comportamiento correcto con secuencias largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales impuestas por el acceso gated en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TilQazyna/kazakh-term-origin-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/TilQazyna/kazakh-term-origin
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
