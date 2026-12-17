# schukka271/bge-base-primary-1ep

## Resumen

bge-base-primary-1ep es un modelo de embeddings densos derivado de BAAI/bge-base-en-v1.5, afinado por schukka271 (proyecto COMS 4705, autores Julianna Lamm, Saumil Harsha Chukka y Keyvan Azami Gharehtapeh) para una tarea muy concreta: recuperar dispositivos predicado (predicate devices) en solicitudes 510(k) de la FDA. Dado el resumen de un nuevo dispositivo (nombre, indicaciones de uso y descripción), el modelo ordena resúmenes 510(k) anteriores que podrían citarse como predicados.

Se trata de un encoder BERT base con 109.482.240 parámetros y una ventana de 512 tokens, entrenado con sentence-transformers mediante Multiple Negatives Ranking Loss (MNRL) con negativos in-batch, usando únicamente pares de predicado primario durante 1 época. El modelo es relevante como ejemplo de ajuste fino verticalizado de un embedder generalista para un dominio regulado (dispositivos médicos, documentación 510(k)) y se distribuye con licencia MIT en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer), fine-tune de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-base-en-v1.5, un encoder BERT base de 109 millones de parámetros orientado a recuperación de información. El ajuste fino emplea la librería sentence-transformers con pérdida MNRL (Multiple Negatives Ranking Loss) y negativos in-batch únicamente, sin minado explícito de negativos duros. Los pares de entrenamiento son (dispositivo sujeto, predicado citado) extraídos de resúmenes 510(k) públicos autorizados entre 2010 y 2023; la selección de modelo se hizo sobre datos de 2024 (dev) y el conjunto de test corresponde a 2025-26.

El entrenamiento se realizó con secuencias de hasta 512 tokens, usando solo pares de predicado primario y durante 1 época, siendo el primer experimento del proyecto. El repositorio del proyecto incluye el código de carga y codificación exacta (`fdasearch/emb_designs/embed.py`), que lee `design.json` y `train_config.json` cuando están presentes.

## Capacidades

- Generación de embeddings densos de texto en inglés para tareas de recuperación (retrieval) y similitud semántica.
- Ranking de resúmenes 510(k) candidatos como dispositivos predicado dado el resumen de un nuevo dispositivo.
- Extracción de características (pipeline `feature-extraction`) compatible con text-embeddings-inference y endpoints.
- Codificación de textos de hasta 512 tokens.
- Uso como encoder en pipelines de búsqueda semántica y RAG sobre documentación regulatoria en inglés.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Búsqueda de dispositivos predicado en preparación de solicitudes 510(k): dado el resumen de un nuevo dispositivo, el modelo ordena por similitud resúmenes 510(k) anteriores para identificar predicados plausibles que citar, reduciendo la búsqueda manual en el registro público de la FDA.
- Sistemas de recuperación semántica sobre el corpus 510(k): indexar resúmenes históricos con este embedder y consultar por descripción de dispositivo para localizar antecedentes regulatorios.
- RAG sobre documentación regulatoria de dispositivos médicos: usar los embeddings como primer paso de recuperación en un pipeline que alimente a un LLM con resúmenes 510(k) relevantes.
- Análisis de similitud entre dispositivos: calcular la distancia coseno entre embeddings de resúmenes para agrupar o comparar dispositivos por indicaciones de uso y descripción.
- Priorización de revisión documental: en un flujo interno de cumplimiento, ordenar candidatos a predicado antes de la revisión humana, acotando el número de documentos a inspeccionar.
- Evaluación comparativa de embedders en dominio médico-regulatorio: servir como referencia afinada frente a bge-base-en-v1.5 sin ajustar para medir la ganancia del fine-tune en recuperación de predicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados aparecen en las Tablas 1-2 del informe del proyecto (`docs/paper/final/report.pdf` en el repositorio), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 para los 109,5 M de parámetros (unos 0,22 GB en fp16). El repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere GPU de centro de datos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`), y cualquier runtime compatible con modelos BERT/safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bge-base-primary-1ep | 109,5 M | 512 | MIT | Hugging Face | Fine-tune de bge-base-en-v1.5 para recuperación de predicados 510(k) |
| BAAI/bge-base-en-v1.5 | 109,5 M | 512 | MIT | Hugging Face | Modelo base generalista de recuperación en inglés |
| BAAI/bge-small-en-v1.5 | no disponible en la informacion | no disponible | MIT | Hugging Face | Variante small de la familia bge; no confirmada en la informacion proporcionada |

La comparativa se limita al modelo base declarado; no se dispone de datos de rendimiento del fine-tune frente a alternativas.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés y sobre un dominio muy específico (resúmenes 510(k) de la FDA); su rendimiento fuera de ese dominio no está caracterizado.
- Ventana de contexto limitada a 512 tokens, lo que puede truncar resúmenes 510(k) extensos.
- Entrenamiento de solo 1 época con negativos in-batch únicamente; no se ha comparado con estrategias de minado de negativos duros.
- Riesgo de sesgo derivado de la distribución del corpus 510(k) público de 2010-2023 (tipos de dispositivo, fabricantes y áreas terapéuticas sobrerrepresentadas).
- Riesgo de falsos positivos en el ranking de predicados: el modelo devuelve candidatos ordenados, no una decisión regulatoria; requiere validación humana.
- Licencia MIT del modelo base y del fine-tune, sin restricciones comerciales conocidas; no obstante, el uso de datos 510(k) públicos debe verificarse según las condiciones de la FDA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible justificar su elección frente al modelo base sin consultar el informe del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schukka271/bge-base-primary-1ep
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio del proyecto: https://github.com/schukka28/predicate-data-pipeline
- Informe del proyecto: `docs/paper/final/report.pdf` (dentro del repositorio)
- Archivos del modelo sin pesos: `models/bge-base-primary-1ep/` (dentro del repositorio)
