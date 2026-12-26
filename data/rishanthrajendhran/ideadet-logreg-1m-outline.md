# rishanthrajendhran/ideadet-logreg-1m-outline

## Resumen

IdeaLens-LogisticClassifier es un detector a nivel de idea desarrollado por Rishanth Rajendhran (junto con el equipo del artículo IdeaLens) que no evalua quien escribio las palabras de un documento, sino de quien son las ideas que contiene. Funciona como una regresion logistica sobre embeddings de `text-embedding-3-large` de OpenAI aplicada a un esquema (outline) completo con roles etiquetados, extraido previamente del documento. El resultado es una probabilidad P(human) y un veredicto booleano de AI/non-AI segun un umbral calibrado.

El modelo forma parte de la familia IdeaLens, que incluye tambien el detector principal IdeaLens y su contraparte a nivel de prosa, ProseLens. Es relevante porque propone un enfoque alternativo a la deteccion clasica de texto generado: documentos cuyo contenido conceptual proviene de una persona no se penalizan aunque la redaccion se haya asistido con IA. Se entrena con el split de entrenamiento del corpus WildOutlines y se distribuye con umbrales calibrados para distintos ratios de falsos positivos (de 0,1 % a 20 %).

No es un modelo generativo ni un transformer propio: es un clasificador ligero que depende de un pipeline externo (el paquete `idealens`) para clasificar formato, extraer el outline mediante un LLM y producir las embeddings. El repositorio en Hugging Face ocupa 0,0 GB, consistente con un artefacto de pesos de regresion logistica mas ficheros de umbrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre embeddings de `text-embedding-3-large` (OpenAI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo de embeddings y del extractor) |
| Tipos de cuantizacion | no disponible (clasificador ligero; ejecutable en CPU) |
| Idiomas soportados | ingles (tag `en` en la model card) |
| Licencia | MIT (las embeddings de OpenAI estan sujetas a los terminos de OpenAI) |
| Formato de pesos | no disponible |
| Entrada | Esquema con roles etiquetados, embebido como un unico texto |
| Salida | P(human) y veredicto con umbral por defecto 0.05954 (1 % de falsos positivos global) |
| Datos de entrenamiento | WildOutlines, split de entrenamiento |
| Hardware de inferencia | Solo CPU; las llamadas de embedding requieren `OPENAI_API_KEY` |

## Arquitectura y entrenamiento

El clasificador es una regresion logistica entrenada sobre embeddings producidas por `text-embedding-3-large` de OpenAI a partir del outline completo y etiquetado por roles del documento. El outline se genera con un pipeline previo: el paquete `idealens` clasifica cada documento en uno de ocho formatos, extrae el outline con un prompt, un vocabulario de roles y ejemplos resueltos concretos, y luego embebe ese outline como un unico texto para pasarlo al clasificador.

El entrenamiento usa el split de entrenamiento de WildOutlines. Los umbrales se ajustan sobre los 80.000 documentos humanos del split `calibration` del mismo corpus, generando cortes globales, por formato y por tema para tasas de falsos positivos de 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. La extraccion y clasificacion de formato usan Gemini 3.7 Flash como extractor por defecto, que es el mismo con el que se ajustaron los umbrales; el paquete permite cambiar de proveedor (Vertex, OpenAI, Anthropic, OpenRouter o servidor local). No se mencionan tecnicas de RLHF ni DPO; al ser un clasificador supervisado, no aplican.

## Capacidades

- Deteccion a nivel de idea: evalua de quien son las ideas de un documento, no quien redacto la prosa.
- Salida calibrada: devuelve P(human) y un veredicto AI/non-AI con umbral ajustable.
- Umbrales multiplen: cortes globales, por formato y por tema para 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 % de falsos positivos.
- Clasificacion de formato: el pipeline asigna cada documento a uno de ocho formatos antes de extraer el outline.
- Extraccion de outlines con roles: prompt, vocabulario de roles y ejemplos resueltos que reproducen el esquema usado en entrenamiento.
- Integracion como paquete de Python y CLI (`idealens run`, `idealens score`, `idealens calibrate`).
- Posibilidad de recalibrar umbrales con documentos humanos propios para dominios distintos del texto web en ingles.
- Entrada por lotes en JSONL con campo `text` por documento.
- No soporta tool calling, razonamiento multi-paso generativo, vision, audio ni modo thinking, al no ser un modelo generativo.

## Casos de uso

- Revision academica: evaluar envios o borradores largos para detectar si las ideas provienen de IA, sin penalizar documentos cuyo contenido conceptual es humano aunque la redaccion se haya asistido. El pipeline procesa documentos en lotes via JSONL y es adecuado por su coste bajo en CPU.
- Control de integridad en periodismo: comprobar si fuentes o articulos encargados contienen ideas generadas automaticamente; el analisis por rol del outline permite ver que secciones del documento aportan cada idea.
- Deteccion en plataformas de contenido generado por usuarios: clasificar envios largos con modelos calibrados a un 1 % de falsos positivos (umbral 0.05954) para limitar bloqueos erroneos.
- Auditoria de material docente: revisar apuntes, guias o informes para distinguir redaccion asistida de generacion conceptual, usando los umbrales por formato que el paquete aplica automaticamente.
- Investigacion sobre procedencia de ideas: usar los outlines con roles como representacion intermedia para estudiar como se compone un documento humano frente a uno generado, explotando la salida `outlines[0].render()`.
- Pipeline de moderacion con calibracion propia: instituciones con dominios alejados del texto web en ingles pueden ajustar cortes con `idealens calibrate` sobre documentos humanos propios antes de usar el detector.
- Integracion en CI o procesos batch: por su naturaleza de regresion logistica sobre embeddings externas, el modelo se puede invocar en scripts automatizados sin GPU, pagando solo el coste de las llamadas de embedding y de extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo detalla los umbrales calibrados por tasa de falsos positivos (0,1 % a 20 %) sobre los 80.000 documentos humanos del split `calibration` de WildOutlines, sin metricas comparativas como accuracy, AUROC o F1.

## Requisitos de hardware

- Inferencia en CPU exclusivamente; el clasificador en si no requiere GPU.
- El coste computacional desplaza a las llamadas externas: embeddings `text-embedding-3-large` de OpenAI (requiere `OPENAI_API_KEY`) y extraccion/classificacion de formato con Gemini 3.7 Flash por defecto (`GEMINI_API_KEY`), o un proveedor alternativo configurable (Vertex, OpenAI, Anthropic, OpenRouter o servidor local).
- Tamano de repositorio: 0,0 GB, compatible con despliegue ligero y en entornos sin acelerador.
- No se dispone de cifras de latencia ni throughput; el rendimiento dependera del proveedor de embeddings y del LLM extractor.
- Encaja en cualquier maquina de desarrollo o en un contenedor de CI, por lo que no hay GPU recomendadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Licencia | Dependencias |
|---|---|---|---|---|
| IdeaLens-LogisticClassifier | Regresion logistica sobre embeddings de outlines por roles | Outline completo con roles, embebido como texto | MIT (embeddings sujetas a terminos OpenAI) | OpenAI embeddings + LLM extractor (Gemini por defecto) |
| IdeaLens | Detector principal a nivel de idea | Documentos con outlines | MIT | Pipeline `idealens` |
| ProseLens | Detector a nivel de prosa | Prosa del documento | MIT | Pipeline `idealens` |

No se dispone de informacion sobre los parametros, ventanas de contexto ni metricas de IdeaLens y ProseLens mas alla de que comparten corpus WildOutlines y el paquete `idealens`; no hay datos publicados para comparar con modelos externos de deteccion de texto IA (como detectores basados en clasificadores de transformers). El paquete advierte que los umbrales ajustados para un modelo no transferien al otro, por lo que las comparativas de rendimiento requieren recalibrar cada detector por separado.

## Limitaciones y advertencias

- Dependencia de proveedores externos: el pipeline usa embeddings de OpenAI y, por defecto, Gemini 3.7 Flash para extraer outlines; sin claves API o con cambios en esos servicios el detector no funciona igual.
- Los umbrales no son transferibles: un corte ajustado para un modelo no se puede reutilizar con otro. Para documentos distintos del texto web en ingles conviene recalibrar con `idealens calibrate` usando documentos humanos propios.
- Sesgo de dominio y de idioma: la calibracion se basa en el split `calibration` de WildOutlines, en ingles y orientado a texto web en formato largo; los documentos de otros idiomas o dominios estan fuera de ese supuesto.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario calibrado a una tasa fija; las tasas de error varian con el umbral elegido y con el dominio.
- El paso de parafraseo esta reservado para datos de entrenamiento: los outlines se deben pasar al detector tal cual se extraen.
- Sensibilidad al extractor: el estilo del LLM que genera el outline puede afectar a las embeddings y, por tanto, a la puntuacion; la documentacion recalca que el extractor por defecto es el usado para ajustar los umbrales.
- Licencia MIT del modelo, pero el uso de las embeddings de OpenAI esta sujeto a los terminos de OpenAI; conviene revisar compatibilidad para despliegue comercial.
- No se han publicado benchmarks ni cifras de latencia; no hay evidencia publica de rendimiento fuera de los datos de calibracion del autores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-logreg-1m-outline
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens (detector de prosa): https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Articulo arXiv: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit
