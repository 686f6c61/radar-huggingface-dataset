# rishanthrajendhran/ideadet-qwen8b-1m-outline

## Resumen

IdeaLens-Qwen3.5-9B es un detector de procedencia de ideas: clasifica si las ideas contenidas en un documento pertenecen a una persona o fueron generadas por una IA, con independencia de quién redactara la prosa. Lo desarrolla Rishanth Rajendhran y forma parte de la familia de detectores publicada junto con IdeaLens, un trabajo académico (arXiv:2610.06778) centrado en la deteccion de ideas de IA en escritura de formato largo. El modelo se construye sobre el modelo de lenguaje de Qwen3.5-9B (7.936.692.736 parametros reales segun safetensors) al que se anade una cabeza de clasificacion de secuencia.

La relevancia del enfoque esta en el cambio de unidad de analisis: en lugar de detectar patrones estilisticos en la prosa, el modelo evalua un esquema (outline) etiquetado por roles que resume las ideas del documento. Asi, un texto cuya prosa haya sido generada por una IA pero cuyas ideas sean de una persona se clasifica como humano. El modelo se entrena con el corpus WildOutlines y se distribuye con umbrales calibrados a distintas tasas de falsos positivos.

El uso previsto es la clasificacion de documentos completos mediante el paquete `idealens`, que realiza la clasificacion de formato, la extraccion del esquema y la puntuacion. Requiere una sola GPU y aproximadamente 16 GB de pesos en bf16. La licencia es CC BY-NC-SA 4.0, por lo que el uso comercial queda restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) con cabeza de clasificacion de secuencia |
| Parametros totales | 7.936.692.736 (7,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 15,9 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el modelo de lenguaje de Qwen/Qwen3.5-9B (licencia Apache 2.0) y sustituye la cabeza de generacion por una cabeza de clasificacion de secuencia, dando lugar a una tarea de text-classification con dos clases (humano / IA). La entrada no es el documento en bruto, sino un esquema etiquetado por roles, con una linea por elemento en el formato `[Role] contenido`. El modelo produce P(humano), y el documento se marca como IA cuando esa probabilidad cae por debajo de un umbral.

El entrenamiento se realiza sobre el split de entrenamiento del dataset WildOutlines, que incluye 80.000 documentos humanos en el split de calibracion. Los umbrales se ajustan sobre ese conjunto de calibracion a tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %, con un corte global por tasa y cortes adicionales por formato (el pipeline asigna a cada documento uno de ocho formatos). El umbral global por defecto es 0,05185, correspondiente a una tasa de falsos positivos del 1 %. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de procedencia de ideas en documentos de formato largo a partir de un esquema etiquetado por roles.
- Deteccion de ideas de IA independiente del estilo de la prosa: un texto con prosa generada por IA pero ideas humanas se clasifica como humano.
- Clasificacion de formato de documento en ocho categorias mediante el pipeline asociado.
- Extraccion de esquemas con vocabulario de roles y ejemplos resueltos, realizada por un extractor externo (Gemini 3.7 Flash por defecto; posibilidad de usar Vertex, OpenAI, Anthropic, OpenRouter o servidor local).
- Puntuacion con umbrales calibrados a cinco tasas de falsos positivos (0,1 %, 0,5 %, 1 %, 2 %, 5 %), globales y por formato.
- Soporte de calibracion en dominio propio mediante `idealens calibrate`.
- Capacidad de ejecucion como endpoint compatible con la infraestructura de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo es exclusivamente un clasificador.

## Casos de uso

- Revision editorial de articulos y ensayos: el modelo permite distinguir si las ideas de un manuscrito son del autor aunque la redaccion se haya asistido con IA, puntuando el esquema extraido con el umbral del 1 % de falsos positivos.
- Verificacion de autoría en publicaciones academicas: aplicado a resumenes y esquemas de articulos, ayuda a detectar aportaciones generadas integramente por IA sin penalizar el uso de asistencia de redaccion.
- Moderacion de plataformas de contenido generado por usuarios: clasificacion por lotes de documentos JSONL con `idealens run`, con umbrales por formato para reducir falsos positivos en generos concretos.
- Auditoria de encargos profesionales de escritura: comprobacion de que las ideas entregadas por un proveedor no proceden de un modelo generativo, usando el esquema etiquetado por roles como evidencia trazable.
- Investigacion sobre procedencia de contenido: generacion de etiquetas a escala sobre corpus de escritura larga para estudiar la mezcla de ideas humanas y de IA, con calibracion sobre documentos humanos del dominio de estudio.
- Deteccion en pipelines de ingestion documental: integracion en Python mediante `il.run(texts, det)` para marcar documentos antes de su indexacion o publicacion, con umbral ajustable segun la tolerancia a falsos positivos del flujo.
- Calibracion para dominios especializados: uso de `idealens calibrate` con documentos humanos propios (por ejemplo, textos juridicos o tecnicos) para reajustar los cortes, ya que los umbrales de un modelo no se transfieren a otro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para los pesos en bf16, segun la model card; se requiere ademas memoria para activaciones y el esquema de entrada.
- GPU recomendadas: una sola GPU; por el tamano en bf16 encaja en A100 40 GB, H100, L40S y A10G 24 GB.
- GPU de consumo: cabe en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16; en tarjetas de 16 GB seria necesario cuantizar, opcion no documentada.
- Despliegue: paquete `idealens` con extra `[hf]` (`pip install "idealens[hf]"`), ejecucion por CLI (`idealens run`, `idealens score`) o API de Python (`il.Detector`); compatible con endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Dependencia externa: la clasificacion de formato y la extraccion de esquemas requieren un proveedor de modelos (Gemini 3.7 Flash por defecto, con `GEMINI_API_KEY`) o un servidor alternativo configurado mediante `idealens.providers.make(...)`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| IdeaLens-Qwen3.5-9B | 7,9 B | no disponible | Deteccion de ideas de IA (nivel de idea) | CC BY-NC-SA 4.0 | Este modelo; requiere extraccion de esquema previa |
| IdeaLens | no disponible | no disponible | Deteccion de ideas de IA (nivel de idea) | no disponible | Detector principal de la familia, con documentacion completa |
| ProseLens | no disponible | no disponible | Deteccion de IA a nivel de prosa | no disponible | Contraparte a nivel de prosa del mismo autor |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo entre estos modelos ni con detectores de texto de IA de terceros.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier adaptacion debe distribuirse bajo la misma licencia y con atribucion.
- Modelo unicamente en ingles; no se garantiza su comportamiento en otros idiomas.
- Depende de un pipeline externo: la calidad de la clasificacion de formato y de la extraccion del esquema condiciona el resultado, y el extractor por defecto es un modelo de terceros (Gemini 3.7 Flash), lo que introduce dependencia de API y de coste.
- Los umbrales estan calibrados sobre documentos humanos de WildOutlines (texto web en ingles); para dominios distintos deben recalibrarse con `idealens calibrate`, ya que un corte ajustado para un modelo no se transfiere a otro.
- Riesgo de falsos positivos y negativos inherente a la deteccion: el umbral por defecto asume un 1 % de falsos positivos, con variacion por formato.
- La deteccion se basa en ideas y no en prosa, por lo que no detecta texto generado por IA cuyas ideas procedan de una persona; no debe usarse como unica evidencia en decisiones disciplinarias o legales.
- No se documentan sesgos especificos, comportamiento fuera de dominio ni robustez frente a ataques de evasion (parafraseo adversarial del esquema).
- El modelo no genera texto ni ofrece razonamiento explicito; no es adecuado para tareas generativas.
- El repo ocupa 15,9 GB y el modelo requiere una GPU dedicada de al menos 16 GB en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-qwen8b-1m-outline
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Articulo: https://arxiv.org/abs/2610.06778
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://creativecommons.org/licenses/by-nc-sa/4.0/
