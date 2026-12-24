# rishanthrajendhran/ideadet-modernbert-1m-document

## Resumen

ProseLens-ModernBERT-L es un detector de texto generado por IA a nivel de documento desarrollado por Rishanth Rajendhran dentro del proyecto IdeaLens. Se construye mediante ajuste fino de `answerdotai/ModernBERT-large` con una cabeza de clasificacion de secuencias y devuelve una probabilidad de autoría humana (P(human)); un documento se marca como IA cuando esa probabilidad cae por debajo de un umbral calibrado.

El modelo aborda la procedencia del texto escrito en prosa: lee el documento completo y estima quién escribió las palabras, sin necesidad de esquemas o resúmenes previos. Es la contraparte, basada en ModernBERT, de ProseLens y el punto de comparación para los detectores a nivel de idea del mismo ecosistema.

Su relevancia actual radica en su empaquetado operativo: incluye umbrales calibrados a tasas de falsos positivos de 0,1 %, 0,5 %, 1 %, 2 % y 5 % sobre el split de calibración de WildOutlines (80.000 documentos humanos), y se integra con el paquete Python `idealens` para puntuar ficheros JSONL. El repositorio ocupa 1,6 GB y los metadatos del Hub indican 395.833.346 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificacion de secuencias |
| Parametros totales | 395.833.346 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de ModernBERT-large) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large` (licencia Apache 2.0) y anade una cabeza de clasificacion de secuencias para la tarea `text-classification`. El pipeline declarado es de deteccion de texto IA y procedencia de prosa (`ai-text-detection`, `prose-provenance`). La salida es una probabilidad `P(human)` por documento; el umbral global por defecto es 0,18790, fijado para una tasa de falsos positivos del 1 %.

El ajuste se realiza sobre el split `train` del dataset `rishanthrajendhran/WildOutlines`. No se detallan en la información disponible el numero de tokens de entrenamiento, la composición del dataset ni si se emplearon tecnicas como RLHF o DPO. El repositorio incluye un fichero `thresholds.json` con umbrales calibrados sobre los 80.000 documentos humanos del split `calibration` de WildOutlines: un corte global por tasa (0,1 %, 0,5 %, 1 %, 2 % y 5 %) y cortes por formato. El autor advierte que los umbrales no son transferibles entre modelos y que, para dominios distintos del texto web en inglés, deben recalibrarse con `idealens calibrate`.

## Capacidades

- Clasificacion binaria de documentos en prosa: distingue texto humano de texto generado por IA mediante `P(human)`.
- Puntuacion a nivel de documento completo, sin requerir esquemas ni anotaciones auxiliares.
- Salida con veredicto y probabilidad, integrable mediante el paquete `idealens`.
- Umbrales precalibrados a distintas tasas de falsos positivos (0,1 % a 5 %) y por formato.
- Uso por lote sobre ficheros JSONL con campo `text`.
- Inferencia en GPU o en CPU para trabajos pequenos.
- No dispone de capacidades de generacion, tool calling, agentes ni vision; es exclusivamente un clasificador.
- Capacidad multilingue limitada: el modelo esta orientado a ingles.

## Casos de uso

- Moderacion de contenido editorial: filtrar articulos y entradas de blog antes de su publicacion, aplicando el umbral global al 1 % de falsos positivos para marcar textos con alta probabilidad de ser generados por IA.
- Auditoria academica y editorial: revisar lotes de trabajos o manuscritos de forma masiva mediante `idealens score docs.jsonl`, priorizando los documentos por debajo del umbral para revision humana.
- Deteccion en plataformas de contenido generado por usuarios: puntuar publicaciones largas de forma asincrona con un clasificador de encoder ligero frente a un modelo generativo, reduciendo el coste por documento.
- Verificacion de procedencia en pipelines de datos: etiquetar corpus recopilados de la web en dominios de texto en prośa para distintos experimentos de entrenamiento o analisis.
- Control de calidad en flujos de generacion asistida: detectar si un documento finalizado conserva la firma estadística de texto sintetico antes de entregarlo a un cliente.
- Investigacion en deteccion: servir como linea base de comparacion frente a detectores a nivel de idea (IdeaLens) y frente a ProseLens en experimentos de evaluacion reproducibles.
- Despliegue en entornos con recursos limitados: el autor indica que funciona en cualquier GPU y que una CPU basta para trabajos pequenos, lo que permite ejecutarlo en estaciones de trabajo sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la configuracion de umbrales: corte global por defecto de 0,18790 para una tasa de falsos positivos del 1 %, con cortes adicionales a 0,1 %, 0,5 %, 2 % y 5 % calibrados sobre 80.000 documentos humanos de WildOutlines, ademas de cortes por formato.

## Requisitos de hardware

- Inferencia en precision completa: con 395.833.346 parametros y un repositorio de 1,6 GB, se estiman del orden de 1,6 GB en fp32 para pesos, mas memoria de activaciones segun la longitud de secuencia.
- GPU: el autor indica que sirve cualquier GPU; por tamano, encaja sin problemas en tarjetas de consumo como RTX 4090, RTX 3090 o inferiores con al menos 4 GB de VRAM en fp16/bf16.
- CPU: soportada para trabajos pequenos, con la latencia dependiente de la longitud del documento.
- Opciones de despliegue: compatible con `transformers`, con el paquete `idealens` (`pip install "idealens[hf]"`), con `text-embeddings-inference` (segun los tags del Hub) y con Endpoints Compatible.
- Cuantizacion: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ProseLens-ModernBERT-L (este modelo) | ModernBERT-large + cabeza de clasificacion | 395.833.346 | MIT | Deteccion a nivel de documento en prosa | Hugging Face, paquete `idealens` |
| ProseLens | No disponible | No disponible | No disponible | Contraparte en prosa del ecosistema IdeaLens | Hugging Face (`rishanthrajendhran/ProseLens`) |
| IdeaLens | No disponible | No disponible | No disponible | Detector a nivel de idea en escritura de formato largo | Hugging Face (`rishanthrajendhran/IdeaLens`) |
| ModernBERT-large (base) | ModernBERT encoder | No disponible | Apache 2.0 | Encoder de proposito general, sin cabeza de deteccion | Hugging Face (`answerdotai/ModernBERT-large`) |

Los datos de contexto, parametros y rendimiento de ProseLens e IdeaLens no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta orientado exclusivamente a ingles; su comportamiento en otros idiomas no esta documentado.
- Dominio: los umbrales se calibraron sobre documentos humanos de WildOutlines, que el propio autor describe como texto web en ingles. Para dominios distintos o textos que no se parezcan al texto web en ingles, hay que recalibrar dichos umbrales.
- Transferencia de umbrales: un umbral calibrado para este modelo no se puede aplicar directamente a las puntuaciones de otro modelo; es necesario usar `thresholds.json` o recalibrar.
- Tasa de falsos positivos: aun con el corte al 1 %, se espera que aproximadamente uno de cada cien documentos humanos se marque como IA. Los cortes mas estrictos (0,1 % y 0,5 %) reducen este riesgo a cambio de menor recall.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Uso en produccion: un veredicto automatizado no deberia emplearse como prueba definitiva de autoría; conviene tratar la salida como senal de priorizacion junto con revision humana.
- Alcance: el modelo no genera texto ni realiza razonamiento o tool calling; cualquier expectativa de ese tipo queda fuera de sus capacidades.
- Tamano del repositorio: 1,6 GB, lo que implica un costo de descarga y almacenamiento considerable para un clasificador.
- Adopcion limitada: 138 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-document
- Paper (arXiv 2610.06778): https://arxiv.org/abs/2610.06778
- Repositorio idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete PyPI: https://pypi.org/project/idealens/
- Detector a nivel de idea (IdeaLens): https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte en prosa (ProseLens): https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset de entrenamiento (WildOutlines): https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia MIT: https://opensource.org/license/mit
