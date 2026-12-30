# RhizomeResearch/libreyolo26-m-seg

## Resumen

LibreYOLO26-m-seg es un modelo de segmentacion de instancias en imagenes, versionado para la libreria Meristax por RhizomeResearch a partir de los pesos originales de LibreYOLO/LibreYOLO26m-seg. Emplea un backbone HGNetv2 con cuello CSP-PAFPN y una cabeza especifica de segmentacion con NMS por clase, y cuenta con 13.523.143 parametros almacenados en safetensors en un repositorio de 0,1 GB (54,2 MB de pesos).

El modelo resuelve tareas de vision por computador densas (segmentacion de instancias) sobre entradas RGB de 3 x 640 x 640 en float32 con letterbox normalizado a [0, 1]. Su relevancia radica en ser una conversion independiente a JAX/Equinox que preserva estadisticas de batch sin fusionar y ramas auxiliares entrenables, con validacion numerica frente a la implementacion original de PyTorch (error absoluto maximo de 0,00598 y error absoluto medio de 0,000176).

La ficha corresponde a un modelo recien publicado (creado el 30 de diciembre de 2026), sin descargas ni likes registrados, con licencia Apache 2.0 heredada del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone HGNetv2 con cuello CSP-PAFPN y cabeza especifica de tarea (segmentacion de instancias), NMS por clase |
| Parametros totales | 13.523.143 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 3 x 640 x 640) |
| Tipos de cuantizacion | no disponible (pesos en float32 segun la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout JAX/Equinox, libreria meristax) |
| Pipeline | image-segmentation |
| Tamano del repositorio | 0,1 GB (pesos de 54,2 MB) |
| Entrada | 3 x 640 x 640, float32, RGB con letterbox en [0, 1] |
| Modelo base | LibreYOLO/LibreYOLO26m-seg |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con una cabeza especifica por tarea. Para tareas densas utiliza un cuello CSP-PAFPN y aplica NMS por clase en la salida. La familia incluye variantes de deteccion COCO, segmentacion de instancias, pose, deteccion orientada DOTA, clasificacion ImageNet y preentrenamiento con Objects365.

Esta conversion a Meristax (libreria JAX/Equinox de modelos multimodales) transforma los pesos al layout de parametros de la libreria y los almacena en safetensors. La conversion preserva las estadisticas de batch sin fusionar y las ramas auxiliares entrenables. El archivo `config.json` incluye un registro de validacion con reproduccion de la cabeza en doble precision y diferencias en float32, junto con la deriva de fusion propia de PyTorch. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de tecnicas de ajuste como RLHF/DPO) no estan disponibles en la informacion proporcionada, ya que se trata de un modelo de vision puro.

## Capacidades

- Segmentacion de instancias en imagenes RGB de 640 x 640 con backbone HGNetv2.
- Deteccion de objetos integrada en el pipeline de segmentacion (cabeza densa con NMS por clase).
- Preprocesamiento incluido en la libreria (`model.preprocessing.preprocess(rgb)` sobre arrays HWC uint8 RGB).
- Ejecucion en JAX con soporte de `jax.vmap` para procesar lotes de ejemplos individuales.
- Carga de pesos con verificacion de digest SHA-256 de cada archivo descargado.
- Conversion de precision y dispositivo al cargar (`dtype=` y `device=`) para aceleradores.
- No dispone de capacidades de generacion de texto, razonamiento, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de vision por computador.

## Casos de uso

- Segmentacion de instancias en produccion: el modelo procesa imagenes RGB de 640 x 640 y devuelve mascaras por clase con NMS por clase, adecuado para pipelines de conteo y localizacion de objetos en lotes mediante `jax.vmap`.
- Analisis de imagenes aerea o satelital: los modelos de la familia cubren deteccion orientada DOTA, lo que permite localizar objetos con orientacion arbitraria en escenas de teledeteccion.
- Automatizacion de control de calidad industrial: con entradas de 640 x 640 y 13,5 millones de parametros, es viable integrarlo en inspeccion visual en linea de piezas o productos.
- Estimacion de conteo en imagenes medicas o biologicas: la segmentacion de instancias permite contar celulas u objetos segmentados de forma individual, aunque se recomienda validar sobre el dominio concreto al no estar documentado su entrenamiento en ese area.
- Punto de partida para fine-tuning: al ser un modelo Apache 2.0 con ramas auxiliares entrenables preservadas, sirve como base para reentrenar sobre un dataset propio de segmentacion en JAX/Equinox.
- Investigacion comparativa de conversiones JAX/PyTorch: su registro de validacion con replay en doble precision y error numerico lo convierte en referencia para medir la deriva de fusion al convertir modelos de vision a JAX.
- Integracion en aplicaciones de vision con JAX: la carga directa a precisión y dispositivo alternativos (`dtype=`, `device=`) facilita desplegarlo en aceleradores TPU/GPU dentro de ecosistemas JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de rendimiento documentado es la fidelidad numerica de la conversion frente a la implementacion upstream de PyTorch: error absoluto maximo de 0,00598 y error absoluto medio de 0,000176.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 13,5 millones de parametros en float32, los pesos ocupan aproximadamente 54,2 MB; el resto de la memoria depende de las activaciones a resolucion 640 x 640.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un modelo JAX/Equinox, es compatible con aceleradores GPUs y TPUs de JAX.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano de pesos (54,2 MB) sugiere que si, pero no hay estimacion publicada de VRAM total.
- Opciones de despliegue: libreria Meristax (JAX/Equinox) mediante `meristax.from_pretrained("RhizomeResearch/libreyolo26-m-seg")` o `libreyolo26_m_seg(pretrained=True)`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/libreyolo26-m-seg | 13.523.143 | 3 x 640 x 640 | Apache 2.0 | Hugging Face, revision recien creada |
| LibreYOLO/LibreYOLO26m-seg | no disponible | 3 x 640 x 640 (modelo base) | Apache 2.0 | Hugging Face, revision `ec7536494e2ba6c50623b97331bbf9b7cc9f7782` |

No se dispone de informacion sobre otros modelos comparables de segmentacion de instancias en la informacion proporcionada. El modelo comparable mas directo es su base upstream, con el que comparte arquitectura y licencia; la diferencia principal es el formato de pesos (JAX/Equinox en safetensors frente al checkpoint PyTorch original `LibreYOLO26m-seg.pt`).

## Limitaciones y advertencias

- Alucinacion y sesgos: no hay informacion disponible sobre sesgos del dataset de entrenamiento ni sobre comportamiento en dominios fuera de distribucion.
- Entrada fija: el modelo espera imagenes de 3 x 640 x 640 con letterbox, por lo que imagenes de otras resoluciones requieren preprocesamiento.
- Modelo exclusivamente de vision: no procesa texto ni idiomas, y no ofrece capacidades de generacion o razonamiento.
- Licencia: hereda Apache 2.0 de LibreYOLO26, no las licencias MIT y Apache-2.0 de Meristax. El repositorio incluye `LICENSE` y `NOTICE` como instantanea de los terminos upstream, que pueden cambiar; se recomienda consultar la version vigente del enlace antes de uso comercial.
- Conversion independiente: no es una publicacion oficial de los autores de LibreYOLO26 y no implica su respaldo.
- Fidelidad numerica: la conversion tiene diferencias medibles frente a PyTorch (error absoluto maximo 0,00598), aceptables pero relevantes si se comparan salidas exactas entre implementaciones.
- Estado de publicacion: el repositorio se creo el 30 de diciembre de 2026, con 0 descargas y 0 likes; no hay evidencia de validacion por terceros ni de uso en produccion.
- Sin benchmarks publicados: no se dispone de resultados COCO u otros que permitan evaluar su precision frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-m-seg
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26m-seg
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper de LibreYOLO26 (DOI): https://doi.org/10.5281/zenodo.25725781
- Licencia upstream Apache 2.0: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Cita BibTeX: Ceccon, Xuban. LibreYOLO26, 2026, doi:10.5281/zenodo.25725781.
