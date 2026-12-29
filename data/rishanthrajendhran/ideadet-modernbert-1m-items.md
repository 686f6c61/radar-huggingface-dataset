# rishanthrajendhran/ideadet-modernbert-1m-items

## Resumen

IdeaLens-ModernBERT-L-PerItem es un detector de clasificación de texto desarrollado por Rishanth Rajendhran (con coautores del artículo IdeaLens) que evalúa a nivel de idea: determina de quién son las ideas contenidas en un documento, no quién escribió sus palabras. Un documento cuyas ideas pertenecen a una persona se clasifica como humano aunque buena parte de su prosa haya sido generada por una IA. Es uno de los detectores publicados junto a IdeaLens y se entrenó sobre el mismo corpus, WildOutlines.

El modelo se construye sobre ModernBERT-large (encoder transformer con atención eficiente y ventana de contexto larga) al que se añade una cabeza de clasificación de secuencias. Procesa cada ítem de un esquema (outline) de forma independiente y agrega las puntuaciones al documento mediante la media de log-odds. Su salida es P(human), y un documento se marca como generado por IA cuando dicha probabilidad cae por debajo de un umbral calibrado (por defecto 0,19062 para una tasa global de falsos positivos del 1 %).

Es relevante ahora porque aborda un problema creciente en la detección de contenido sintético: los detectores clásicos a nivel de prosa fallan cuando un texto combina ideas humanas con redacción asistida por IA. Este modelo separa ambas dimensiones y se distribuye como parte de un ecosistema abierto (paquete `idealens`, dataset WildOutlines y umbrales calibrados) bajo licencia MIT, con pipeline de text-classification y pesos safetensors de 395,8 M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabeza de clasificacion de secuencias |
| Parametros totales | 395.833.346 (segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (modelo base Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-large, un encoder transformer optimizado para contextos largos con implementaciones eficientes de atención, y le añade una cabeza de clasificación de secuencias para la tarea de detección de ideas. A diferencia de un detector de prosa, opera sobre ítems de un esquema (outline) etiquetados por rol: cada ítem se puntúa de forma individual y las puntuaciones se agregan al documento mediante la media de log-odds.

El entrenamiento utiliza la partición de train del dataset WildOutlines (rishanthrajendhran/WildOutlines), un corpus orientado a la procedencia de ideas. La model card no detalla la composición exacta del dataset, el número de tokens de entrenamiento ni si se empleó RLHF o DPO (procedimiento no habitual en un encoder de clasificación). Los umbrales de decisión se ajustaron sobre las 80.000 muestras humanas de la partición `calibration` de WildOutlines, ofreciendo cortes globales y por formato para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. La extracción de esquemas que alimenta al modelo se realiza con Gemini 3.7 Flash (configurable para otros proveedores) mediante el paquete `idealens`.

## Capacidades

- Clasificación binaria de texto (text-classification) con salida P(human) por documento.
- Detección a nivel de idea (idea provenance): juzga la procedencia de las ideas y no de la redacción.
- Puntuación por ítem de esquema: devuelve el P(human) individual de cada ítem y el agregado del documento.
- Clasificación de formatos: el pipeline asigna a cada documento uno de ocho formatos antes de extraer el esquema.
- Veredicto con umbral calibrado: marca documentos como IA según cortes ajustados a distintas tasas de falsos positivos (globales y por formato).
- Soporte de la librería transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Detección de ensayos académicos con redacción asistida: el modelo distingue si las ideas del texto son del autor aunque la prosa haya sido generada por IA, algo útil para comités editoriales que necesitan evaluar originalidad intelectual.
- Moderación en plataformas de contenido: permite marcar documentos generados masivamente por IA sin penalizar a autores humanos que usaron herramientas de redacción, gracias a los umbrales por tasa de falsos positivos.
- Auditoría de publicaciones y periodismo: clasifica formatos y extrae esquemas para señalar piezas donde la procedencia de las ideas no coincide con la autoría declarada.
- Investigación en detección de IA: el dataset WildOutlines, los umbrales y el código `idealens` permiten reproducir y calibrar sobre dominios propios con `idealens calibrate`.
- Sistemas de procedencia de contenido en educación: evaluar trabajos donde se sospecha que las ideas provienen de un modelo generativo, con control de falsos positivos al 1 %.
- Pipelines de análisis a escala: los pesos safetensors y la compatibilidad con text-embeddings-inference posibilitan procesar lotes grandes de documentos en infraestructura estándar.
- Prefiltrado en revisiones editoriales: usar la puntuación por ítem para señalar secciones concretas de un esquema que requieran revisión humana adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 395,8 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 1,6 GB de pesos; en fp16/bf16 en torno a 0,8 GB, más overhead de activaciones según la longitud de la secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con 4 GB o más de VRAM; incluso en CPU es viable para trabajos pequeños según la model card.
- Opciones de despliegue: transformers, text-embeddings-inference (endpoints compatibles) y el paquete `idealens` para el pipeline completo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-PerItem | 395,8 M | no disponible | Deteccion a nivel de idea (por item) | MIT | Hugging Face + paquete idealens |
| IdeaLens (detector principal) | no disponible | no disponible | Deteccion a nivel de idea (documento) | no disponible | Hugging Face (rishanthrajendhran/IdeaLens) |
| ProseLens | no disponible | no disponible | Deteccion a nivel de prosa | no disponible | Hugging Face (rishanthrajendhran/ProseLens) |

Nota: los datos de IdeaLens y ProseLens no figuran en la información proporcionada; se listan como modelos del mismo ecosistema por su mención en la model card.

## Limitaciones y advertencias

- Entrenado principalmente para inglés: la model card indica que los umbrales no transfieren bien a documentos distintos del texto web en inglés y recomienda calibrar sobre documentos humanos del dominio propio con `idealens calibrate`.
- Los umbrales son específicos de este modelo: un corte ajustado para un modelo no se transfiere a las puntuaciones de otro.
- Riesgo de alucinación y error de clasificación: la agregación por media de log-odds puede producir falsos positivos o negativos en documentos atípicos o de formato no cubierto.
- Dependencia del extractor: el pipeline usa Gemini 3.7 Flash para clasificar formato y extraer esquemas; los umbrales se ajustaron con ese extractor, por lo que cambiar de proveedor puede afectar las puntuaciones.
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de ModernBERT-large y de datos de texto web en inglés, puede heredar sesgos de esos corpus.
- Uso comercial: permitido bajo licencia MIT, con la condición de mantener el aviso de licencia; el modelo base ModernBERT-large es Apache 2.0.
- No está diseñado para otros fines (generación de texto, tool calling, visión); su única salida es la puntuación de clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-items
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio idealens (GitHub): https://github.com/RishanthRajendhran/IdeaLens
- Paquete PyPI: https://pypi.org/project/idealens/
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Artículo arXiv: https://arxiv.org/abs/2610.06778
