# xk2025212006/imdb-sentiment-distilbert-onnx

## Resumen

`imdb-sentiment-distilbert-onnx` es un modelo de clasificación de sentimiento binario (positivo/negativo) obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el conjunto de datos IMDb de reseñas de películas. Lo publica el usuario xk2025212006 en Hugging Face y está pensado específicamente para inferencia en el navegador mediante Transformers.js, lo que explica su exportación a formato ONNX en precisión fp32.

El modelo resuelve una tarea muy acotada: clasificar texto en inglés como `NEGATIVE` (etiqueta 0) o `POSITIVE` (etiqueta 1). Su relevancia práctica radica en que ocupa apenas 0,3 GB en el repositorio y puede ejecutarse del lado del cliente sin backend, lo que lo hace útil para demostraciones, prototipos y aplicaciones web ligeras de análisis de opiniones.

Se trata de un modelo pequeño (DistilBERT, 66 millones de parámetros), sin datos publicados sobre longitud de contexto efectiva, idiomas soportados ni resultados de benchmarks en la información disponible. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parámetros totales | 66 millones (aproximado, correspondiente a `distilbert-base-uncased`; no indicado explícitamente en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp32 (único formato ONNX publicado) |
| Idiomas soportados | No disponible (el autor indica entrada en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), librería transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base, y se ha ajustado (fine-tuning) para clasificación de secuencias con dos etiquetas. La model card indica que el ajuste se realizó sobre el dataset IMDb de reseñas de películas con una partición de 9.000 ejemplos de entrenamiento, 1.000 de validación y 2.000 de prueba.

No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se mencionan innovaciones técnicas adicionales más allá de la exportación a ONNX para ejecución en navegador con Transformers.js.

## Capacidades

- Clasificación de sentimiento binaria en texto en inglés (`NEGATIVE` / `POSITIVE`).
- Inferencia en el navegador del cliente mediante Transformers.js y ONNX Runtime Web.
- Procesamiento de reseñas de películas, dominio para el que fue ajustado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multimodales (visión, audio) ni multilingües.

## Casos de uso

- Análisis de opiniones en aplicaciones web sin backend: el modelo puede cargarse en el navegador con Transformers.js y clasificar reseñas o comentarios de usuarios localmente, evitando enviar texto a un servidor.
- Moderación ligera de comentarios: filtrar rápidamente reseñas negativas o positivas en foros y secciones de opinión de películas para priorizar revisiones humanas.
- Prototipado de pipelines de NLP: servir como línea base rápida para validar una arquitectura de clasificación de sentimiento antes de escalar a modelos mayores.
- Enriquecimiento de datasets: etiquetar automáticamente grandes volúmenes de reseñas en inglés para construir conjuntos de entrenamiento o análisis exploratorios.
- Demostraciones educativas: ilustrar el flujo completo de fine-tuning de DistilBERT y exportación a ONNX en cursos y tutoriales de NLP.
- Análisis de encuestas o feedback textual en inglés: clasificar respuestas abiertas de usuarios en positivas y negativas para generar métricas agregadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo DistilBERT de 66 millones de parámetros; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU y en el navegador del cliente.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime (CPU/GPU), y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `imdb-sentiment-distilbert-onnx` | ~66 M | No disponible | Clasificación de sentimiento binaria (inglés) | Apache 2.0 | Hugging Face, formato ONNX |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | No disponible | Clasificación de sentimiento binaria (inglés) | Apache 2.0 | Hugging Face, safetensors/PyTorch |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M | No disponible | Clasificación de sentimiento (3 clases, inglés) | No disponible | Hugging Face |
| `nlptown/bert-base-multilingual-uncased-sentiment` | ~110 M | No disponible | Clasificación de sentimiento multilingüe (1-5 estrellas) | No disponible | Hugging Face |

La principal diferencia del modelo analizado frente a alternativas es su empaquetado en ONNX para Transformers.js, orientado a inferencia en navegador. Los modelos comparables no se han evaluado con los mismos datos en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: ajustado sobre reseñas de películas en inglés; su rendimiento fuera de ese dominio (por ejemplo, opiniones de productos o textos técnicos) no está documentado.
- Idioma: la model card indica entrada en inglés; no se declara soporte multilingüe.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o con negaciones complejas.
- Sesgos: no se documentan análisis de sesgo; al derivar de `distilbert-base-uncased` y de IMDb, puede heredar sesgos del corpus original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no proporciona garantías ni documentación sobre evaluación en producción.
- No se publican métricas de precisión, recall ni F1 sobre el conjunto de prueba, por lo que no es posible validar su calidad objetivamente.
- El repositorio tiene muy pocas descargas (22) y ningún like, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xk2025212006/imdb-sentiment-distilbert-onnx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
