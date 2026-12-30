# RhizomeResearch/libreyolo26-n

## Resumen

`libreyolo26-n` es una conversion a JAX/Equinox del modelo de deteccion de objetos LibreYOLO26n, publicada por RhizomeResearch dentro de la biblioteca Meristax, un framework de modelos multimodales en JAX. El modelo original, desarrollado por Xuban Ceccon bajo el proyecto LibreYOLO, implementa un detector YOLO de la familia 26 con backbone HGNetv2, cuello CSP-PAFPN y cabeza especifica de tarea con NMS por clase. Esta version conserva las estadisticas de lote sin fusionar y las ramas auxiliares entrenables del checkpoint original.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguajes sino de vision por computador para deteccion de objetos, con 3.411.428 parametros y una entrada fija de 3 x 640 x 640 en float32. Su interes tecnico reside en ser una implementacion nativa de JAX con pesos en safetensors, verificada frente a la implementacion PyTorch original con un error absoluto maximo de 0,0038, lo que permite integrar deteccion de objetos en pipelines JAX sin salir del ecosistema.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB (los pesos ocupan 13,7 MB segun la model card). La licencia es Apache 2.0, heredada del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (LibreYOLO26) con backbone HGNetv2, cuello CSP-PAFPN y cabeza de deteccion con NMS por clase |
| Parametros totales | 3.411.428 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 3 x 640 x 640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (disposicion de parametros JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de LibreYOLO26: un backbone HGNetv2 que extrae caracteristicas multiescala, un cuello CSP-PAFPN que fusiona esas escalas y una cabeza especifica de tarea. En tareas densas como la deteccion, la cabeza aplica NMS por clase. La familia LibreYOLO26 cubre deteccion COCO, segmentacion de instancias, pose, deteccion orientada DOTA, clasificacion ImageNet y preentrenamiento en Objects365; esta publicacion concreta corresponde a la variante de deteccion COCO.

La conversion a Meristax reorganiza los pesos al layout de parametros de JAX/Equinox y los almacena en safetensors. Se preservan las estadisticas de lote sin fusionar y las ramas auxiliares entrenables, lo que mantiene el comportamiento del checkpoint original. La validacion registrada en `config.json` incluye una reproduccion en doble precision de la cabeza cruda y las diferencias en float32 frente a la deriva de fusion de PyTorch. Los datos de entrenamiento del modelo upstream (numero de tokens o imagenes, composicion del dataset, uso de tecnicas como RLHF o DPO) no se detallan en la informacion disponible; al ser un detector YOLO, no aplican tecnicas de alineacion de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes RGB con entrada fija de 3 x 640 x 640 en float32, con letterbox y rango [0, 1].
- Salida con predicciones por clase y NMS por clase, propia de la cabeza de deteccion de la familia LibreYOLO26.
- Ejecucion en JAX/Equinox con soporte de `jax.vmap` para procesar lotes a partir de ejemplos no batcheados.
- Carga de pesos con verificacion de digest SHA-256 de cada fichero descargado.
- Seleccion de precision y dispositivo en la carga mediante los argumentos `dtype=` y `device=`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.
- No se documentan modos especiales como thinking, vision multimodal, audio ni decodificacion especulativa.

## Casos de uso

- Deteccion de objetos en pipelines JAX: el modelo se integra directamente en flujos de entrenamiento o inferencia escritos en JAX/Equinox sin necesidad de un puente a PyTorch, gracias a que los pesos estan en el layout nativo de parametros de Meristax.
- Procesamiento por lotes de imagenes con `jax.vmap`: al aceptar ejemplos no batcheados y vectorizarse con `vmap`, es adecuado para evaluar conjuntos de imagenes de forma paralela en aceleradores.
- Prototipado de sistemas de vision en entornos academicos: la licencia Apache 2.0 y el bajo numero de parametros (3,4 M) permiten experimentar con deteccion COCO sin restricciones de uso comercial.
- Integracion en aplicaciones de conteo y localizacion de objetos: la cabeza con NMS por clase facilita obtener cajas delimitadoras por categoria en imagenes de 640 x 640, un tamano habitual en tareas de vigilancia y analisis de escenas.
- Base para fine-tuning en dominios especificos: al conservar las ramas auxiliares entrenables y las estadisticas sin fusionar, el checkpoint sirve como punto de partida para reentrenar sobre datasets propios en JAX.
- Reproduccion y auditoria de conversiones: la validacion incluida (error absoluto maximo 0,0038 frente a PyTorch) permite usar el modelo como referencia para verificar conversiones propias de pesos YOLO a JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la fidelidad de la conversion frente a la implementacion upstream: error absoluto maximo de 0,0038 y error absoluto medio de 0,000157.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,4 M de parametros en float32 los pesos ocupan aproximadamente 13,7 MB, por lo que el consumo dominante sera el de las activaciones de la entrada de 3 x 640 x 640 y las mapas de caracteristicas intermedias.
- GPU recomendadas: no disponible; al ejecutarse en JAX, es compatible con aceleradores soportados por JAX (GPU NVIDIA con CUDA, TPU y CPU).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con soporte CUDA, dado el reducido tamano del modelo, aunque no se aportan cifras concretas de memoria.
- Opciones de despliegue: la via documentada es la biblioteca Meristax (`meristax.from_pretrained("RhizomeResearch/libreyolo26-n")` o `libreyolo26_n(pretrained=True)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-n | 3.411.428 | 3 x 640 x 640 | Deteccion de objetos | Apache 2.0 | Hugging Face (0 descargas) |
| LibreYOLO/LibreYOLO26n (upstream) | no disponible en la informacion | no disponible | Deteccion de objetos | Apache 2.0 | Hugging Face (modelo base) |
| Otras variantes de la familia LibreYOLO26 (segmentacion, pose, DOTA, clasificacion) | no disponible | no disponible | Vision (multiples tareas) | Apache 2.0 | Repositorio LibreYOLO |

La comparativa se limita al modelo upstream y a las variantes de la misma familia, ya que no se proporcionan datos de otros detectores YOLO de referencia (como versiones de Ultralytics) en la informacion disponible.

## Limitaciones y advertencias

- Es una conversion independiente, no una publicacion oficial de los autores de LibreYOLO26, y no implica respaldo por su parte.
- La licencia Apache 2.0 se hereda del proyecto upstream y puede cambiar en origen; conviene revisar la version vigente antes de usarlo. Los ficheros `LICENSE` y `NOTICE` del repositorio recogen los terminos y la atribucion requerida.
- La entrada esta fijada a 3 x 640 x 640 en float32 con letterbox en [0, 1]; no se documenta soporte para otras resoluciones ni para cuantizacion.
- No se detallan sesgos del dataset de entrenamiento ni riesgos de alucinacion propios de un detector, aunque como todo modelo de vision entrenado en COCO puede degradarse en dominios alejados de la distribucion de entrenamiento.
- No hay datos publicados de precision, recall, mAP ni latencia, por lo que no es posible evaluar su rendimiento en produccion a partir de la informacion disponible.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia de adopcion ni mantenimiento por parte de la comunidad.
- Requiere la biblioteca Meristax con soporte para LibreYOLO26; no se documentan alternativas de despliegue fuera de JAX.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-n
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
