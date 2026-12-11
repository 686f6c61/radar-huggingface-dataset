# Yigit-Karaman/EXEL_Classifier_XLM-R

## Resumen

EXEL_Classifier_XLM-R es un clasificador multilingüe de calidad documental orientado a la curación de datos de preentrenamiento. Lo desarrolla Yigit-Karaman como parte del proyecto de curación de datos Oğuz, y se construye finetuneando el encoder `FacebookAI/xlm-roberta-base`. Su función no es generar texto, sino puntuar documentos para decidir si se conservan, se revisan o se descartan en un pipeline de filtrado de corpus.

El modelo resuelve un problema concreto: decidir qué documentos de web abierta (inglés y turco) merecen formar parte de un dataset de preentrenamiento. Para ello añade quince cabezas de predicción sobre un encoder compartido: cinco regresores de valor educativo específicos por fuente, siete dimensiones de calidad, dos taxonomías categóricas y una medida de calidad superficial del turco. El resultado agregado es un veredicto KEEP / REVIEW / REJECT.

Es relevante porque aborda la curación de datos como un problema multi-tarea y multi-fuente, en lugar de entrenar un único clasificador binario. Con 278 millones de parámetros y un repo de 2,2 GB, es un modelo de tamaño medio pensado para ejecutarse en lote sobre corpus grandes. La model card es explícita sobre sus límites: reproduce las rúbricas de los modelos profesores con los que se entrenó, y su acuerdo con jueces independientes es notablemente menor, por lo que debe usarse como señal de ranking y filtrado, no como oráculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con 15 cabezas de predicción y attention pooling específico por tarea |
| Parametros totales | 278.083.621 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas deslizantes con solapamiento de 96 tokens; sin número máximo de ventanas por documento (longitud efectiva no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr |
| Licencia | MIT |
| Formato de pesos | safetensors, con código personalizado (`oguz_preprocess.py`, `modeling_oguz.py`) |

## Arquitectura y entrenamiento

El modelo parte del encoder `FacebookAI/xlm-roberta-base` finetuneado (checkpoint seleccionado: época 3). Los documentos largos se dividen en ventanas solapadas que se codifican con pesos compartidos y se agregan a una representación única a nivel de documento. Un attention pooling específico por tarea permite que cada cabeza pondere las ventanas de forma distinta. Se produce una predicción por documento y cabeza, nunca una por ventana. En el split de test bloqueado se midieron 52.183 ventanas para 12.434 documentos (4,20 ventanas por documento de media), con cobertura completa y sin muestreo.

El entrenamiento usa el Oguz Training Manifest v1.0.1: 250.000 documentos (125.000 en inglés y 125.000 en turco), con split 225.133 / 12.433 / 12.434 por grupo de documento. Las fuentes son FineWeb-Edu Llama-3 (100.000 en), TurkWeb-Edu V3 (49.999 tr), JQL LLM annotations (50.001 tr), FineWeb sample-10BT (25.000 en) y FineWeb-2 tur_Latn (25.000 tr). Los 50.000 documentos de web general se añadieron para reducir el sesgo de selección de fuentes educativas y no llevan etiqueta de valor educativo (esos objetivos quedan enmascarados, nunca rellenados con cero). Los profesores son Source-1 v1.0.0 para las dimensiones de calidad, `ff112/web_quality_classifier` para la calidad superficial del turco y las anotaciones originales de cada dataset para el valor educativo. La pérdida está balanceada por grupo (education_en 1.0, education_tr 1.0, source1_quality 0.5, surface_quality_tr 0.25, specialist_det...). No se menciona RLHF ni DPO; es un modelo de regresión y clasificación supervisada.

## Capacidades

- Puntuación de valor educativo por fuente: cabezas `edu.fineweb_edu_llama3` (solo inglés), `edu.turkweb_qwen` y `edu.jql_gemma`/`llama`/`mistral` (solo turco), en escala 0-5.
- Evaluación de dimensiones de calidad: `writing_quality`, `information_density`, `reasoning_depth` y `epistemic_care` (más alto es mejor); `spam_seo`, `boilerplate` y `toxicity` (más alto es peor).
- Clasificación categórica: `source1.topic` (15 clases) y `source1.format` (9 clases).
- Calidad superficial del turco: `turkish_surface_quality` (solo turco).
- Veredicto de filtrado agregado KEEP / REVIEW / REJECT por documento.
- Procesamiento de documentos largos mediante ventanas solapadas sin límite de número de ventanas.
- Multilingüe limitado a inglés y turco; el idioma se pasa como metadato por el llamador, no se detecta automáticamente.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Curación de corpus de preentrenamiento: el modelo puntúa cada documento y permite descartar los que caen por debajo de umbrales en `writing_quality`, `information_density` o `spam_seo`, reduciendo el ruido antes de entrenar un LLM propio.
- Filtrado de datos educativos en inglés: la cabeza `edu.fineweb_edu_llama3` permite seleccionar documentos con alto valor educativo dentro de un crawl de web abierta, replicando el criterio de FineWeb-Edu sin depender de un LLM profesor en línea.
- Curación de corpus turcos: las cabezas `edu.turkweb_qwen`, `edu.jql_*` y `turkish_surface_quality` permiten filtrar y ordenar documentos en turco, un idioma con menos herramientas de curación disponibles.
- Detección de spam y boilerplate: la cabeza `spam_seo` y la de `boilerplate` sirven para eliminar páginas de afiliación, plantillas de navegación y contenido repetitivo en pipelines de limpieza de datos.
- Enrutado y etiquetado de documentos: las cabezas `topic` (15 clases) y `format` (9 clases) permiten clasificar documentos por temática y formato para construir subconjuntos equilibrados de entrenamiento.
- Investigación sobre curación de datos: sirve como baseline reproducible y multi-tarea para estudiar el impacto de distintos criterios de calidad en el rendimiento de modelos entrenados sobre corpus filtrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la generalización relativa a los profesores está confirmada sobre 12.434 documentos no vistos y que el acuerdo con jueces independientes es materialmente menor en varias dimensiones, pero no se aportan cifras concretas.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 1,1 GB de pesos (278 M de parámetros), más overhead de activaciones y del preprocesador de ventanas.
- Inferencia en FP16/BF16: aproximadamente 0,6 GB de pesos.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.), así como en CPU para lotes pequeños.
- GPU recomendadas para procesar corpus grandes: A100, H100 o L4 para throughput alto en lote; RTX 4090 para experimentación.
- Despliegue: al ser un modelo multi-cabeza con código personalizado, requiere `trust_remote_code` y el preprocesador incluido (`oguz_preprocess.py`). No es compatible con `pipeline("text-classification")` estándar. Para servir en producción conviene envolverlo en un servicio propio (FastAPI, Ray Serve) o usar el `forward` directamente con lotes de ventanas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXEL_Classifier_XLM-R | 278 M | Ventanas sin límite | Curación multi-tarea (15 cabezas) | MIT | Hugging Face |
| `ff112/web_quality_classifier` | no disponible | no disponible | Calidad de web (profesor de este modelo) | no disponible | Hugging Face |
| Source-1 v1.0.0 | no disponible | no disponible | Dimensiones de calidad (profesor de este modelo) | no disponible | no disponible |
| XLM-RoBERTa base | 278 M | 512 tokens | Encoder multilingüe genérico | MIT | Hugging Face |

## Limitaciones y advertencias

- Reproduce las rúbricas de sus profesores: el acuerdo con jueces independientes es materialmente menor que el acuerdo relativo a los profesores en varias dimensiones de calidad. No debe usarse como medida absoluta de calidad.
- La cabeza `source1.toxicity` está marcada como no fiable por el propio autor.
- El campo de fiabilidad del profesor Source-1 se reasigna a `epistemic_care` y no constituye verificación de hechos.
- Las cabezas educativas no son intercambiables ni promediables: cada una usa una rúbrica y una distribución de puntuaciones distintas.
- Las cabezas específicas de turco devuelven valores para entradas en inglés que deben ignorarse; el idioma debe pasarse como metadato y no se detecta.
- Las cabezas `source1.content_type`, `contains_code` y `contains_math` están desactivadas y no entrenadas por escasez de supervisión positiva.
- Solo cubre inglés y turco; no hay soporte para otros idiomas.
- El corpus de entrenamiento (250.000 documentos) no se publica, lo que limita la reproducibilidad completa.
- El modelo no es un pipeline estándar: requiere `trust_remote_code` y ejecutar código del autor, lo que implica revisar `oguz_preprocess.py` y `modeling_oguz.py` antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los datasets de origen (FineWeb, TurkWeb-Edu, JQL) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yigit-Karaman/EXEL_Classifier_XLM-R
- Dataset de evaluación: https://huggingface.co/datasets/Yigit-Karaman/oguz-judge-benchmark
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Profesor de calidad superficial del turco: https://huggingface.co/ff112/web_quality_classifier
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
