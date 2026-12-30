# RhizomeResearch/libreyolo26-l-obb

## Resumen

`libreyolo26-l-obb` es la conversion a JAX/Equinox, publicada por RhizomeResearch bajo la libreria Meristax, de los pesos de deteccion orientada de objetos (OBB) de LibreYOLO26. El modelo original lo desarrolla LibreYOLO y esta pensado para localizar objetos mediante cajas delimitadoras rotadas, una tarea habitual en imagenes aereas y remotas (por ejemplo, el conjunto DOTA). La arquitectura combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza especifica de tarea con NMS por clase, tal como describe la model card del repositorio.

La relevancia de esta ficha es doble: por un lado, ofrece pesos de deteccion orientada en un formato alternativo (safetensors con parametros organizados para JAX/Equinox) con un proceso de validacion documentado frente a la implementacion de referencia en PyTorch (error absoluto maximo de 0,00239 y error absoluto medio de 3,41e-05); por otro, es un paquete de 129,2 MB y una licencia Apache 2.0 heredada del proyecto original, sin restricciones adicionales a la vista. No hay informacion sobre tareas de generacion de texto, contexto o idiomas: es un modelo puramente de vision.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026, por lo que se trata de un artefacto reciente y poco adoptado. Se recomienda evaluar la estabilidad de la libreria Meristax antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 + cuello CSP-PAFPN + cabeza de deteccion orientada (OBB) con NMS por clase |
| Parametros totales | 32.264.674 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 3 x 1024 x 1024) |
| Tipos de cuantizacion | no disponible (pesos en float32; la libreria permite cargar con otro `dtype`) |
| Idiomas soportados | no aplica (vision; no hay idiomas indicados) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Modulo de entrada | Imagen RGB, forma 3 x 1024 x 1024, float32, letterbox en [0, 1] |
| Libreria de ejecucion | Meristax (JAX/Equinox) |
| Modelo base | LibreYOLO/LibreYOLO26l-obb (revision `93c4dadba8ea92166f5f941806c43f0260d9eb30`, checkpoint `LibreYOLO26l-obb.pt`) |
| Tamano del repositorio | 0,1 GB (pesos de 129,2 MB) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de la familia LibreYOLO26: un backbone HGNetv2 que extrae caracteristicas multiescala, un cuello CSP-PAFPN que fusiona esas escalas y una cabeza especifica de tarea. Para las tareas densas, la model card indica que se emplea NMS por clase. En esta variante la cabeza es de deteccion orientada (OBB), orientada a cajas rotadas, y la familia incluye ademas deteccion COCO, segmentacion de instancias, pose, clasificacion ImageNet y preentrenamiento con Objects365. La conversion conserva las estadisticas de lote sin fusionar y las ramas auxiliares entrenables.

La model card no detalla el numero de tokens ni la composicion exacta del conjunto de entrenamiento, ni si hubo RLHF/DPO (un esquema propio de modelos de lenguaje). Lo que si se documenta es el proceso de conversion y validacion: los pesos se transformaron al layout de parametros JAX/Equinox y se compararon las salidas con la implementacion original en PyTorch, obteniendo un error absoluto maximo de 0,00239 y un error absoluto medio de 3,41e-05, junto con deriva de fusion de PyTorch y reproduccion de cabeza cruda en doble precision. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint.

## Capacidades

- Deteccion orientada de objetos (OBB): devuelve cajas delimitadoras rotadas, adecuadas para objetos con orientacion en imagenes aereas o de satelite.
- Deteccion multiescala gracias al cuello CSP-PAFPN, con NMS por clase en la salida.
- Procesamiento de entrada con preprocesado propio (`model.preprocessing.preprocess(rgb)`) para imagenes RGB en formato HWC uint8.
- Ejecucion sobre JAX/Equinox con `jax.vmap` para lotes y seleccion de `dtype` y `device` al cargar.
- Capacidades de segmentacion, pose, clasificacion o preentrenamiento Objects365: no en este checkpoint concreto, pero forman parte de la familia LibreYOLO26.
- Tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision generativa o audio: no aplica o no disponible (es un detector de imagenes).

## Casos de uso

- Deteccion de objetos en imagenes aereas y de satelite: el modelo esta disenado para cajas rotadas (OBB), por lo que se emplea con imagenes de teledeteccion (por ejemplo, DOTA) para localizar barcos, aviones o edificios con orientacion, algo que un detector de cajas alineadas a ejes no resuelve bien.
- Inventario de flotas y logistica: localizar vehiculos o contenedores en imagenes de dron o camaras elevadas, aprovechando la salida de cajas rotadas para medir orientacion y ocupacion.
- Analisis de infraestructura agricola o industrial: inspeccion de instalaciones en imagenes de satelite, con la entrada estandarizada 3 x 1024 x 1024 que facilita preprocesar lotes heterogeneos.
- Integracion en pipelines JAX/Equinox: si el resto del sistema ya usa JAX (entrenamiento, simulacion, inferencia acelerada), cargar los pesos con `meristax.from_pretrained` y ejecutar con `jax.vmap` evita mantener un segundo stack de ejecucion.
- Investigacion y reproduccion de experimentos: los pesos conservan las estadisticas de lote sin fusionar y las ramas auxiliares, lo que resulta util para estudiar derivas numericas o replicar fidelidad frente a PyTorch (error maximo documentado de 0,00239).
- Base para ajuste fino (finetune): con 32,3 M de parametros, 129,2 MB de pesos y licencia Apache 2.0, es una base razonable para adaptar la deteccion orientada a un dominio propio (por ejemplo, un tipo concreto de dron o de cultivo) y redistribuir el resultado.
- Prototipado con recursos limitados: el tamano del checkpoint permite cargarlo en una GPU consumer si la libreria JAX permite ejecutar en ese hardware, aunque no hay datos de VRAM en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad documentada es la fidelidad de la conversion frente a la implementacion original en PyTorch: error absoluto maximo de 0,00239 y error absoluto medio de 3,41e-05. No se indican valores de mAP, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia aritmetica, 32,26 M de parametros en float32 ocupan unos 129 MB de pesos, lo que deja el cuello de botella en las activaciones y en la aplicacion de NMS con la entrada 3 x 1024 x 1024.
- GPU recomendadas: no disponible (la model card no especifica GPU probadas).
- GPU consumer: no se confirma compatibilidad; depende del soporte de Meristax/JAX en el dispositivo elegido, que no se detalla en la informacion disponible.
- Opciones de despliegue: Meristax (JAX/Equinox), con carga mediante `meristax.from_pretrained("RhizomeResearch/libreyolo26-l-obb")` o el constructor `libreyolo26_l_obb(pretrained=True)`; ejecucion en lote con `jax.vmap`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje).
- Latencia y throughput: no disponible.
- Nota de entorno: el modelo acepta un unico ejemplo sin lote; el procesamiento en lotes se hace con `jax.vmap`. La carga verifica cada archivo descargado contra su digest SHA-256.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de alternativas comparables, por lo que la comparacion se limita a caracteristicas conocidas y marcadas como no disponibles donde falten datos.

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-l-obb | 32,26 M | Imagen 3 x 1024 x 1024 | Deteccion orientada (OBB) | Apache 2.0 | HF, 0 descargas, safetensors/JAX-Equinox |
| LibreYOLO/LibreYOLO26l-obb | no disponible (checkpoint origen `LibreYOLO26l-obb.pt`) | no disponible | Deteccion orientada (OBB) | Apache 2.0 | HF, pesos PyTorch, es el modelo base |
| Otras variantes de la familia LibreYOLO26 (deteccion COCO, segmentacion, pose, clasificacion) | no disponible | no disponible | Otras tareas de vision | Apache 2.0 | HF / repositorio LibreYOLO26 |
| Alternativas de deteccion orientada de otros proyectos (por ejemplo, modelos orientados tipo YOLO o DETR) | no disponible | no disponible | Deteccion orientada (OBB) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos de dominio ni de composicion de la imagen; en un modelo entrenado con datos de teledeteccion el riesgo de sesgo geografico o de iluminacion es plausible, pero no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en deteccion el riesgo equivalente son falsos positivos o cajas mal orientadas, sin datos de mAP publicados que permitan estimarlo.
- Limitaciones de entrada: la entrada es RGB en HWC uint8 y solo se pinta en el espacio de estados lo que se documenta: un ejemplo sin lote; para lotes hay que usar `jax.vmap`. La resolucion fija de 1024 x 1024 con letterbox puede perder detalle en imagenes de gran formato si no se trocea.
- Licencia: Apache 2.0 de LibreYOLO26, no la licencia propia de Meristax (MIT y Apache-2.0). El archivo `LICENSE` del repositorio es una instantanea de los terminos del proyecto original, e indica que es una conversion independiente, no una publicacion oficial del autor original; no se implica endoso. Los terminos pueden cambiar aguas arriba, por lo que conviene revisar la version enlazada antes de su uso.
- Caveat de madurez: 0 descargas y 0 likes en el momento de la consulta, creado el 30 de diciembre de 2026; no hay evidencia comunitaria de uso en produccion.
- Dependencia de Meristax: el modelo requiere la libreria Meristax y su soporte de LibreYOLO26; sin ella no hay una ruta de ejecucion documentada en la informacion disponible.
- Datos de ejecucion: no se documentan GPU probadas, VRAM consumida, latencia ni throughput, lo que impide dimensionar infraestructura con datos fiables.

## Enlaces

- Repositorio de pesos: https://huggingface.co/RhizomeResearch/libreyolo26-l-obb
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper: https://doi.org/10.5281/zenodo.25725781
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 en el repositorio original: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
