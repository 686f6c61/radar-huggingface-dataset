# rishanthrajendhran/ideadet-modernbert-1m-rawoutline

## Resumen

IdeaLens-ModernBERT-L-NoParaphrase es un clasificador de texto especializado en la deteccion de procedencia de ideas: determina si las ideas contenidas en un documento pertenecen a una persona o fueron generadas por una IA, con independencia de quien redactara la prosa. Lo desarrolla Rishanth Rajendhran y forma parte de la familia IdeaLens, publicada junto con el articulo arXiv 2610.06778. El modelo se construye sobre answerdotai/ModernBERT-large, un encoder transformer de 395,8 millones de parametros, al que se anade una cabeza de clasificacion de secuencia.

El problema que aborda es relevante porque los detectores de texto generado por IA convencionales operan a nivel de prosa y fallan cuando un humano aporta las ideas y la IA solo pule la redaccion. Este detector invierte el enfoque: recibe un esquema (outline) etiquetado por roles extraido del documento y emite una probabilidad P(human). La variante "NoParaphrase" se entrena sin el paso de parafraseo, de modo que puntua los esquemas tal como se extraen en produccion.

El modelo es de acceso abierto pero con licencia no comercial (CC BY-NC-SA 4.0), esta disenado para ingles y se distribuye en formato safetensors compatible con transformers y text-embeddings-inference. Su uso practico pasa por el paquete `idealens`, que orquesta la clasificacion de formato, la extraccion del esquema y la puntuacion con umbrales calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificacion de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de ModernBERT-large; no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atencion de tipo linear/alternada y sesgo rotatorio posicional, adaptado aqui como clasificador binario mediante una cabeza de clasificacion de secuencia. La entrada no es el texto crudo del documento, sino un esquema etiquetado por roles extraido previamente: el pipeline asigna al documento uno de ocho formatos, extrae el outline con un prompt y un vocabulario de roles concretos, y el detector puntua ese esquema.

El entrenamiento utiliza el split de entrenamiento del corpus WildOutlines, con documentos humanos y generados. La variante NoParaphrase se entrena sin el paso de parafraseo aplicado a los datos, lo que la alinea con el uso en inferencia, donde los esquemas se puntuan tal cual se extraen. Los umbrales de decision se ajustan sobre las 80.000 muestras humanas del split `calibration`, a tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %, con cortes globales y por formato y tematica. El corte global por defecto es 0,06067 (1 % de falsos positivos). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF o DPO, algo poco habitual en un encoder clasificador.

## Capacidades

- Clasificacion binaria de procedencia de ideas: emite P(human) para un esquema de documento y lo marca como IA si cae por debajo del umbral.
- Deteccion a nivel de idea, no de prosa: un documento cuyas ideas son de una persona se considera humano aunque la redaccion sea de una IA.
- Puntuacion con umbrales calibrados por tasa de falsos positivos, con cortes globales, por formato y por tematica.
- Integracion con el pipeline `idealens`: clasificacion de formato, extraccion de esquema y puntuacion en una sola llamada.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Ejecucion en GPU o CPU para trabajos pequenos.
- Capacidades multilingues: limitadas al ingles segun la informacion disponible.
- No soporta tool calling, agentes ni generacion de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Verificacion de autoría en publicaciones academicas: puntuar el esquema de un manuscrito para estimar si las ideas proceden de un autor humano o de un modelo, con umbral ajustado al 1 % de falsos positivos.
- Moderacion de contenido en plataformas editoriales: clasificar articulos de forma masiva en lotes JSONL mediante `idealens run`, marcando los que superan el corte de IA.
- Auditoria de trabajos estudiantiles: distinguir entre un alumno que aporta sus propias ideas y usa IA para redactar frente a un texto enteramente generado, gracias al enfoque a nivel de idea.
- Control de calidad en generacion asistida: detectar en pipelines de publicacion si el esquema de un documento fue aportado por el autor o generado por el modelo, antes de su difusion.
- Investigacion sobre procedencia de contenido: usar el modelo y sus umbrales calibrados como linea base reproducible en estudios sobre escritura asistida por IA, con el corpus WildOutlines como referencia.
- Filtrado de datasets: puntuar esquemas de documentos para depurar corpus de entrenamiento y separar muestras de origen humano de las generadas.
- Integracion en flujos de revision editorial: llamar a `det.score_outlines` desde Python para incorporar la puntuacion como senal adicional en una herramienta de revision interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 395,8 millones de parametros en safetensors (repo de 1,6 GB) y precision fp32, el modelo ocupa aproximadamente 1,6 GB de pesos; en fp16 se reduce a unos 0,8 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el autor indica que cualquier GPU es suficiente y que una CPU vale para trabajos pequenos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2-4 GB de VRAM libre (por ejemplo, GTX 1650, RTX 3060 o superiores).
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles y el paquete `idealens` (extra `hf`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.
- Nota operativa: el pipeline completo requiere un proveedor de extraccion (Gemini 3.7 Flash por defecto, con `GEMINI_API_KEY`) o un proveedor alternativo (Vertex, OpenAI, Anthropic, OpenRouter o servidor local).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-NoParaphrase | 395,8 M | no disponible | Deteccion de ideas sobre esquema, sin parafraseo | CC BY-NC-SA 4.0 | Hugging Face |
| IdeaLens (modelo principal) | no disponible | no disponible | Deteccion de ideas, documentacion completa | no disponible | Hugging Face |
| ProseLens | no disponible | no disponible | Deteccion a nivel de prosa | no disponible | Hugging Face |
| answerdotai/ModernBERT-large (base) | 395,8 M | no disponible | Encoder general, sin cabeza de deteccion | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier adaptacion debe compartirse bajo la misma licencia y con atribucion.
- Solo ingles: los umbrales y el entrenamiento estan orientados a texto web en ingles; para otros dominios o idiomas el autor recomienda recalibrar con `idealens calibrate` sobre documentos humanos propios.
- Los umbrales no son transferibles entre modelos: un corte ajustado para este detector no vale para otro.
- Dependencia del extractor: la calidad de la puntuacion depende de la extraccion del esquema, que usa por defecto Gemini 3.7 Flash; cambiar de proveedor puede alterar los resultados.
- Riesgo de falsos positivos y negativos inherente a la deteccion: el corte por defecto asume un 1 % de falsos positivos, insuficiente para decisiones de alta stakes sin revision humana.
- No es un modelo generativo: no responde preguntas ni redacta; solo clasifica esquemas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificaciones erroneas en documentos atipicos o fuera de distribucion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Advertencia de produccion: conviene validar el umbral en el dominio concreto y mantener supervision humana en decisiones disciplinarias o legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-rawoutline
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte a nivel de prosa ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio del paquete: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Articulo: https://arxiv.org/abs/2610.06778
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
