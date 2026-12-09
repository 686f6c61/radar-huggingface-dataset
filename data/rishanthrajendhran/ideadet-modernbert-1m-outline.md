# rishanthrajendhran/ideadet-modernbert-1m-outline

## Resumen

IdeaLens-ModernBERT-L es un detector de procedencia de ideas: clasifica si las ideas contenidas en un documento largo provienen de una persona o de un modelo generativo, con independencia de quién haya redactado la prosa. Lo desarrolla Rishanth Rajendhran (con coautores del paper IdeaLens) y se publica como uno de los detectores de la familia IdeaLens, junto a su contraparte a nivel de prosa ProseLens. El modelo parte de answerdotai/ModernBERT-large, un encoder transformer de 395 millones de parametros, al que se anade una cabeza de clasificacion de secuencia.

La relevancia del enfoque esta en el replanteamiento del problema: los detectores habituales de texto generado por IA miden el estilo de la escritura, mientras que este modelo opera sobre un esquema (outline) con roles extraido del documento y evalua la autoria de las ideas. Asi, un texto escrito por una IA pero cuyas ideas son de una persona se etiqueta como humano. El modelo devuelve P(human) y se aplica un umbral calibrado; el valor por defecto es 0,05541, correspondiente a una tasa de falsos positivos global del 1%.

El modelo esta pensado para integrarse en el paquete `idealens`, que se encarga de clasificar el formato del documento, extraer el outline con un LLM y puntuarlo. Solo soporta ingles y su licencia es no comercial, lo que limita su uso en produccion comercial sin acuerdo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabeza de clasificacion de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de ModernBERT-large; no se explicita en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY-NC-SA 4.0 (no comercial, con atribucion y compartir igual) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de answerdotai/ModernBERT-large, un encoder transformer moderno con atencion de contexto largo, al que se anade una cabeza de clasificacion de secuencia. La entrada no es el documento en bruto, sino un outline con roles, con una linea por item en el formato `[Role] content`. La salida es una unica probabilidad P(human) y la decision se toma comparando con un umbral preajustado.

El entrenamiento utiliza el split de entrenamiento del corpus WildOutlines, un dataset de outlines con etiquetas de procedencia. El autor no detalla en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de una tarea de clasificacion supervisada, lo esperable es entrenamiento supervisado puro, pero este dato no se confirma. Los umbrales se ajustaron sobre los 80.000 documentos humanos del split `calibration` de WildOutlines, con cortes globales, por formato y por tema para tasas de falsos positivos del 0,1%, 0,5%, 1%, 2%, 5%, 10% y 20%.

La innovacion principal no es arquitectonica sino de formulacion del problema: separar la autoria de las ideas de la autoria de las palabras. El pipeline asociado clasifica el documento en uno de ocho formatos, extrae el outline con un LLM (Gemini 3.7 Flash por defecto en el extractor con el que se ajustaron los umbrales) y puntua el outline con este modelo. El autor advierte que los umbrales de un modelo no son transferibles a otro y que, para dominios alejados del texto web en ingles, conviene recalibrar con documentos humanos propios mediante `idealens calibrate`.

## Capacidades

- Clasificacion binaria de procedencia de ideas a nivel de documento, devolviendo P(human) y un veredicto segun umbral.
- Procesamiento de outlines con roles, no de texto libre: requiere el paso previo de extraccion del outline.
- Umbrales calibrados a multiples tasas de falsos positivos (0,1% a 20%), con variantes globales, por formato y por tema.
- Soporte de ocho formatos de documento mediante el clasificador del paquete `idealens`.
- Integracion con el paquete Python `idealens` y con el pipeline de Hugging Face (`text-classification`, compatible con text-embeddings-inference y endpoints).
- Ejecucion en GPU o CPU para trabajos pequenos.
- Capacidades multilingues: solo ingles.
- No soporta tool calling, agentes, vision ni audio; es un clasificador, no un modelo generativo.

## Casos de uso

- Moderacion de contenido en plataformas educativas: detectar si un ensayo entregado contiene ideas generadas por IA aunque el alumno haya reescrito la prosa, usando el outline extraido y el umbral al 1% de falsos positivos.
- Verificacion de originalidad en publicaciones: comprobar si un articulo de encargo reproduce ideas de un modelo y no solo su redaccion, con recalibracion previa sobre el corpus humano de la publicacion.
- Auditoria de contenido editorial: clasificar lotes de articulos en JSONL con `idealens run docs.jsonl` y revisar los casos por debajo del umbral, priorizando los formatos con mayor tasa de deteccion.
- Investigacion sobre procedencia de textos: generar senales etiquetadas para estudios sobre uso de IA en escritura larga, aprovechando los umbrales por tasa de falsos positivos para controlar el error experimental.
- Filtrado de datasets de entrenamiento: descartar documentos cuyas ideas provienen de modelos antes de usarlos en la construccion de corpus, con umbrales estrictos (0,1% o 0,5%) para minimizar falsos positivos.
- Sistemas de trazabilidad en pipelines de contenido asistido: marcar documentos con la probabilidad de autoria humana de las ideas y conservar el outline puntuado como evidencia auditable.
- Analisis de dominio especifico: recalibrar con `idealens calibrate` sobre documentos humanos del sector (legal, medico, tecnico) y desplegar el detector con cortes por tema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,6 GB en safetensors, por lo que en FP16 requiere aproximadamente 0,8 GB de pesos mas overhead de activaciones; en FP32, alrededor de 1,6 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- GPU de datacenter (A100, H100) solo necesarias para procesar grandes volumenes en paralelo o con lotes muy grandes.
- CPU valida para trabajos pequenos, segun indica el propio autor.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatibles de Hugging Face; el paquete `idealens` orquesta el pipeline completo. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El coste dominante del pipeline no es este clasificador, sino la extraccion del outline con un LLM externo (Gemini 3.7 Flash por defecto), que puede sustituirse por Vertex, OpenAI, Anthropic, OpenRouter o un servidor local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L | 395,8 M | no disponible | Deteccion de ideas de IA sobre outlines | CC BY-NC-SA 4.0 | Hugging Face, paquete `idealens` |
| IdeaLens (modelo principal) | no disponible | no disponible | Deteccion de ideas de IA, documentacion completa | no disponible en la informacion proporcionada | Hugging Face |
| ProseLens | no disponible | no disponible | Deteccion de prosa de IA (contraparte a nivel de palabras) | no disponible en la informacion proporcionada | Hugging Face |
| answerdotai/ModernBERT-large | 395 M | no disponible | Encoder base, sin cabeza de clasificacion de procedencia | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin acuerdo; ademas obliga a atribucion y a compartir las obras derivadas bajo la misma licencia.
- Solo ingles: no hay soporte documentado para otros idiomas.
- Depende de un extractor de outlines externo: los umbrales se ajustaron con Gemini 3.7 Flash, y cambiar de proveedor puede alterar la distribucion de las puntuaciones.
- Los umbrales no son transferibles entre modelos ni entre dominios: para textos alejados del ingles web hay que recalibrar con documentos humanos propios.
- Riesgo de falsos positivos y negativos inherente a la calibracion: el corte por defecto asume un 1% de falsos positivos global, no garantizado por formato o tema.
- No es un detector de prosa: un texto con ideas humanas pero redaccion integramente generada se clasificara como humano por diseno.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de calibracion erronea si el outline extraido es de baja calidad.
- Sesgos conocidos: no documentados en la informacion proporcionada; el corpus de calibracion es texto web en ingles, lo que puede sesgar el comportamiento en generos formales o tecnicos.
- Uso responsable: la decision automatizada sobre autoria debe acompanarse de revision humana, dado el impacto academico y editorial de un falso positivo.
- Advertencia sobre etiquetas: la model card no menciona etiquetas think; el modelo no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-outline
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
