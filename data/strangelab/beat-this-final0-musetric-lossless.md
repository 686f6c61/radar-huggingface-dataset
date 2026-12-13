# strangelab/beat-this-final0-musetric-lossless

## Resumen

Este repositorio no contiene un modelo de lenguaje ni un modelo de audio nuevo, sino un archivo de distribucion (paquete tar.xz) que empaqueta los tres ficheros del modelo de seguimiento de pulso y compas "Beat This! final0" tal y como los consume la aplicacion Musetric. El modelo subyacente es `musetric/beat-this-onnx`, un export ONNX del modelo Beat This! desarrollado por el grupo de investigacion en music information retrieval de la JKU Linz (CPJKU). El paquete lo publica el usuario `strangelab` con el objetivo de reducir el peso de la primera descarga de la aplicacion.

El problema que resuelve es puramente de transferencia: la aplicacion Musetric descarga 190,91 MB de ficheros de modelo (grafo ONNX, banco de filtros mel y configuracion) en la primera ejecucion. Este archivo comprimido ocupa 89,81 MB y, al extraerse, reproduce esos mismos 190,91 MB byte a byte, con lo que se ahorra un 53,0 % del ancho de banda inicial. No modifica el grafo, las predicciones ni el coste de inferencia.

Es relevante para quienes despliegan Musetric en entornos con ancho de banda limitado o automatizan instalaciones, pero no aporta ninguna mejora de calidad sobre el modelo original. La licencia declarada es MIT y el tamano del repositorio es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo subyacente ONNX de seguimiento de pulso y compas (Beat This!); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio); no disponible el tamano de ventana de entrada |
| Tipos de cuantizacion | no disponible; el paquete distribuye el grafo ONNX original sin recuantizar |
| Idiomas soportados | no aplica (audio); no disponible |
| Licencia | MIT (se incluyen los dos avisos MIT, del modelo original y del empaquetado) |
| Formato de pesos | ONNX (`beat_this.onnx`) dentro de un archivo `beat-this-musetric.tar.xz`; incluye banco de filtros mel y configuracion |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de distribucion, no a un entrenamiento. El modelo subyacente, Beat This! final0, fue entrenado por los investigadores de CPJKU (JKU Linz) para deteccion de beats y downbeats, y Musetric lo exporto a ONNX para ejecutarlo en WebGPU dentro de Chrome. El paquete de `strangelab` no reentrena ni modifica pesos: conserva el grafo, el banco de filtros mel y la configuracion con los mismos hashes SHA-256 fijados por Musetric en su pin de runtime.

La innovacion tecnica del paquete es la compresion sin perdida del conjunto de ficheros. El archivo tiene SHA-256 `ddc2aa610bfe99f20d8ef52e87e8c16e849898727cfef6071c75b9718ddf2898`; la extraccion en un directorio vacio tardo unos siete segundos en un Apple M4. No hay datos en la informacion disponible sobre el numero de tokens, la composicion del dataset de audio ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Seguimiento de pulso (beat tracking) sobre audio musical.
- Seguimiento de compas (downbeat tracking), es decir, identificacion del primer tiempo de cada compas.
- Inferencia offline mediante ONNX, sin dependencia de red una vez extraidos los ficheros.
- Ejecucion en el motor WebGPU de Chrome a traves de Musetric, y en el cargador nativo en Rust de la aplicacion.
- Reproduccion de las marcas temporales de beat y downbeat del modelo original: en tres grabaciones de 25, 46 y 120 segundos el motor WebGPU de Musetric reprodujo todas las marcas del modelo de referencia.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso; es un clasificador de audio.

## Casos de uso

- Instalacion de Musetric con ancho de banda limitado: descargar el archivo de 89,81 MB en lugar de los 190,91 MB habituales y extraerlo en el directorio de modelos de la aplicacion, con un ahorro del 53,0 % en la primera transferencia.
- Aprovisionamiento automatizado de escritorios: incluir el archivo en una imagen o script de instalacion para que la aplicacion arranque con la cache de modelos ya poblada y verificada por hashes.
- Despliegue en macOS: seguir los pasos de la model card (`hf download` y `tar -xJkf` hacia `~/Library/Application Support/Musetric/models`) para dejar el grafo en la ruta `models/beat-this-onnx/beat_this.onnx`.
- Despliegue en Linux y Windows: extraer en `${XDG_DATA_HOME:-$HOME/.local/share}/Musetric/models` o en `%LOCALAPPDATA%\Musetric\models` con un extractor compatible con XZ.
- Verificacion de integridad en pipelines: comprobar el SHA-256 del archivo y los hashes de los tres ficheros extraidos antes de permitir que la aplicacion los cargue.
- Analisis de ritmo en produccion musical o edicion: usar Musetric con este paquete para obtener marcas de beat y downbeat en grabaciones cortas o medias, con el mismo comportamiento que el modelo original.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones de instalacion e integridad, no de calidad del modelo. Se reproducen tal cual:

| Metrica | Valor |
|---|---|
| Primera transferencia comprimida (MB) | 89,81 |
| Ficheros extraidos (MB) | 190,91 |
| Ficheros extraidos identicos byte a byte al original | 3 de 3 |
| Primera transferencia de referencia (MB) | 190,91 |
| Ahorro en la primera transferencia | 101,10 MB (53,0 %) |
| Tiempo de extraccion en directorio vacio (Apple M4) | ~7 segundos |

No se han publicado resultados de benchmarks de calidad (F-measure de beat o downbeat, por ejemplo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en WebGPU o en el cargador nativo de Musetric, no se documenta consumo de memoria.
- GPU recomendadas: no disponible; el motor WebGPU de Chrome es el entorno validado.
- Cabe en GPU de consumo: no hay datos que lo confirmen o lo descarten.
- Espacio en disco: reservar espacio para el archivo comprimido y para los 190,91 MB de ficheros extraidos durante la instalacion.
- Opciones de despliegue: extraccion manual con `tar` y XZ, carga mediante el cargador de cache nativo en Rust de Musetric o su motor WebGPU en Chrome. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Tamano de descarga | Licencia | Uso |
|---|---|---|---|---|
| `strangelab/beat-this-final0-musetric-lossless` | Archivo comprimido con los 3 ficheros de Musetric | 89,81 MB | MIT | Instalacion offline en Musetric |
| `musetric/beat-this-onnx` (revision fijada) | Grafo ONNX, banco mel y configuracion sin comprimir | 190,91 MB | MIT | Runtime de Musetric |
| Beat This! original (CPJKU) | Modelo de investigacion para beat y downbeat tracking | no disponible | MIT | Investigacion y referencia |

La comparativa se limita al empaquetado y la distribucion; no hay datos de calidad comparada entre alternativas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo nuevo: no mejora predicciones, latencia ni calidad respecto a `musetric/beat-this-onnx`; solo reduce el tamano de la primera descarga.
- El ahorro es de bytes de descarga, no de espacio instalado: tras extraer, se ocupan los mismos 190,91 MB.
- La evidencia de verificacion cubre macOS; las rutas de Windows y Linux provienen de la documentacion de la aplicacion, no de pruebas recogidas en la model card.
- La compatibilidad depende del pin de runtime de Musetric: una futura version de la aplicacion puede fijar ficheros distintos y dejar de aceptar este paquete.
- Hay que cerrar la aplicacion antes de extraer y usar un directorio de cache limpio.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`) y miden integridad de ficheros, no rendimiento del modelo.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma del modelo original en la documentacion disponible; al ser un modelo de audio, esos riesgos no aplican del mismo modo.
- La licencia MIT permite uso comercial, pero se deben conservar los dos avisos MIT incluidos en el archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/beat-this-final0-musetric-lossless
- Modelo base en Hugging Face: https://huggingface.co/musetric/beat-this-onnx
- Revision fijada del modelo base: https://huggingface.co/musetric/beat-this-onnx/tree/25308706dda545c0d5950065bb0604ad71bcf1f5
- Pin de runtime de Musetric: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/packages/ai/src/runtime/rhythm/pin.json
- Directorios de datos de escritorio de Musetric: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/packages/app/readme.md#data
- Verificacion de cache de la aplicacion: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/packages/server/crates/gpu/src/cache.rs#L303
- Modelo y autores originales (CPJKU): https://github.com/CPJKU/beat_this
- Avisos de terceros de Musetric: https://github.com/popelenkow/musetric/blob/3009c082df39a533a327b527c7885bc239d19f3f/thirdPartyNotices.md
- Mediciones y limitaciones de Strange Lab: https://huggingface.co/strangelab/beat-this-final0-musetric-lossless/blob/74b56add4e36bd3d7e154baaf960fa5ef04589a1/README.md
