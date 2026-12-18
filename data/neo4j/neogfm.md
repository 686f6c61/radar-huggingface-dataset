# neo4j/NeoGFM

## Resumen

NeoGFM es un modelo fundacional de grafos (graph foundation model) desarrollado por Neo4j, orientado a tareas de aprendizaje automatico sobre grafos como clasificacion y regresion de nodos, prediccion de enlaces y generacion de embeddings. Con 33,5 millones de parametros, esta disenado para ser aplicado directamente sobre grafos de entrada sin necesidad de reentrenar el modelo base, lo que lo convierte en una alternativa practica frente a enfoques tradicionales de GNN entrenados por tarea.

El modelo se entrena integramente sobre grafos sinteticos, lo que permite cubrir una amplia variedad de estructuras y dominios sin depender de datasets etiquetados especificos. Se distribuye bajo licencia Apache 2.0 en formato safetensors y se integra con PyTorch y PyTorch Geometric a traves de la libreria `neogfm`, con soporte para inferencia en CPU y GPU.

Su relevancia actual radica en la creciente demanda de modelos de proposito general para datos relacionales y grafos, especialmente en entornos empresariales donde Neo4j opera como base de datos de grafos. NeoGFM ofrece una via rapida para obtener predicciones sobre grafos sin construir pipelines de entrenamiento ad hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de grafos (graph foundation model); detalles internos no disponibles |
| Parametros totales | 33.456.341 (aproximadamente 33,5 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo sobre grafos, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NeoGFM es un modelo fundacional para grafos entrenado exclusivamente con grafos generados de forma sintetica. La model card no detalla la arquitectura interna (tipo de capas, mecanismo de atencion o paso de mensajes), por lo que no es posible especificar si emplea un transformer sobre grafos, un GNN con mecanismos de atencion u otra variante. El modelo expone dos funciones principales en la libreria `neogfm`: `predict_nodes`, para clasificacion y regresion de nodos dado un conjunto de nodos etiquetados de contexto, y `predict_links`, para prediccion de enlaces dado un conjunto de pares observados.

El entrenamiento sobre grafos sinteticos busca generalizar a grafos reales de dominios diversos sin ajuste fino. No se dispone de informacion sobre el numero de tokens o grafos de entrenamiento, la composicion del dataset sintetico ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en modelos de grafos). Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de nodos en grafos: asigna etiquetas a nodos no etiquetados a partir de un conjunto de nodos de contexto etiquetados.
- Regresion de nodos: predice valores continuos sobre nodos del grafo.
- Prediccion de enlaces: estima la probabilidad de existencia de aristas entre pares de nodos.
- Generacion de embeddings: produce representaciones vectoriales de nodos para tareas posteriores.
- Inferencia few-shot sobre grafos: el modelo recibe un conjunto de contexto etiquetado y consulta sobre nodos o pares no vistos.
- Soporte para grafos con atributos de nodo (features) y grafos heterofilicos, segun el ejemplo con el dataset Tolokers.
- Integracion con PyTorch Geometric y datasets estandar como Planetoid (Cora) y HeterophilousGraphDataset.
- Ejecucion en CPU y GPU (CUDA).

## Casos de uso

- Deteccion de fraude en redes transaccionales: usar `predict_nodes` con un subconjunto de nodos etiquetados como fraudulentos para clasificar el resto de la red, aprovechando la capacidad del modelo de trabajar con grafos heterofilicos como el ejemplo de Tolokers.
- Prediccion de enlaces en grafos de conocimiento: aplicar `predict_links` sobre un grafo de entidades y relaciones para sugerir conexiones faltantes, util en tareas de completado de grafos de conocimiento.
- Sistemas de recomendacion basados en grafo: generar embeddings de nodos (usuarios y elementos) y predecir enlaces usuario-elemento para construir recomendaciones sin entrenar un modelo especifico.
- Analisis de redes sociales: clasificar nodos (usuarios) segun atributos y estructura del grafo, por ejemplo para deteccion de comunidades o cuentas anomalas.
- Enriquecimiento de datos en Neo4j: integrar NeoGFM en pipelines sobre Neo4j para predecir propiedades o relaciones sobre grafos almacenados en la base de datos, reduciendo el trabajo de etiquetado manual.
- Clasificacion de nodos en grafos cientificos o de citas: emplear el modelo sobre grafos tipo Cora o Citeseer para asignar categorias a publicaciones a partir de un conjunto etiquetado reducido.
- Prototipado rapido en investigacion: evaluar tareas de graph ML con un modelo preentrenado en lugar de entrenar GNN desde cero, con tiempos de inferencia de segundos en CPU para grafos de miles de nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos de codigo que reportan tiempos de ejecucion (aproximadamente 27 s en CPU para clasificacion de nodos en Tolokers con 11.758 nodos y 519.000 aristas, y aproximadamente 6 s en CPU para prediccion de enlaces en Cora con 2.708 nodos), pero no valores de metricas de referencia comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 33,5 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 134 MB de pesos, y en fp16 alrededor de 67 MB. La memoria adicional depende del tamano del grafo de entrada.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requieren aceleradores de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: la libreria oficial `neogfm` (instalable via `pip install git+https://github.com/neo4j/graph-foundation-models`) sobre PyTorch y PyTorch Geometric. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de grafos.
- Latencia y throughput estimados: en CPU, aproximadamente 27 s para clasificacion de nodos en un grafo de 11.758 nodos y 519.000 aristas, y aproximadamente 6 s para prediccion de enlaces en un grafo de 2.708 nodos y 5.278 aristas. No se proporcionan cifras en GPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos fundacionales de grafos comparables en la documentacion proporcionada. La comparativa con alternativas como GNN especificos por tarea (GCN, GraphSAGE) o modelos fundacionales de grafos de otros autores no puede elaborarse con datos verificables a partir de las fuentes disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoGFM | 33,5 M | No disponible | No disponible | Apache 2.0 | Hugging Face (neo4j/NeoGFM) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo con grafos sinteticos, el rendimiento en dominios reales muy alejados de la distribucion sintetica puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido textual, pero las predicciones de nodos y enlaces pueden ser erroneas en grafos con distribuciones atipicas; no se reportan metricas de calibracion.
- Limitaciones de contexto o idioma: el modelo opera sobre grafos, no sobre texto, por lo que la nocion de idioma no aplica. No se especifica un limite maximo de tamano de grafo; los ejemplos muestran grafos de hasta cientos de miles de aristas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el proyecto se distribuye como libreria Python instalable desde GitHub (no desde PyPI en la informacion disponible), lo que implica dependencia de un repositorio externo. La documentacion publica es limitada (solo model card y paper referenciado), sin guia de escalado, monitorizacion ni versionado de pesos.
- El pipeline declarado es `graph-ml`, no de generacion de texto; no debe esperarse soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neo4j/NeoGFM
- Codigo: https://github.com/neo4j/graph-foundation-models
- Paper: https://arxiv.org/abs/2612.25112
- Web de Neo4j: https://neo4j.com/
- Base de datos Neo4j: https://neo4j.com/product/neo4j-graph-database/
- Repositorio Neo4j en GitHub: https://github.com/neo4j/neo4j
