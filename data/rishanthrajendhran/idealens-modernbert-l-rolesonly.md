# rishanthrajendhran/IdeaLens-ModernBERT-L-RolesOnly

## Resumen

IdeaLens-ModernBERT-L-RolesOnly es un detector de procedencia de ideas desarrollado por Rishanth Rajendhran y colaboradores, publicado junto al paquete `idealens` y al articulo arXiv 2610.06778. Su funcion no es determinar quien escribio las palabras de un documento, sino de quien son las ideas: clasifica si el contenido conceptual de un texto procede de un humano o de una IA. El modelo se deriva de `answerdotai/ModernBERT-large` (encoder transformer de 395,8 millones de parametros) y anade una cabeza de clasificacion de secuencia.

La peculiaridad clave es que no lee el texto completo: consume unicamente la secuencia de etiquetas de rol de un esquema (un `[Role]` por linea, sin el contenido), generada por un extractor previo del pipeline. Esto lo hace muy ligero en inferencia y lo desacopla del estilo superficial del texto. Se entrena sobre el split de entrenamiento del corpus WildOutlines y se distribuye con umbrales calibrados en su split de calibracion (80.000 documentos humanos).

Es relevante ahora porque aborda un fallo conocido de los detectores de texto IA: un texto con ideas humanas pero prosa generada por IA deberia contarse como humano. La licencia MIT y la integracion con la libreria `transformers` y text-embeddings-inference facilitan su despliegue. El modelo lleva apenas 17 descargas y 0 likes en el Hub, por lo que la comunidad aun no lo ha validado de forma amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabeza de clasificacion de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT-large soporta hasta 8.192 tokens como base; el autor no lo indica para esta ficha) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (modelo base Apache 2.0) |
| Formato de pesos | safetensors (tamano del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atencion local y global alterna y posiciones rotatorias (RoPE), disenado para mayor eficiencia y contexto largo que BERT clasico. Sobre ese backbone se anade una cabeza de clasificacion binaria que devuelve P(human). La entrada no es texto libre: es el esquema de roles (una etiqueta `[Role]` por linea) extraido por un LLM del pipeline `idealens`, de modo que el detector trabaja sobre la estructura de ideas, no sobre la superficie linguistica.

El entrenamiento usa el split `train` del corpus WildOutlines, que el propio autor publica en el Hub, con datos etiquetados a nivel de idea. La model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF/DPO; al tratarse de una tarea de clasificacion supervisada, esas tecnicas no son el mecanismo habitual y no se mencionan. Lo que si se documenta es una fase de calibracion posterior: los umbrales (`thresholds.json`) se ajustan sobre los 80.000 documentos humanos del split `calibration`, con cortes globales, por formato y por topico para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. El corte global por defecto es 0,05082 (1 % de falsos positivos).

## Capacidades

- Procedencia de ideas: clasifica si las ideas de un documento proceden de un humano o de una IA, independientemente de quien redacto la prosa.
- Clasificacion binaria con salida probabilistica P(human) y veredicto segun umbral configurable.
- Trabajo sobre esquemas de roles: lee secuencias de etiquetas `[Role]`, no el texto crudo.
- Integracion con `idealens`: el pipeline clasifica el formato del documento (8 formatos posibles), extrae el esquema y puntua.
- Calibracion por fps: umbrales ajustados por tasa de falsos positivos a nivel global, por formato y por topico.
- Compatibilidad con `transformers` y con text-embeddings-inference; endpoints compatibles.
- Soporte de volumen alto: al consumir solo etiquetas de rol, el coste de inferencia es muy bajo.
- No ofrece generacion de texto, vision, audio, tool calling ni modo de razonamiento extendido: es un clasificador.

## Casos de uso

- Moderacion de plataformas editoriales: comprobar si un articulo enviado por un colaborador contiene ideas generadas por IA, aun cuando la redaccion la hiciera el autor, usando los umbrales al 1 % de falsos positivos que el repo ya trae.
- Control academico de trabajos: detectar la procedencia de las ideas de un manuscrito revisando solo su esquema estructurado, sin evaluar el estilo de la prosa, que es mas facil de parafrasear.
- Revision de publicaciones en revistas: filtrar articulos con umbrales por topico y por formato, dado que el modelo ofrece cortes calibrados para cada uno.
- Auditoria de contenido generado por IA en CMS: procesar lotes de JSONL con `idealens run` y clasificar miles de documentos sin GPU, ya que el modelo funciona en CPU para volumenes pequenos.
- Pipelines de investigacion sobre procedencia: generar conjuntos de datos etiquetados a nivel de idea usando WildOutlines como referencia y el detector como anotador automatico.
- Sistemas de confianza en plataformas de escritura colaborativa: marcar documentos con P(human) baja y derivarlos a revision humana, ajustando el corte a un 20 % de falsos positivos para minimizar falsas alarmas.
- Deteccion combinada prosa-idea: usar este detector junto a `ProseLens` para distinguir documentos escritos por IA con ideas humanas de documentos con ideas de IA reescritos por humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona los cortes de umbral por tasa de falsos positivos (0,1 % a 20 %), incluido el corte global de 0,05082 al 1 %, sin cifras de exactitud, F1 ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM: el modelo tiene 395,8 millones de parametros; en bf16 ocupa aproximadamente 0,8 GB y en fp32 unos 1,6 GB, mas el overhead de activaciones. La model card indica que cualquier GPU sirve y que una CPU es suficiente para trabajos pequenos.
- GPU recomendadas: cualquiera, incluida una RTX 3060/4090 para produccion; A100 o H100 solo si se procesa un volumen masivo en paralelo.
- GPU consumer: cabe con holgura en cualquier GPU con 2 GB o mas de VRAM.
- Despliegue: `transformers`, `text-embeddings-inference` (el repo esta marcado como `endpoints_compatible`), y la CLI de `idealens` (`pip install "idealens[hf]"`).
- Latencia y throughput: no disponibles. Al consumir solo secuencias de etiquetas de rol, la entrada es muy corta, por lo que se espera baja latencia, pero no hay mediciones publicadas.
- Requisito adicional del pipeline: la extraccion de esquemas usa por defecto Gemini 3.7 Flash (`GEMINI_API_KEY`), aunque se puede configurar Vertex, OpenAI, Anthropic, OpenRouter o un servidor local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-RolesOnly | 395,8 M | no disponible | Esquema de roles | MIT | Hub, `idealens` |
| IdeaLens | no disponible | no disponible | Documento completo | MIT | Hub, `idealens` |
| ProseLens | no disponible | no disponible | Texto (nivel prosa) | no disponible | Hub |
| ModernBERT-large (base) | 395 M | 8.192 | Texto completo | Apache 2.0 | Hub |

La comparativa numerica de rendimiento no esta disponible: el autor no publica cifras que permitan situar este detector frente a sus hermanos IdeaLens y ProseLens ni frente a otros clasificadores de texto IA.

## Limitaciones y advertencias

- Solo ingles: la model card restringe el idioma a `en`; para otros idiomas hay que recalibrar y probablemente reentrenar.
- Dependencia del extractor: el detector solo es tan bueno como el esquema de roles que produce el LLM de extraccion; si el extractor falla, el score no es fiable.
- Umbrales no transferibles: un corte ajustado para un modelo no sirve para otro; los umbrales por defecto se calibraron sobre texto web en ingles y no son validos para dominios muy distintos, donde hay que usar `idealens calibrate`.
- Riesgo de falsos positivos: el corte por defecto admite un 1 % de falsos positivos a nivel global; con umbrales mas agresivos el riesgo aumenta.
- No detecta autoria de prosa: un documento cuyas ideas son humanas se clasifica como humano aunque todo el texto lo haya escrito una IA, que es el diseno intencionado pero puede sorprender a quien busque deteccion de texto generado.
- Sesgos y alucinacion: no hay documentacion de sesgos ni de tasas de error por subgrupo; al ser un clasificador, no hay alucinacion generativa, pero si error de clasificacion.
- Adopcion muy baja: 17 descargas y 0 likes; no hay validacion independiente publicada.
- Licencia: MIT, uso comercial permitido; el modelo base ModernBERT es Apache 2.0, que impone mantener los avisos de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-ModernBERT-L-RolesOnly
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Repositorio GitHub: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Articulo arXiv: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
