# rishanthrajendhran/ideadet-modernbert-1m-roles

## Resumen

IdeaLens-ModernBERT-L-RolesOnly es un detector de clasificación de texto desarrollado por rishanthrajendhran (Universidad de Massachusetts Amherst y otros colaboradores segun la cita del paper) que opera a nivel de idea: no juzga quien escribio las palabras de un documento, sino de quien son las ideas que contiene. Un documento cuyas ideas pertenecen a una persona se clasifica como humano aunque buena parte de su prosa haya sido generada por IA. El modelo puntua únicamente la secuencia de etiquetas de rol de un esquema (outline), una etiqueta `[Role]` por linea, con el contenido eliminado.

Se trata de un fine-tuning de answerdotai/ModernBERT-large, un transformer encoder con cabeza de clasificación de secuencias, con aproximadamente 395,8 millones de parametros totales y pesos en safetensors. Forma parte de la familia de detectores publicados junto a IdeaLens y se entrena sobre el split de entrenamiento del corpus WildOutlines. Su relevancia actual radica en que propone una alternativa a los detectores de "prosa IA": en lugar de detectar si el texto esta generado por un modelo, intenta estimar la procedencia de las ideas, lo que reduce falsos positivos en documentos cuyo esqueleto argumental es humano pero cuyo estilo ha sido asistido o reescrito con IA.

El modelo devuelve P(human) y se declara como IA cuando dicha probabilidad cae por debajo de un umbral. El umbral global por defecto es 0,05082, calibrado para una tasa de falsos positivos del 1 % sobre el split de calibracion de 80.000 documentos humanos. Se distribuye bajo licencia MIT y se integra en el paquete `idealens` disponible en PyPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificacion de secuencias |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base ModernBERT-large) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) segun la model card; el campo `language` del Hub figura como no disponible |
| Licencia | MIT (modelo base Apache 2.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de answerdotai/ModernBERT-large con una cabeza de clasificacion de secuencias. La entrada no es texto libre, sino un esquema (outline) estructurado en el que cada linea contiene una etiqueta de rol (`[Role]`) y se elimina el contenido textual. El clasificador aprende a mapear esa secuencia de roles a una probabilidad P(human) que representa si las ideas del documento pertenecen a una persona o provienen de una IA.

El entrenamiento se realiza sobre el split de entrenamiento del dataset WildOutlines, publicado por el mismo autor. Los umbrales de decision se ajustaron sobre el split `calibration` de WildOutlines, que contiene 80.000 documentos humanos, para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %, con un umbral global por tasa ademas de umbrales por formato y por tema. La extraccion del esquema se realiza con Gemini 3.7 Flash en el pipeline de referencia, aunque el paquete permite usar Vertex, OpenAI, Anthropic, OpenRouter o un servidor local. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion binaria a nivel de idea: devuelve P(human) y un veredicto `ai` segun umbral.
- Analisis de procedencia de ideas en textos largos mediante esquemas de roles, en lugar de analisis superficial de la prosa.
- Evaluacion condicionada por formato: el paquete aplica umbrales especificos por formato y por tema.
- Integracion con el pipeline `idealens`: clasifica el formato del documento, extrae el esquema de roles y puntua.
- Ejecucion en GPU o CPU; el modelo base opera como encoder, sin generacion autoregresiva.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles del Hub.
- No soporta tool calling, agentes, vision ni audio, al ser un modelo de clasificacion.

## Casos de uso

- Deteccion de autoría de ideas en ensayos y articulos: clasificar documentos largos a nivel de idea para evitar marcar como IA textos cuyo esqueleto argumental es humano pero cuya redaccion fue asistida.
- Moderacion editorial en medios digitales: aplicar un umbral con tasa de falsos positivos controlada (por ejemplo, 1 %) antes de marcar contenidos como generados por IA.
- Trazabilidad de procedencia en entornos academicos: detectar envios con ideas generadas por modelos aunque la prosa haya sido reescrita manualmente.
- Auditoria de contenido en plataformas de formación: combinar el detector con el formato del documento (ocho formatos reconocidos por el pipeline) para calibrar decisiones por tipo de texto.
- Analisis de datasets y curación de corpora: filtrar documentos antes de incluirlos en conjuntos de entrenamiento de modelos, usando `idealens score` sobre esquemas ya extraidos.
- Investigacion en deteccion de IA: servir como componente en estudios comparativos entre detectores de prosa (ProseLens) y de ideas (IdeaLens/ideadet) bajo umbrales comunes calibrados.
- Sistemas de control de calidad en redaccion asistida: monitorizar si un articulo mantiene una idea original del autor pese a haber sido reescrito con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros: 395,8 millones; el repositorio ocupa 1,6 GB en safetensors (pesos en fp32).
- VRAM estimada: en fp32, aproximadamente 1,6-2 GB para los pesos, con sobrecarga adicional de activaciones; en fp16/bf16 o int8 puede reducirse a la mitad o menos (cuantizaciones especificas no disponibles).
- GPU recomendadas: cualquier GPU moderno con al menos 4 GB de VRAM; A100, H100, L4 o RTX 4090 son mas que suficientes.
- Cabe en GPUs de consumo: si, practicamente cualquier RTX con 4 GB o mas de VRAM.
- Opciones de despliegue: el paquete `idealens` (PyPI), `transformers` con pipeline de clasificacion, Text Embeddings Inference (tag en el Hub) y endpoint compatible del Hub.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card indica que cualquier GPU sirve y que una CPU es suficiente para trabajos pequenos.
- Advertencia operativa: el pipeline completo de extraccion de esquemas usa por defecto Gemini 3.7 Flash (requiere `GEMINI_API_KEY`) u otro proveedor configurado; ese paso domina la latencia total respecto al clasificador.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-RolesOnly | 395,8 M | Clasificador de roles (ideas) | P(human) sobre secuencia de roles | MIT | Hugging Face (este modelo) |
| IdeaLens (principal) | no disponible | Detector a nivel de idea | Documentacion completa del pipeline | no disponible | Hugging Face (rishanthrajendhran/IdeaLens) |
| ProseLens | no disponible | Detector a nivel de prosa | Deteccion clasica de texto IA | no disponible | Hugging Face (rishanthrajendhran/ProseLens) |
| answerdotai/ModernBERT-large (base) | ~395 M | Encoder generalista | Modelo base sin cabeza de deteccion | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento numerico para estos modelos en la informacion proporcionada, por lo que no es posible comparar metricas como MMLU o tasas de deteccion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: bajo en lo relativo a generacion (el modelo no genera texto), pero la decision de procedencia es probabilistica y depende del esquema extraido por un modelo externo (Gemini 3.7 Flash en la configuracion de referencia), que puede introducir errores.
- Dependencia del pipeline: el detector solo funciona correctamente si recibe esquemas con el formato, vocabulario de roles y ejemplos con los que se entreno; la model card advierte de que los esquemas deben puntuarse tal como se extraen, sin parafrasear.
- Transferencia de umbrales: un umbral ajustado para un modelo no es valido para otro; el umbral global por defecto (0,05082) corresponde a un 1 % de falsos positivos en el split de calibracion y debe recalibrarse en dominios distintos del texto web en ingles.
- Idioma: entrenado solo en ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: MIT para este modelo; el modelo base ModernBERT-large es Apache 2.0, por lo que se deben respetar ambas condiciones.
- Uso en produccion: es un modelo recien publicado (agosto de 2026) con 38 descargas y 0 likes en el Hub; conviene validar exhaustivamente antes de integrarlo en decisiones con impacto.
- Calibracion: los umbrales por formato y tema provienen de una calibracion concreta sobre WildOutlines; documentos fuera de esa distribucion requieren recalibracion con `idealens calibrate`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-roles
- IdeaLens (modelo principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens (detector de prosa): https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Coleccion IdeaLens en Hugging Face: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia MIT: https://opensource.org/license/mit
