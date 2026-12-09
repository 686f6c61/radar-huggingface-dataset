# pagesb/isom5160-hw3-web-attack-detector

## Resumen

El modelo `pagesb/isom5160-hw3-web-attack-detector` es un clasificador de texto basado en la arquitectura DistilBERT, publicado en Hugging Face por el usuario `pagesb`. Por el nombre y la tarea declarada (`text-classification`), su proposito parece ser la deteccion de ataques web, presumiblemente entrenado como parte de un trabajo academico (el identificador "isom5160-hw3" sugiere una asignatura y una tarea universitaria). El repositorio tiene un tamano de 0,3 GB y contiene pesos en formato safetensors con 66.955.010 parametros totales, lo que concuerda con la configuracion estandar de DistilBERT.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no se especifican datos de entrenamiento, conjunto de evaluacion, licencia, idiomas ni hiperparametros. Se trata, por tanto, de un artefacto de investigacion o docencia sin documentacion tecnica publicada.

Su relevancia practica es limitada en el estado actual: cero descargas y cero likes en el momento de la consulta, ausencia de licencia explicita y falta de resultados de evaluacion. Puede resultar util como referencia para quien quiera reproducir un pipeline de clasificacion de trafico o peticiones HTTP maliciosas con un transformer pequeno, pero no deberia desplegarse en produccion sin una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estandar admite 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a 8 y 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento a partir de BERT-base, con aproximadamente 66 millones de parametros. La referencia `arxiv:1910.09700` que aparece en los tags del repositorio remite al articulo de Lacoste et al. sobre el calculo del impacto ambiental del aprendizaje automatico, citado en la plantilla de la model card, y no a un paper descriptivo del modelo.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset, el uso de tecnicas de ajuste fino supervisado o preferencias (RLHF/DPO), ni sobre innovaciones tecnicas adicionales. La model card indica explicitamente "[More Information Needed]" en todas las secciones de detalles, datos y procedimiento de entrenamiento. Dado el nombre del repositorio, es plausible que se haya ajustado sobre un conjunto de peticiones HTTP etiquetadas como benignas o maliciosas, pero esto es una inferencia no confirmada.

## Capacidades

- Clasificacion de texto: la pipeline declarada es `text-classification`, orientada a asignar una etiqueta (presumiblemente ataque o no ataque) a una entrada de texto.
- Deteccion de ataques web: por el identificador del modelo, se espera que clasifique cargas utiles o peticiones asociadas a vulnerabilidades web, aunque no se documenta el conjunto de clases.
- Inferencia ligera: al tratarse de un DistilBERT, el coste computacional es bajo y permite clasificacion en tiempo casi real sobre CPU.
- Integracion con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- No se documenta soporte multilingue especifico.

## Casos de uso

- Filtrado de peticiones HTTP en un WAF experimental: el modelo puede puntuar cargas utilices (query strings, cuerpos POST) y marcar aquellas con mayor probabilidad de ser ataques, como capa adicional a reglas heuristicas. Es adecuado por su bajo coste y latencia.
- Analisis de logs de servidor web: clasificacion por lotes de lineas de log para priorizar la revision manual de eventos sospechosos, aprovechando que un DistilBERT procesa miles de entradas por minuto en CPU.
- Prototipado academico y docencia: sirve como ejemplo reproducible de ajuste fino de un transformer pequeno para una tarea de seguridad, util en asignaturas de machine learning aplicado.
- Deteccion de payloads en APIs: clasificacion de cuerpos JSON o formularios enviados a endpoints, integrada como microservicio previo a la logica de negocio.
- Enriquecimiento de alertas SOC: etiquetado automatico de eventos para reducir falsos positivos antes de escalar a un analista, siempre que se valide previamente con datos propios.
- Base para ajuste fino adicional: al ser un DistilBERT estandar, puede reentrenarse sobre un corpus propio de trafico etiquetado con relativamente pocos recursos (una GPU consumer es suficiente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos, mas activaciones; en la practica, menos de 1 GB.
- VRAM estimada en fp16: alrededor de 135 MB para los pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas para alto throughput: T4, L4, A10G o A100 si se procesan lotes muy grandes; para uso individual, cualquier GPU con 2 GB o mas.
- Opciones de despliegue: transformers con pipeline de clasificacion, text-embeddings-inference (segun tags), ONNX Runtime, o conversion a GGUF para llama.cpp si se desea inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un DistilBERT de 66 M de parametros se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pagesb/isom5160-hw3-web-attack-detector | 66,9 M | no disponible | Clasificacion de texto (ataques web) | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| ProsusAI/finBERT | ~110 M | 512 tokens | Clasificacion financiera | no disponible en la ficha | Hugging Face |
| cyber-ml/bert-base-web-attack | no disponible | no disponible | Deteccion de ataques web | no disponible | Referencia orientativa; verificar disponibilidad |

La comparativa con alternativas especificas de deteccion de ataques web no esta disponible en la informacion proporcionada; los modelos citados son referencias genericas de la misma categoria y deben verificarse antes de usarse.

## Limitaciones y advertencias

- La model card no documenta sesgos, por lo que se desconoce el comportamiento del modelo ante trafico legitimo con caracteristicas similares a ataques (falsos positivos) o ante ataques ofuscados.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- No se especifican los idiomas ni el dominio de entrenamiento; el rendimiento fuera del corpus original es incierto.
- Ausencia de licencia explicita: no se puede asumir permiso para uso comercial; es necesario contactar con el autor.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.
- El identificador sugiere un contexto academico (tarea de asignatura), lo que implica posiblemente un entrenamiento limitado y sin validacion exhaustiva.
- No debe desplegarse en produccion como unico mecanismo de seguridad; requiere validacion con datos propios y supervision humana.
- El contexto maximo no esta confirmado; si se usa con entradas mas largas que el limite del tokenizador, se truncaran silenciosamente.

## Enlaces

- Hugging Face: https://huggingface.co/pagesb/isom5160-hw3-web-attack-detector
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
- Documentacion de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Text embeddings inference: https://github.com/huggingface/text-embeddings-inference
