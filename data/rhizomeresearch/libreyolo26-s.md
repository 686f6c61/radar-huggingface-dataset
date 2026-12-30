# RhizomeResearch/libreyolo26-s

## Resumen

`RhizomeResearch/libreyolo26-s` es una conversion a JAX/Equinox, publicada dentro del ecosistema Meristax, de los pesos del detector de objetos `LibreYOLO/LibreYOLO26s`. No es un modelo de lenguaje: es un modelo de vision por computador para deteccion de objetos que combina un backbone HGNetv2 con un cuello CSP-PAFPN y cabezas especificas de tarea con NMS por clase. El checkpoint contiene 9.251.316 parametros y acepta imagenes RGB de 3 x 640 x 640 en `float32`, con letterboxing en el rango [0, 1].

Su relevancia es de infraestructura mas que de rendimiento: permite ejecutar los pesos oficiales de LibreYOLO26 en JAX y Equinox, con verificacion de integridad SHA-256 de cada fichero descargado, carga directa en otra precision o dispositivo y soporte de `jax.vmap` para lotes. La conversion conserva estadisticas de batch sin fusionar y ramas auxiliares entrenables, lo que la hace adecuada para fine-tuning y para pipelines de investigacion en JAX.

La ficha se basa unicamente en los metadatos del Hub y en la model card del autor; no hay datos publicados de benchmarks, latencias ni requisitos de hardware en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos: backbone HGNetv2, cuello CSP-PAFPN y cabeza especifica de tarea con NMS por clase (familia LibreYOLO26) |
| Parametros totales | 9.251.316 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 3 x 640 x 640) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada del modelo upstream LibreYOLO26) |
| Formato de pesos | Safetensors, con layout de parametros JAX/Equinox |
| Libreria | meristax |
| Pipeline | object-detection |
| Tamano del checkpoint | 37,1 MB |
| Entrada | Tensor `x` de forma 3 x 640 x 640, `float32`, RGB con letterboxing en [0, 1] |
| Modelo base | LibreYOLO/LibreYOLO26s |
| Revision upstream | `1457a12306f7685184d8f9a0270efd595de1f7b7` |
| Checkpoint upstream | `LibreYOLO26s.pt`, SHA-256 `183c9d093c42d5725284bcf75d58907667f4683f7c7097f1aceab0921425b09d` |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con una cabeza especifica de tarea. Las tareas densas emplean un cuello CSP-PAFPN y NMS por clase. La familia cubre deteccion sobre COCO, segmentacion de instancias, estimacion de pose, deteccion orientada sobre DOTA, clasificacion sobre ImageNet y preentrenamiento con Objects365. En esta variante concreta, `libreyolo26_s`, la tarea es deteccion de objetos.

La conversion a Meristax traslada los pesos al layout de parametros de JAX/Equinox y los almacena en safetensors. Se conservan las estadisticas de batch sin fusionar y las ramas auxiliares entrenables, de modo que el modelo no es solo de inferencia: admite ajuste fino. El `config.json` incluye un registro de validacion con reproduccion en doble precision de la cabeza cruda, diferencias en `float32` y la deriva de fusion propia de PyTorch. Frente a la implementacion upstream, el error absoluto maximo registrado es 0,0138 y el error absoluto medio 0,000329. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO, que en un detector de objetos no aplican de forma directa.

## Capacidades

- Deteccion de objetos sobre imagenes RGB de 3 x 640 x 640 con letterboxing.
- Preprocesado integrado mediante `model.preprocessing.preprocess(rgb)` sobre arrays HWC `uint8`.
- Inferencia sobre un ejemplo sin lote; el batching se realiza con `jax.vmap`.
- Carga de pesos verificada por SHA-256 de cada fichero descargado.
- Carga directa en otra precision o en acelerador mediante los argumentos `dtype=` y `device=`.
- Conservacion de estadisticas de batch sin fusionar y ramas auxiliares entrenables, lo que permite fine-tuning.
- Compatibilidad con el ecosistema Meristax, biblioteca JAX/Equinox de modelos multimodales.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de objetos en pipelines de investigacion en JAX: el modelo se carga con `meristax.from_pretrained("RhizomeResearch/libreyolo26-s")` y se integra en codigo JAX existente sin depender de PyTorch, lo que simplifica el entrenamiento y la diferenciacion automatica.
- Fine-tuning sobre datasets propios: al conservar estadisticas de batch sin fusionar y ramas auxiliares entrenables, el checkpoint sirve como punto de partida para ajustar el detector a clases o dominios especificos.
- Procesado por lotes en acelerador: con `jax.vmap` y `device=` se puede ejecutar la inferencia sobre lotes de imagenes en GPU o TPU manteniendo el mismo codigo.
- Validacion de integridad en entornos regulados: la comprobacion SHA-256 de cada fichero descargado y el registro de validacion del `config.json` facilitan la trazabilidad de los pesos en despliegues con requisitos de auditoria.
- Reproduccion de resultados frente a PyTorch: el registro de validacion con errores maximos y medios permite comparar la salida de la conversion JAX con la implementacion upstream en tareas de control de calidad.
- Prototipado de sistemas de vision embebidos o de bajo coste: con 9,25 millones de parametros y un checkpoint de 37,1 MB, el modelo es ligero para pruebas de concepto de deteccion en tiempo real antes de escalar a variantes mayores.
- Base para tareas derivadas de la familia LibreYOLO26: el mismo backbone y cuello se reutilizan en segmentacion de instancias, pose, deteccion orientada o clasificacion, por lo que este checkpoint sirve como referencia para adaptar cabezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la comparacion de conversion frente a la implementacion upstream: error absoluto maximo de 0,0138 y error absoluto medio de 0,000329.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un checkpoint de 37,1 MB en `float32` ocupa aproximadamente 37 MB en memoria, a lo que hay que sumar activaciones y buffers de inferencia para entradas de 3 x 640 x 640.
- GPU recomendadas: no disponible. El modelo es compatible con aceleradores JAX (GPU o TPU) mediante el argumento `device=`.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint, aunque no hay datos oficiales de VRAM pico ni de latencia.
- Opciones de despliegue: la via documentada es Meristax en JAX/Equinox. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-s | 9.251.316 | 3 x 640 x 640 | Deteccion de objetos | Apache 2.0 | Hugging Face, via Meristax |
| LibreYOLO/LibreYOLO26s | No disponible | No disponible | Deteccion de objetos | Apache 2.0 | Hugging Face (upstream, PyTorch) |
| Otras variantes de la familia LibreYOLO26 | No disponible | No disponible | Deteccion, segmentacion, pose, clasificacion | Apache 2.0 | Repositorio LibreYOLO |

La comparativa relevante es frente al modelo upstream: mismo numero de parametros y misma licencia, con la diferencia de que esta version usa JAX/Equinox y safetensors en lugar de PyTorch. No hay datos en la informacion disponible para comparar con detectores de otras familias.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje: no admite prompts de texto ni tareas generativas.
- La entrada esta fijada a 3 x 640 x 640 con letterboxing en [0, 1]; no se documentan resoluciones alternativas.
- El modelo toma un ejemplo sin lote; el batching requiere `jax.vmap` de forma explicita.
- La licencia Apache 2.0 proviene del proyecto LibreYOLO26, no de Meristax (que usa MIT y Apache-2.0). Los terminos pueden cambiar upstream, por lo que conviene revisar la version vigente antes de uso comercial.
- Esta es una conversion independiente y no una release oficial de los autores upstream; no implica respaldo por su parte.
- No hay datos publicados de sesgos, tasas de alucinacion, precision por clase ni comportamiento en dominios distintos de COCO.
- No se dispone de informacion sobre cuantizacion, latencias ni requisitos de hardware, lo que limita la planificacion de despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-s
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
