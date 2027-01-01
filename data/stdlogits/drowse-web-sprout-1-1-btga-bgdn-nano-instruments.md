# stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments

## Resumen

`drowse-web-sprout-1.1-btga-bgdn-nano-instruments` es un repositorio de artefactos auxiliares publicado por el usuario stdlogits bajo el identificador de modelo `drowse-web-sprout-1.1-btga-bgdn-nano`. No es en si un modelo de lenguaje entrenado, sino un paquete de instrumentos de interpretabilidad ("R lens" y "S lens") que la aplicacion web drowse.ai carga de forma opcional para inspeccionar las activaciones del modelo `drowse-web-sprout-1.1-btga-bgdn-nano`.

El paquete contiene matrices y estadisticas ajustadas por drowse sobre activaciones del modelo, entrenadas a partir del corpus FineWeb-Edu (`sample-10BT`, revision `87f09149`). La R lens estima a que esta inclinado el modelo a responder dado un vector de activacion; la S lens estima que tokens de entrada parecen haber sido "leidos" por el modelo. Los packs no contienen texto del corpus, solo artefactos numericos.

Su relevancia es acotada: se trata de un repositorio de instrumentos para una aplicacion concreta (drowse.ai, entorno WebGPU en navegador), mantenido por compatibilidad con copias antiguas de la aplicacion, ya que los packs se han movido al repositorio principal del modelo. El tamano del repositorio es de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene instrumentos de interpretabilidad, no pesos de un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (mixed-artifact-licenses; ver LICENSES.md) |
| Formato de pesos | no disponible (artefactos de matrices y estadisticas; no se especifica formato) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo subyacente (`drowse-web-sprout-1.1-btga-bgdn-nano`), solo los instrumentos derivados de sus activaciones. Las R lens y S lens son ajustes propios de drowse sobre las activaciones del modelo, entrenados con FineWeb-Edu (`sample-10BT`, revision `87f09149`). Cada pack incluye un `ATTRIBUTION.md` que acredita el corpus y un manifiesto que registra el corpus exacto y su hash.

Los artefactos estan pensados para ejecutarse en el navegador mediante WebGPU, dentro de la aplicacion drowse.ai. La aplicacion instala los packs a traves de su catalogo, que fija cada descarga a una revision inmutable del repositorio y verifica el digest SHA-256 de cada archivo. No se especifican detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO) para el modelo base ni para los instrumentos.

## Capacidades

- Inspeccion de activaciones del modelo `drowse-web-sprout-1.1-btga-bgdn-nano` mediante dos lentes: R lens (inclinacion del modelo a decir algo dado un vector) y S lens (tokens de entrada que el modelo parece haber leido).
- Integracion con drowse.ai en navegador mediante WebGPU.
- Carga opcional desde el catalogo de la aplicacion, con verificacion de integridad por SHA-256.
- Compatibilidad con copias de drowse.ai abiertas antes del traslado de los packs al repositorio principal.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes en este repositorio.

## Casos de uso

- Inspeccion de interpretabilidad en navegador: un investigador abre drowse.ai, carga los packs R y S y examina que tokens de entrada parecen haber sido leidos por el modelo y que disposicion tiene a responder ante un vector de activacion concreto.
- Analisis de comportamiento del modelo `drowse-web-sprout-1.1-btga-bgdn-nano` sin infraestructura de servidor: al ejecutarse en WebGPU dentro del navegador, permite explorar activaciones en equipos cliente sin GPU dedicada en servidor.
- Reproduccion de experimentos previos: las copias de drowse.ai anteriores al traslado de los packs al repositorio principal pueden seguir cargando estos instrumentos desde este repositorio.
- Auditoria de integridad de artefactos: el catalogo de drowse.ai fija cada descarga a una revision inmutable y verifica el SHA-256 de cada archivo, lo que permite validar que los packs no han sido alterados.
- Trazabilidad de datos de entrenamiento: los manifiestos y `ATTRIBUTION.md` permiten auditar el corpus (FineWeb-Edu, `sample-10BT`, revision `87f09149`) y su hash asociado a cada pack.
- Investigacion educativa sobre lentes de interpretabilidad: el par R/S sirve como ejemplo practico de dos vistas complementarias (disposicion a responder y tokens leidos) aplicadas a las activaciones de un modelo pequeno en un entorno web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los packs son artefactos de matrices y estadisticas (0,3 GB en total) pensados para ejecutarse en WebGPU en el navegador, no para inferencia de un modelo de lenguaje completo.
- GPU recomendadas: no disponible. Requiere un navegador con soporte de WebGPU.
- Cabe en GPU de consumo: no disponible; la ejecucion es en navegador, por lo que depende de la GPU del cliente y del soporte WebGPU.
- Opciones de despliegue: drowse.ai (catalogo de la aplicacion con descarga verificada por SHA-256). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos o paquetes comparables de instrumentos de interpretabilidad para navegador.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo de lenguaje con pesos ni pipeline definido (`pipeline: no disponible`); es un paquete de instrumentos de interpretabilidad.
- El repositorio se mantiene solo por compatibilidad con copias antiguas de drowse.ai; los packs se han movido al repositorio `stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano`, bajo `packs/`.
- La licencia es mixta y se aplica por componente (`mixed-artifact-licenses`); es necesario revisar `LICENSES.md` antes de cualquier uso, incluido el comercial.
- No se documentan idiomas soportados ni el comportamiento linguistico del modelo base.
- Los artefactos se instalan a traves de drowse.ai; no se documenta un metodo de uso fuera de esa aplicacion.
- Al ejecutarse en navegador via WebGPU, la disponibilidad depende del soporte WebGPU del navegador y del hardware del cliente.
- No hay informacion sobre sesgos, riesgo de alucinacion ni rendimiento del modelo base en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments
- Repositorio principal del modelo con los packs: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
