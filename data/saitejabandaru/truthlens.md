# saitejabandaru/truthlens

## Resumen

TruthLens es un modelo de clasificación de texto en inglés especializado en la detección de noticias falsas (fake news). Lo desarrolla Sai Teja Bandaru y se publicó originalmente en Kaggle, con un espejo en Hugging Face bajo el identificador `saitejabandaru/truthlens`. Se basa en la arquitectura DeBERTa-v3 de Microsoft y está afinado para una tarea de clasificación binaria: determinar si un artículo de noticias es real o falso.

El modelo cuenta con 141,9 millones de parámetros y se distribuye en formato PyTorch (`safetensors`) y ONNX, lo que facilita tanto la inferencia en GPU como el despliegue optimizado en CPU. Su relevancia radica en que ofrece un clasificador ligero y de licencia MIT para tareas de verificación de contenido, con una ventana de contexto típica de DeBERTa-v3 (512 tokens) y soporte únicamente para inglés.

La model card indica que fue entrenado sobre el conjunto `clmentbisaillon/fake-and-real-news-dataset` de Kaggle, con preprocesado que elimina URL, etiquetas de editor y espacios en exceso. No se publican cifras concretas de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (encoder transformer con atención desacoplada) |
| Parametros totales | 141.896.450 (141,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor típico de DeBERTa-v3; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (se ofrece ONNX y safetensors; no se listan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (PyTorch) y ONNX (`model.onnx`, `model.onnx.data`) |

## Arquitectura y entrenamiento

TruthLens emplea DeBERTa-v3 como encoder y añade una cabeza de clasificación de secuencias para dos clases (`LABEL_0`: noticia real, `LABEL_1`: noticia falsa). La model card menciona dos referencias de tamaño algo inconsistentes: en la sección de características indica `microsoft/deberta-v3-small`, mientras que en los metadatos del Hub el modelo base declarado es `microsoft/deberta-v3-base`. El recuento de parámetros (141,9 M) es coherente con DeBERTa-v3-base, por lo que la referencia a "small" en la model card parece un error de redacción.

El entrenamiento se realizó sobre un subconjunto filtrado del dataset de Kaggle `fake-and-real-news-dataset`, que agrupa decenas de miles de artículos reales y falsos de diversas fuentes web. El preprocesado incluyó minúsculas, eliminación de URL de editores y de espacios excesivos, con el objetivo de que el modelo aprenda señal semántica y no artefactos de formato. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un clasificador de este tipo). Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura DeBERTa-v3.

## Capacidades

- Clasificación binaria de texto en inglés: real vs. falso.
- Entrada de texto libre (titulares y cuerpos de noticias), tokenizada con `DebertaV2TokenizerFast`.
- Salida de logits para dos clases, convertibles a probabilidades mediante softmax.
- Inferencia en PyTorch y en ONNX (optimizada para CPU).
- Reentrenamiento completo (fine-tuning) sobre datasets propios, con learning rates recomendados de 2e-5 a 5e-5.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Moderación de contenido en plataformas informativas: el modelo puede puntuar titulares y cuerpos de noticias para marcar posibles bulos antes de su publicación, aprovechando su clasificación binaria y su bajo coste de inferencia.
- Verificación asistida en redacciones: integrado en un pipeline previo a revisión humana, permite priorizar qué artículos requieren comprobación editorial.
- Análisis de corpus históricos: clasificar grandes volúmenes de artículos de Kaggle o de archivos de prensa para estudios sobre desinformación, dado su formato ONNX apto para procesamiento por lotes en CPU.
- Filtrado en agregadores de noticias: descartar o etiquetar fuentes sospechosas en un feed antes de mostrarlas al usuario final.
- Investigación académica en ética de la IA y NLP: servir como línea base reproducible (licencia MIT, DOI de Kaggle) para comparar técnicas de detección de desinformación.
- Sistemas de alerta temprana en redes sociales: clasificar publicaciones textuales extraídas de redes para detectar narrativas falsas durante eventos políticos o crisis.
- Componente de un ensemble: combinarse con clasificadores basados en recuperación o con modelos generativos para reducir falsos positivos en verificaciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma que el modelo alcanzó "accuracy y F1 altamente competitivos" en un conjunto de test reservado, sin cifras concretas ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB de pesos más overhead de activaciones; en FP16/BF16 se reduce a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4060, etc.) y también en CPU mediante el grafo ONNX incluido.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` está presente en el Hub), y servidores compatibles con la API de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (141,9 M) y la tarea de clasificación, se espera inferencia de decenas de milisegundos por muestra en GPU y de cientos de milisegundos en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TruthLens (este modelo) | 141,9 M | 512 tokens (típico DeBERTa-v3) | Clasificación fake/real en inglés | MIT | Hugging Face y Kaggle |
| `microsoft/deberta-v3-base` | ~184 M | 512 tokens | Modelo base de propósito general | MIT | Hugging Face |
| `microsoft/deberta-v3-small` | ~44 M | 512 tokens | Modelo base de propósito general | MIT | Hugging Face |
| Clasificadores RoBERTa-base afinados para fake news | ~125 M | 512 tokens | Clasificación fake/real | Variable según autor | Hugging Face (múltiples variantes) |

La comparación se basa en el tamaño y la tarea declarada; no hay datos de benchmarks públicos que permitan comparar rendimiento entre estas opciones. TruthLens se distingue por incluir pesos ONNX listos para producción y una licencia MIT explícita, mientras que muchas alternativas afinadas para detección de bulos carecen de documentación reproducible o de DOI asociado.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó sobre un dataset concreto de Kaggle, por lo que el modelo puede heredar sesgos de ese corpus (predominio de cierto tipo de fuentes, temática política concreta, estilo periodístico de una época).
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos y falsos negativos; no debe usarse como única fuente de decisión en moderación o verificación.
- Limitaciones de contexto e idioma: solo inglés y ventana de 512 tokens; artículos más largos se truncan y pierden información.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar la licencia del dataset subyacente (`fake-and-real-news-dataset`) por si impone condiciones adicionales.
- Caveat de producción: la model card contiene una inconsistencia sobre el modelo base (`deberta-v3-small` frente a `deberta-v3-base`), y no se publican métricas cuantitativas de evaluación; antes de desplegar en producción conviene validar el modelo sobre un conjunto de test propio y representativo.
- El modelo se publicó originalmente en Kaggle y se espejó en Hugging Face; el identificador de ejemplo en la model card apunta a Kaggle (`saitejabandaruin/truthlens/pytorch/1`), no al repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/truthlens
- Kaggle Models (publicación original): https://www.kaggle.com/models/saitejabandaruin/truthlens
- DOI de Kaggle: https://doi.org/10.34740/kaggle/m/741176
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset de entrenamiento: https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset
