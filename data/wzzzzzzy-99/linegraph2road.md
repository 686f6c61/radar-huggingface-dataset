# wzzzzzzy-99/LineGraph2Road

## Resumen

LineGraph2Road es un modelo de extraccion de redes viarias a partir de imagenes de satelite, desarrollado por el usuario wzzzzzzy-99 y asociado al articulo "Structural Graph Reasoning on Line Graphs for Road Network Extraction" (arXiv:2602.23290). El repositorio publica checkpoints preentrenados para tres conjuntos de datos (City-scale, SpaceNet y Global-Scale), en dos variantes: estandar y con cabeza de deteccion de pasos elevados (overpass head).

El modelo combina el backbone de Segment Anything (SAM) con razonamiento sobre grafos de lineas para extraer topologias de red viaria, es decir, no solo segmenta carreteras sino que predice su conectividad estructural. La relevancia actual reside en que la extraccion topologicamente correcta de redes viarias desde imagenes aereas es un cuello de botella en actualizacion cartografica, planificacion urbana y analisis de infraestructuras, y estos checkpoints ofrecen resultados de evaluacion publicados (TOPO F1 en torno al 82-84 % y APLS en torno al 68-74 %).

El repositorio ocupa 1,9 GB y contiene pesos en formato PyTorch (`.pth`), no en safetensors ni GGUF. No se proporciona informacion sobre arquitectura interna detallada, numero de parametros, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Segment Anything (SAM) con modulo de razonamiento sobre grafos de lineas (line graphs); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

La model card indica que el modelo se apoya en Segment Anything (SAM) como extractor de caracteristicas visuales y aplica razonamiento estructural sobre grafos de lineas (line graphs) para inferir la red viaria. Se ofrecen dos configuraciones: una estandar y otra con una cabeza adicional para la deteccion de pasos elevados (overpass head), que modela cruces a distinto nivel. Los checkpoints se nombran con sufijos que reflejan el dataset de entrenamiento (`cityscale`, `spacenet`, `globalscale`), el numero de vecinos (`nei64`), la resolucion (`512`) y la epoca (por ejemplo, `model-9` corresponde a la epoca 10 con numeracion base cero).

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta de los datasets, ni si se emplearon tecnicas de refinamiento como RLHF o DPO (poco habituales en modelos de vision de este tipo). La model card advierte que los checkpoints de City-scale y SpaceNet se identificaron a partir de registros de evaluacion archivados y metadatos, y no se reevaluaron para esta subida; los valores de las variantes con overpass coinciden con la Tabla 1 del articulo con dos decimales, mientras que las variantes estandar presentan pequenas discrepancias no explicadas.

## Capacidades

- Extraccion de redes viarias a partir de imagenes de satelite o aereas.
- Prediccion de topologia de red (conectividad entre segmentos viarios), no solo segmentacion de pixeles.
- Deteccion de pasos elevados (overpass) en la variante con overpass head.
- Razonamiento estructural mediante grafos de lineas.
- Evaluacion con metricas especificas de extraccion viaria: TOPO precision, TOPO recall, TOPO F1 y APLS.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues; es un modelo puramente de vision y grafos.

## Casos de uso

- Actualizacion cartografica automatizada: a partir de imagenes de satelite recientes, el modelo extrae la red viaria con su topologia, lo que permite detectar carreteras nuevas o modificadas respecto a mapas existentes sin digitalizacion manual.
- Planificacion urbana y analisis de infraestructuras: la salida topologica (conectividad, cruces, pasos elevados) permite calcular rutas, identificar puntos criticos y evaluar la densidad de la red en zonas de expansion.
- Gestion de emergencias y logistica: al disponer de una red viaria actualizada y topologicamente correcta, se pueden recalcular rutas alternativas tras inundaciones, deslizamientos u obras.
- Analisis de pasos elevados y cruces a distinto nivel: la variante con overpass head permite distinguir cruces reales de pasos elevados, informacion critica para modelado de trafico y navegacion.
- Investigacion en vision por computador y grafos: los checkpoints sirven como linea base reproducible para experimentos de extraccion de redes viarias sobre City-scale, SpaceNet y Global-Scale.
- Procesado a escala regional o global: el checkpoint Global-Scale esta pensado para escenarios de mayor cobertura geografica, util en proyectos de cartografia continental.
- Integracion en pipelines de teledeteccion: el modelo puede encadenarse con flujos de descarga de imagenes satelitales y postprocesado GIS para generar capas vectoriales de carreteras.

## Benchmarks y rendimiento

Resultados historicos de evaluacion publicados en la model card (no reevaluados para esta subida):

| Dataset | Variante | TOPO precision (%) | TOPO recall (%) | TOPO F1 (%) | APLS (%) |
|---|---|---:|---:|---:|---:|
| City-scale | Standard | 91.096296 | 75.443853 | 82.370111 | 68.883519 |
| City-scale | Overpass | 92.750691 | 76.642672 | 83.772384 | 70.402889 |
| SpaceNet | Standard | 92.829516 | 77.112275 | 84.244083 | 73.957663 |
| SpaceNet | Overpass | 93.503033 | 76.384794 | 84.081479 | 73.364381 |

La model card senala que las filas con overpass coinciden con la Tabla 1 del articulo con dos decimales; en las variantes estandar hay pequenas discrepancias (por ejemplo, APLS de SpaceNet 73.957663 en el registro archivado frente a 73.94 en el articulo) cuyo origen no se ha establecido. No se publican resultados de la variante Global-Scale.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,9 GB y los checkpoints se basan en SAM con resolucion de entrada de 512, por lo que es previsible que la inferencia requiera una GPU con varios GB de VRAM, pero no se confirma en la informacion disponible.
- GPU recomendadas: no disponible. Por el uso de SAM como backbone, cabria esperar GPUs con al menos 8-16 GB de VRAM, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el uso indicado es clonar el codigo de GitHub (wzzzzzzy/LineGraph2Road) y cargar los checkpoints `.pth` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el modelo se situa en la linea de trabajos de extraccion de redes viarias basados en segmentacion (SAM) y grafos, pero no se dispone de datos de otros modelos para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Los checkpoints de City-scale y SpaceNet se identificaron a partir de registros archivados y no se reevaluaron para esta subida; los resultados deben tratarse como referencia historica, no como reproduccion fresca.
- Existen discrepancias menores no explicadas entre los resultados archivados y la Tabla 1 del articulo en las variantes estandar.
- No se especifica la licencia, por lo que el uso comercial queda sin definir y requiere contactar con el autor.
- No hay informacion sobre sesgos, dominios geograficos de entrenamiento ni robustez frente a condiciones atmosfericas, resolucion o tipos de sensor distintos.
- No se documentan limitaciones de idioma (no aplica) ni de contexto, pero si la dependencia del dataset de entrenamiento: cada checkpoint esta asociado a un dataset concreto y debe usarse con la configuracion correspondiente.
- El modelo es de vision y grafos; no debe emplearse para tareas de lenguaje.
- La ausencia de cuantizaciones publicadas limita el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/wzzzzzzy-99/LineGraph2Road
- Repositorio de codigo: https://github.com/wzzzzzzy/LineGraph2Road
- Articulo: https://arxiv.org/abs/2602.23290
