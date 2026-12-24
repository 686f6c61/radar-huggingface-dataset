# rishanthrajendhran/IdeaLens-ModernBERT-L

## Resumen

IdeaLens-ModernBERT-L es un clasificador de texto basado en ModernBERT-large, desarrollado por Rishanth Rajendhran y colaboradores, que forma parte de la familia de detectores IdeaLens. Su particularidad es que no detecta si las palabras de un documento las ha escrito una IA, sino si las ideas del documento son de una persona: un texto cuyas ideas pertenecen a un humano se clasifica como humano aunque la prosa esté escrita total o parcialmente por IA.

El modelo recibe un esquema (outline) etiquetado por roles, con una línea `[Role] contenido` por elemento, y produce una probabilidad P(human). Se le asigna la etiqueta AI cuando P(human) cae por debajo de un umbral calibrado, con un valor global por defecto de 0,05541 para una tasa de falsos positivos del 1 %. Está entrenado sobre el split de entrenamiento del dataset WildOutlines.

Es relevante porque propone un enfoque distinto al de los detectores de texto generado convencionales: separa la autoría de la prosa de la procedencia de las ideas, lo que resulta útil en contextos de integridad académica, atribución de autoría y análisis de documentos largos. El modelo se distribuye con licencia MIT y se integra en el paquete Python `idealens`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large con cabeza de clasificación de secuencias |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large` (licencia Apache 2.0) y le añade una cabeza de clasificación de secuencias para producir una probabilidad de que el documento sea humano. La entrada no es el texto en bruto, sino un esquema etiquetado por roles extraído previamente por el pipeline de IdeaLens, con una línea `[Role] contenido` por elemento. El modelo lee el esquema completo y emite P(human).

El entrenamiento se realizó sobre el split de entrenamiento del dataset WildOutlines. Los umbrales de decisión se ajustaron sobre los 80.000 documentos humanos del split `calibration` de WildOutlines, con cortes globales para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %, además de cortes por formato y por tema. La extracción del esquema en el pipeline utiliza Gemini 3.7 Flash por defecto, aunque el paquete permite otros proveedores (Vertex, OpenAI, Anthropic, OpenRouter o un servidor local). No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación binaria a nivel de idea: distingue si las ideas de un documento provienen de un humano o de una IA, con independencia de quién escribió la prosa.
- Salida calibrada: devuelve P(human) y un veredicto AI según umbrales ajustados por tasa de falsos positivos.
- Umbrales por formato y por tema, además del umbral global.
- Procesamiento de documentos largos representados como esquemas etiquetados por roles.
- Integración con el paquete `idealens` para clasificar formato, extraer el esquema y puntuarlo en un solo flujo.
- Soporte de ejecución en GPU o CPU para trabajos pequeños.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Integridad académica: evaluar si las ideas de un trabajo proceden de un estudiante o de una IA, incluso cuando la redacción haya sido asistida, usando el esquema etiquetado por roles como entrada.
- Atribución de autoría en publicaciones: analizar documentos largos para determinar la procedencia de las ideas y complementar análisis de estilo.
- Moderación de contenido en plataformas: detectar documentos cuyas ideas provienen de IA generativa en flujos de revisión editorial.
- Análisis de corpus de investigación: clasificar grandes colecciones de documentos con el split de calibración como referencia y recalibrar umbrales con `idealens calibrate` para dominios específicos.
- Auditoría de contenido generado en entornos corporativos: revisar informes y memorandos para distinguir ideas humanas de ideas generadas por IA.
- Investigación en detección de IA: servir como detector de referencia a nivel de idea en experimentos comparativos frente a detectores de prosa como ProseLens.
- Pipeline de revisión documental: integrar el modelo en un flujo JSONL que clasifica formato, extrae esquemas y puntúa documentos de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 395,8 millones de parámetros, el modelo es ligero y cabe en GPUs de consumo, aunque no se detallan cifras exactas.
- GPU recomendadas: no disponible; la model card indica que sirve cualquier GPU y que una CPU es suficiente para trabajos pequeños.
- Cabe en GPU de consumo: sí, según la indicación de la model card de que cualquier GPU es válida.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` y el paquete `idealens` (con extra `hf`); el pipeline puede usar proveedores externos para la extracción del esquema.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L | 395,8 M | no disponible | Detección a nivel de idea | MIT | Hugging Face |
| IdeaLens | no disponible | no disponible | Detección a nivel de idea (detector principal) | no disponible | Hugging Face |
| ProseLens | no disponible | no disponible | Detección a nivel de prosa | no disponible | Hugging Face |

La comparativa se limita a los modelos de la misma familia IdeaLens, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no hay soporte declarado para otros idiomas.
- Los umbrales están ajustados sobre documentos humanos de WildOutlines; un corte ajustado para un modelo no es transferible a las puntuaciones de otro modelo.
- Para documentos alejados del texto web en inglés, es necesario recalibrar los umbrales con documentos humanos del dominio propio mediante `idealens calibrate`.
- El pipeline de extracción de esquemas depende por defecto de Gemini 3.7 Flash, lo que introduce una dependencia de un proveedor externo y de una clave de API.
- Riesgo de falsos positivos y negativos inherente a la clasificación binaria; los umbrales permiten ajustar la tasa de falsos positivos, pero no eliminarla.
- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real no está cuantificado.
- La licencia MIT permite uso comercial, pero el modelo base ModernBERT-large está bajo Apache 2.0, cuyos términos deben respetarse.
- No debe puntuarse con paráfrasis: los esquemas deben evaluarse tal como se extraen, ya que el paso de paráfrasis solo se emplea en datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-ModernBERT-L
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Detector de prosa ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Paper en arXiv: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
