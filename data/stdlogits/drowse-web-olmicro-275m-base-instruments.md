# stdlogits/drowse-web-olmicro-275m-base-instruments

## Resumen

drowse-web-olmicro-275m-base-instruments es un paquete de artefactos auxiliares (no un modelo entrenado de pesos completos) publicado por stdlogits para su modelo base Olmicro de 275 millones de parametros, orientado a la aplicacion web drowse.ai y a la ejecucion en navegador mediante WebGPU. El repositorio contiene las lentes R y S, que son ajustes propios de drowse sobre las activaciones del modelo: la lente R lee lo que un vector inclina al modelo a decir y la lente S que tokens de entrada parece haber leido, lo que convierte el paquete en una herramienta de interpretabilidad.

El paquete esta disenado para cargarse de forma opcional desde drowse.ai, que incluye un catalogo con revisiones inmutables y verificacion de digest SHA-256 de cada fichero. Segun la model card, estos packs se han movido al repositorio del modelo base (stdlogits/drowse-web-olmicro-275m-base) bajo el directorio `packs/`, y este repositorio se conserva solo para copias antiguas de drowse.ai abiertas antes del cambio. El tamano del repositorio es de 0,1 GB y no registra descargas en el momento de la consulta.

Su relevancia actual es acotada: se trata de artefactos de interpretabilidad empaquetados para un runtime concreto (WebGPU en navegador), con licencias mixtas por componente, y no de un modelo autonomo con pesos desplegables mediante frameworks habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete contiene matrices y estadisticas ajustadas sobre activaciones del modelo base Olmicro 275M) |
| Parametros totales | no disponible para el paquete; el modelo base asociado es Olmicro 275M (275 millones de parametros segun su denominacion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-artifact-licenses (licencias por componente, ver LICENSES.md) |
| Formato de pesos | no disponible (artefactos de navegador con matrices ajustadas y estadisticas; modelo base en el repositorio stdlogits/drowse-web-olmicro-275m-base) |

## Arquitectura y entrenamiento

El paquete no incluye un modelo entrenado desde cero, sino las lentes R y S, que son ajustes (fits) realizados por drowse sobre las activaciones de un modelo base de 275 millones de parametros llamado Olmicro. La lente R interpreta la direccion en que un vector de activacion condiciona la salida del modelo; la lente S estima que tokens de entrada han sido "leidos" por el modelo. Los ficheros contienen matrices ajustadas y estadisticas, no texto del corpus.

El ajuste se realizo sobre el dataset FineWeb-Edu (`sample-10BT`, revision 87f09149), segun indica la model card, y cada pack incluye un ATTRIBUTION.md y un manifest con el corpus exacto y su hash. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, su composicion completa, ni sobre el uso de RLHF o DPO.

## Capacidades

- Interpretabilidad de activaciones: inspeccion de la disposicion de un vector a influir en la salida (lente R).
- Trazabilidad de lectura de tokens: estimacion de que tokens de entrada han sido procesados por el modelo (lente S).
- Ejecucion en navegador: artefactos pensados para cargarse en drowse.ai sobre WebGPU.
- Instalacion gestionada: descarga mediante catalogo con revision inmutable y verificacion de SHA-256 por fichero.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes o multilingues inherentes a este paquete.
- No se documenta ningun modo especial (thinking, audio, etc.).

## Casos de uso

- Auditoria de interpretabilidad en el navegador: usar drowse.ai para visualizar sobre las activaciones del modelo Olmicro 275M que direccion impulsa una salida concreta (lente R) y que tokens se han "leido" (lente S), sin salir del entorno WebGPU del cliente.
- Educacion e investigacion introductoria: analizar de forma interactiva como un transformer pequeño de 275M procesa texto, aprovechando el runtime en navegador para evitar configuracion de servidores.
- Reproducibilidad de analisis de activaciones: verificar el hash del corpus (FineWeb-Edu sample-10BT, revision 87f09149) y de los ficheros descargados mediante el manifest y el catalogo de drowse.ai.
- Depuracion de prompt en aplicaciones integradas con drowse.ai: comprobar con la lente S por que un prompt produce una respuesta inesperada, identificando los tokens que el modelo parece haber leido.
- Conservacion de copias antiguas de la aplicacion: mantener este repositorio para instancias de drowse.ai abiertas antes del traslado de los packs al repositorio del modelo base, asegurando que las revisiones antiguas siguen resolviendo.
- Analisis de sesgos y comportamiento en modelos pequenos: examinar direcciones de activacion para estudiar disposicion a generar cierto tipo de salida, siempre que las restricciones de la licencia mixta lo permitan.
- Integracion en pipelines de evaluacion de interpretabilidad para modelos de 275M, sirviendo como referencia junto al modelo base Olmicro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el paquete; depende del modelo base Olmicro 275M y de su cuantizacion, que no se documenta.
- GPU recomendadas: no disponible; el paquete esta pensado para ejecucion en navegador mediante WebGPU, lo que requiere un navegador con soporte WebGPU y una GPU compatible.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del modelo base (275M) y el tamano del repositorio (0,1 GB), pero no se confirma con datos del autor.
- Opciones de despliegue: instalacion mediante drowse.ai (catalogo con revisiones inmutables y verificacion SHA-256); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han descrito en la informacion proporcionada modelos comparables de interpretabilidad empaquetados para WebGPU.

## Limitaciones y advertencias

- Este repositorio contiene artefactos auxiliares (lentes R y S) y no es un modelo de pesos completos desplegable de forma autonoma.
- Los packs se han movido al repositorio stdlogits/drowse-web-olmicro-275m-base bajo `packs/`; este repositorio se conserva solo por compatibilidad con copias antiguas de drowse.ai.
- Licencia mixta (`mixed-artifact-licenses`): las condiciones varian por componente y deben revisarse en LICENSES.md antes de cualquier uso comercial.
- No se documentan idiomas soportados, longitud de contexto, cuantizaciones ni datos de rendimiento; no es posible estimar calidad, sesgos ni latencia a partir de la informacion disponible.
- Los ficheros contienen matrices ajustadas y estadisticas, no texto del corpus FineWeb-Edu; aun asi, conviene revisar la atribucion y los terminos del dataset antes de redistribuir.
- La verificacion de integridad depende de que la instalacion se realice mediante drowse.ai con su catalogo y comprobacion SHA-256; descargas manuales no garantizan la misma trazabilidad.
- No se conocen sesgos especificos ni tasas de alucinacion; no se dispone de evaluaciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base-instruments
- Modelo base y packs: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base-instruments/blob/main/LICENSES.md
- Aplicacion web: https://drowse.ai
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
