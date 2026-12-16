# OpenSTEF/chronos-3-onnx

## Resumen

Chronos-3 ONNX es un repositorio de checkpoints en formato ONNX de la familia Chronos-3 de Amazon, exportados por el proyecto OpenSTEF para su uso en prediccion de series temporales dentro del ecosistema energetico. El repositorio agrupa tres tamanos del modelo (tiny, mini y small), cada uno en su propia carpeta con su model card, variantes (grafo estatico y dinamico) y metadata asociada.

El modelo resuelve el problema de forecasting de series temporales mediante un foundation model preentrenado, lo que permite obtener predicciones sin entrenamiento especifico por serie. La relevancia de esta publicacion radica en que ofrece los pesos ya convertidos a ONNX, un formato portable y optimizado para inferencia en produccion, integrado con OpenSTEF, la libreria open source de prevision energetica. El repositorio ocupa 1,5 GB en total y se distribuye bajo licencia Apache 2.0.

No se dispone de informacion sobre arquitectura interna, numero de parametros ni longitud de contexto en la documentacion proporcionada; estos datos deberian consultarse en las model cards de los modelos originales de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen grafos ONNX estatico y dinamico, sin detalle de precision) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo estatico `*_static.onnx` y dinamico `*.onnx`, con metadata JSON) |

Variantes incluidas en el repositorio:

| Tamano | Carpeta | Origen | Ficheros |
|---|---|---|---|
| chronos-3-tiny | `chronos-3-tiny/` | `amazon/chronos-3-tiny` | `chronos-3-tiny_static.onnx`, `chronos-3-tiny.onnx` |
| chronos-3-mini | `chronos-3-mini/` | `amazon/chronos-3-mini` | `chronos-3-mini_static.onnx`, `chronos-3-mini.onnx` |
| chronos-3-small | `chronos-3-small/` | `amazon/chronos-3-small` | `chronos-3-small_static.onnx`, `chronos-3-small.onnx` |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, datos de entrenamiento ni proceso de ajuste (RLHF, DPO u otros) en la informacion disponible de este repositorio. Se trata de una exportacion a ONNX de los modelos originales de la familia Chronos-3 de Amazon, por lo que la arquitectura y el entrenamiento corresponden a esos modelos upstream y deben consultarse en sus model cards (`amazon/chronos-3-tiny`, `amazon/chronos-3-mini`, `amazon/chronos-3-small`).

La unica innovacion tecnica documentada en este repositorio es el proceso de exportacion realizado por la herramienta `openstef-checkpoints`, que genera dos variantes por tamano: un grafo estatico (con formas fijas, habitualmente mas eficiente para despliegue) y un grafo dinamico (con formas flexibles). Cada checkpoint incluye un fichero de metadata JSON con las formas y variantes, y la model card indica que existe una desviacion respecto a la referencia en PyTorch que se documenta en la model card de cada tamano.

## Capacidades

- Prediccion de series temporales (forecasting) mediante un foundation model preentrenado.
- Tres tamanos disponibles (tiny, mini, small) para ajustar el compromiso entre coste computacional y capacidad.
- Dos variantes de grafo ONNX por tamano: estatico y dinamico.
- Integracion nativa con OpenSTEF mediante la clase `HubCheckpoint`, que descarga un unico fichero por checkpoint.
- Inferencia en runtime ONNX, lo que facilita el despliegue fuera de PyTorch.
- No consta soporte de tool calling, agentes, vision, audio ni capacidades multilingues, al no ser un modelo de texto.

## Casos de uso

- Prevision de demanda electrica en redes de distribucion: OpenSTEF utiliza el checkpoint para generar predicciones a corto plazo de carga y consumo, aprovechando que el modelo es un foundation model que no requiere entrenamiento por serie.
- Gestion de activos renovables: prediccion de generacion solar o eolica a partir de series historicas, con la variante tiny para despliegues en edge o en entornos con recursos limitados.
- Integracion en pipelines de OpenSTEF: el modelo se carga con `HubCheckpoint` apuntando a un fichero ONNX concreto, lo que permite sustituir el backend de inferencia sin cambiar el codigo de la aplicacion.
- Servicios de forecasting como API: el formato ONNX permite servir el modelo con runtimes ligeros (ONNX Runtime) en contenedores, reduciendo dependencias frente a una pila PyTorch completa.
- Analisis de series de contadores inteligentes: uso de la variante small para series con mayor complejidad o mayor horizonte de prediccion, y de mini como termino medio.
- Investigacion reproducible: los checkpoints exportados permiten comparar resultados frente a la referencia en PyTorch y medir la desviacion documentada en cada model card.
- Prototipado rapido en entornos sin GPU: al ser ONNX, el modelo puede ejecutarse en CPU con ONNX Runtime para validar enfoques antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion proporcionada; depende del tamano elegido (tiny, mini o small) y de la precision del grafo ONNX.
- GPU recomendadas: no disponible. Al ser modelos ONNX, son compatibles con cualquier GPU soportada por ONNX Runtime (CUDA, TensorRT) y tambien con CPU.
- Cabe en GPU de consumo: no confirmado; la variante tiny es la candidata mas probable para GPUs de gama media o baja, pero no hay datos de memoria publicados.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), integracion con OpenSTEF mediante `HubCheckpoint`. No consta soporte especifico de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamanos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chronos-3 ONNX (este repo) | Series temporales | tiny, mini, small | ONNX | Apache 2.0 | Hugging Face (OpenSTEF) |
| Chronos-3 (Amazon) | Series temporales | tiny, mini, small | PyTorch (presumible) | Apache 2.0 | Hugging Face (amazon) |
| Otros foundation models de series temporales | Series temporales | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos upstream de Amazon, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente a los originales, este repositorio aporta la conversion a ONNX y la integracion con OpenSTEF, manteniendo la misma licencia Apache 2.0.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos, dominio de entrenamiento ni cobertura temporal de los datos usados para preentrenar los modelos originales.
- Riesgo de alucinacion en el sentido de predicciones fuera de distribucion: al ser un foundation model de series temporales, su comportamiento ante regimenes no vistos depende del modelo upstream y no esta documentado aqui.
- La model card advierte de que cada checkpoint puede presentar desviaciones respecto a la referencia en PyTorch; esas desviaciones se documentan en la model card de cada tamano y deben revisarse antes de usar en produccion.
- La licencia Apache 2.0 cubre los pesos derivados, pero la herramienta `openstef-checkpoints` que los genero tiene licencia MPL-2.0, que no se extiende a los pesos.
- La atribucion y todos los derechos sobre los pesos originales permanecen en los autores upstream (Amazon); en trabajos de investigacion debe citarse su trabajo.
- El repositorio ocupa 1,5 GB; la model card recomienda descargar solo el tamano necesario, ya que OpenSTEF recupera un unico fichero por checkpoint.
- No consta que el modelo soporte entrada de texto ni capacidades multilingues; no debe emplearse fuera de tareas de forecasting de series temporales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenSTEF/chronos-3-onnx
- Carpeta chronos-3-tiny: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-tiny
- Carpeta chronos-3-mini: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-mini
- Carpeta chronos-3-small: https://huggingface.co/OpenSTEF/chronos-3-onnx/tree/main/chronos-3-small
- Modelo upstream chronos-3-tiny: https://huggingface.co/amazon/chronos-3-tiny
- Modelo upstream chronos-3-mini: https://huggingface.co/amazon/chronos-3-mini
- Modelo upstream chronos-3-small: https://huggingface.co/amazon/chronos-3-small
- OpenSTEF (repositorio): https://github.com/OpenSTEF/openstef
- Herramienta de exportacion openstef-checkpoints: https://github.com/OpenSTEF/openstef-checkpoints
