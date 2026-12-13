# zephyrsamir/arxiv-cs-lora

## Resumen

arxiv-cs-lora es un adaptador LoRA desarrollado por el usuario zephyrsamir sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito concreto es clasificar articulos cientificos del area de ciencias de la computacion en una de 11 categorias primarias de arXiv (subcategorias `cs.*`) a partir del titulo y el resumen del paper. Se trata, por tanto, de un adaptador de clasificacion de texto construido sobre un modelo generativo de proposito general, no de un modelo fundacional nuevo.

El adaptador se entreno en el marco del proyecto academico DSA 508 Project 2 sobre 8.800 pares curados procedentes del snapshot de metadatos de arXiv de la Universidad de Cornell (licencia CC0). Segun la model card, alcanza una precision del 82,4% (intervalo de confianza del 95%: 80,1-84,5) sobre 1.100 articulos de test reservados, frente al 29,4% en modo zero-shot y el 38,7% en few-shot con el modelo base sin adaptar.

Su relevancia es limitada y muy especifica: sirve como ejemplo de ajuste fino eficiente (PEFT) para una tarea de clasificacion multiclase con un modelo pequeno de 1.500 millones de parametros, y resulta util para quien necesite etiquetar articulos de arXiv de forma automatica sin recurrir a un modelo de mayor tamano. No hay informacion sobre licencia ni sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador utiliza la tecnica LoRA (Low-Rank Adaptation) sobre el modelo Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. LoRA congela los pesos del modelo base e inserta matrices de bajo rango entrenables en determinadas capas, lo que reduce drasticamente el numero de parametros a optimizar y el coste de almacenamiento; el repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador de este tipo.

El entrenamiento se realizo sobre 8.800 pares curados (titulo y resumen del paper, etiqueta de categoria arXiv) extraidos del snapshot de metadatos de arXiv de la Universidad de Cornell, publicado con licencia CC0. La tarea es de clasificacion multiclase con 11 clases `cs.*`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, la configuracion de hiperparametros (rango LoRA, alpha, learning rate) ni si se aplicaron tecnicas de RLHF o DPO; en una tarea de clasificacion supervisada como esta, lo habitual seria entrenamiento supervisado puro. Un requisito operativo explicito es que el formato del prompt en inferencia debe coincidir exactamente con el usado en entrenamiento, tal como se documenta en el fichero `app.py` del Space de demostracion.

## Capacidades

- Clasificacion de articulos de arXiv en una de 11 categorias primarias `cs.*` a partir de titulo y resumen.
- Generacion de texto heredada del modelo base Qwen2.5-1.5B-Instruct, aunque el ajuste esta orientado a la tarea de clasificacion.
- Clasificacion de texto en sentido general (el tag `text-classification` figura en el repositorio), limitada al dominio y formato de entrenamiento.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking especifico del adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Etiquetado automatico de articulos en repositorios academicos: dado el titulo y el resumen de un preprint, el adaptador predice la subcategoria `cs.*` principal, lo que permite clasificar lotes de papers sin intervencion manual y con una precision declarada del 82,4%.
- Construccion de pipelines de revision de literatura: integrado en un flujo que ingiere feeds de arXiv, el adaptador asigna categorias para enrutar cada paper al revisor o tema correspondiente.
- Filtrado y enriquecimiento de bases de datos bibliograficas: aplicar el clasificador a registros con metadatos incompletos o mal etiquetados para corregir o completar la categoria primaria.
- Sistemas de recomendacion de papers: usar la categoria predicha como señal para sugerir articulos a investigadores segun sus areas de interes.
- Analisis de tendencias por subarea: clasificar grandes volumenes de preprints para medir la evolucion de la produccion cientifica por subcategoria `cs.*` a lo largo del tiempo.
- Prototipado rapido de clasificadores cientificos: servir como linea base ajustada sobre Qwen2.5-1.5B-Instruct para experimentar con PEFT en tareas de clasificacion de texto academico, con un coste de almacenamiento de unos 0,1 GB.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de precision en clasificacion sobre el conjunto de test de 1.100 papers reservados:

| Metodo | Precision | Intervalo de confianza (95%) |
|---|---|---|
| Adaptador LoRA (este modelo) | 82,4% | 80,1-84,5 |
| Qwen2.5-1.5B-Instruct zero-shot | 29,4% | no disponible |
| Qwen2.5-1.5B-Instruct few-shot | 38,7% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. Como referencia, el modelo base Qwen2.5-1.5B-Instruct en precision FP16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB; el adaptador anade un coste marginal minimo.
- GPU recomendadas: el modelo base cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; para despliegue en servidor, A100 o H100 no son necesarias por tamano, aunque pueden usarse para alto throughput.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 4 GB o mas de VRAM puede ejecutar el modelo base en FP16.
- Opciones de despliegue: la libreria indicada es peft, por lo que se carga junto con el modelo base mediante transformers y peft; no hay informacion sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables de otros clasificadores de categorias arXiv en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con alternativas genericas de la misma categoria de tamano:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arxiv-cs-lora (este modelo) | 1.500 M (base) + adaptador | no disponible | Clasificacion arXiv `cs.*` | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun modelo base) | Generacion general | no disponible en esta ficha | Hugging Face |
| Clasificadores especificos de arXiv | no disponible | no disponible | Clasificacion | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para clasificar papers de ciencias de la computacion en 11 categorias `cs.*`; fuera de ese dominio su comportamiento es impredecible.
- El formato del prompt debe coincidir exactamente con el usado en entrenamiento (documentado en `app.py` del Space de demo); cualquier variacion puede degradar la precision.
- Precision del 82,4% implica que aproximadamente 1 de cada 6 papers se clasifica de forma incorrecta; no es adecuado para decisiones que exijan exactitud total sin revision humana.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base Qwen2.5-1.5B-Instruct y contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles; el entrenamiento se realizo presumiblemente sobre abstracts en ingles, pero no se confirma en la model card.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un snapshot de arXiv, puede heredar sesgos de representacion de determinadas subareas o comunidades.
- Riesgo de alucinacion: el modelo base es generativo y podria producir texto libre si el prompt no fuerza el formato de clasificacion; el adaptador no garantiza por si mismo una salida restringida a las 11 clases.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia: madurez y mantenimiento no verificables.
- No hay informacion sobre hiperparametros de entrenamiento, composicion exacta del dataset ni proceso de validacion, lo que dificulta reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/zephyrsamir/arxiv-cs-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de origen (Cornell University arXiv metadata snapshot, CC0): no se proporciona enlace directo en la informacion disponible
- Space de demostracion (mencionado en la model card, sin URL): no disponible
- Paper o blog del autor: no disponible
