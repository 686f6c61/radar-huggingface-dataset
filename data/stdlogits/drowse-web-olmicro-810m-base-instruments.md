# stdlogits/drowse-web-olmicro-810m-base-instruments

## Resumen

`drowse-web-olmicro-810m-base-instruments` es un repositorio de artefactos auxiliares ("packs") para el modelo `stdlogits/drowse-web-olmicro-810m-base`, un modelo de 810 millones de parametros base disenado para ejecutarse en navegador mediante WebGPU dentro de la aplicacion drowse.ai. Lo publica el usuario `stdlogits` y su funcion no es la inferencia de texto en si, sino el analisis de interpretabilidad: contiene lentes ("R lens" y "S lens") ajustadas por drowse sobre las activaciones del modelo base.

La R lens lee que disposicion tiene un vector a hacer decir al modelo, mientras que la S lens indica que tokens de entrada parece haber leido el modelo. Ambas se ajustaron sobre el corpus FineWeb-Edu (muestra `sample-10BT`, revision `87f09149`) y se distribuyen como matrices y estadisticas, no como texto del corpus. El repositorio ocupa aproximadamente 0,3 GB en disco.

El repositorio se mantiene por compatibilidad con copias de drowse.ai abiertas antes de que los packs se trasladasen a la carpeta `packs/` del repositorio del modelo base (`stdlogits/drowse-web-olmicro-810m-base`). Es relevante ahora porque ilustra un patron emergente de distribucion de modelos: pesos y artefactos de interpretabilidad separados, verificados por SHA-256 y consumidos directamente desde el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos de interpretabilidad para el modelo base Olmicro 810M; la arquitectura del modelo base no se detalla en la informacion disponible) |
| Parametros totales | 810M (corresponden al modelo base `drowse-web-olmicro-810m-base`; el repositorio aloja matrices y estadisticas ajustadas, no pesos) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencia "other"; se aplica por componente segun `LICENSES.md`) |
| Formato de pesos | Artefactos binarios de matrices y estadisticas para WebGPU; los pesos del modelo base residen en otro repositorio |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de extremo a extremo, sino dos packs de artefactos derivados del modelo base `stdlogits/drowse-web-olmicro-810m-base`: la R lens, que interpreta la disposicion de un vector de activacion a guiar la salida del modelo, y la S lens, que estima que tokens de entrada han sido "leidos" por el modelo. Los packs se ajustaron sobre activaciones del modelo base usando FineWeb-Edu (`sample-10BT`, revision `87f09149`); cada pack incluye un `ATTRIBUTION.md` con la atribucion del corpus y un manifiesto que registra el corpus exacto y su hash.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el tipo de transformer u otra arquitectura subyacente. La innovacion destacable en este repositorio es operativa: empaquetado de artefactos de interpretabilidad para ejecucion en navegador con WebGPU, con descargas fijadas a revisiones inmutables y verificacion de digest SHA-256 de cada fichero por parte del catalogo de la aplicacion.

## Capacidades

- Interpretabilidad de activaciones del modelo base Olmicro 810M: la R lens estima la tendencia de un vector de activacion a inducir una determinada salida en el modelo.
- Analisis de atencion a tokens de entrada: la S lens aproxima que tokens de entrada parecen haber sido leidos por el modelo.
- Ejecucion en navegador: los artefactos estan disenados para cargarse via WebGPU desde drowse.ai.
- Verificacion de integridad: el catalogo de drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- Leer y escribir archivos Markdown de atribucion y manifiestos con metadatos del corpus (`ATTRIBUTION.md`, manifiesto con corpus y hash).
- No disponible: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues o modos de razonamiento (no forman parte de este repositorio).

## Casos de uso

- Auditoria de interpretabilidad en navegador: un investigador abre drowse.ai con el modelo base Olmicro 810M y carga estos packs para inspeccionar, sin salir del navegador, que tokens de entrada parecen haber sido leidos (S lens) o que tendencia induce un vector de activacion (R lens).
- Analisis de comportamiento en produccion sobre WebGPU: al ejecutar el modelo localmente en un cliente, las lentes permiten visualizar por que el modelo genera una continuacion concreta y detectar activaciones anomalas.
- Reproduccion de copias antiguas de drowse.ai: el repositorio existe precisamente para que instalaciones de drowse.ai anteriores al traslado de los packs sigan resolviendo sus descargas fijadas a una revision inmutable.
- Evaluacion de sesgos y direcciones latentes: las R lens permiten identificar direcciones en el espacio de activaciones que empujan al modelo hacia determinadas salidas, util para estudiar sesgos antes de desplegar en aplicaciones de cara al usuario.
- Docencia y formacion en interpretabilidad: al ser artefactos pequenos (0,3 GB) y consumibles desde el navegador, sirven para demostrar tecnicas de lectura de activaciones en un entorno practico y sin infraestructura de GPU dedicada.
- Verificacion de cadena de custodia de datos: los manifiestos con el corpus y su hash permiten a un revisor comprobar que las lentes se ajustaron sobre FineWeb-Edu en una revision concreta y no sobre otro material.
- Integracion en pipelines de evaluacion de modelos: un equipo puede automatizar la descarga de estos packs y ejecutar comprobaciones sobre las lentes como parte de un proceso de QA del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente a este repositorio, que contiene artefactos de interpretabilidad (matrices y estadisticas) de aproximadamente 0,3 GB; el consumo de VRAM depende del modelo base Olmicro 810M, para el que no se proporcionan cifras.
- GPU recomendadas: no disponibles. Los artefactos estan pensados para WebGPU, por lo que requieren un navegador compatible con WebGPU y una GPU con soporte WebGPU (no se enumeran modelos concretos).
- Cabe en GPU de consumo: presumiblemente si, dado que el modelo base tiene 810M de parametros y los packs ocupan 0,3 GB, pero no se confirma en la informacion disponible.
- Opciones de despliegue: drowse.ai (carga en navegador via WebGPU, con descargas fijadas a revisiones inmutables y verificacion SHA-256). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-olmicro-810m-base-instruments (este repo) | 810M (modelo base; artefactos auxiliares) | No disponible | No disponible | mixed-artifact-licenses (other, por componente) | Hugging Face; consumo via drowse.ai |
| stdlogits/drowse-web-olmicro-810m-base | 810M | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face; contiene los packs en `packs/` |
| Alternativas de modelos de 810M con interpretabilidad para navegador | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos para comparar con modelos de interpretabilidad (SAE, probing classifiers) de terceros, ni con otros modelos WebGPU de tamano similar, dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo de generacion de texto: solo contiene packs de artefactos (matrices y estadisticas) para el modelo base; no debe usarse como sustituto de este.
- Repositorio obsoleto por diseno: sus packs se han movido a la carpeta `packs/` de `stdlogits/drowse-web-olmicro-810m-base`; este repo solo se mantiene para copias antiguas de drowse.ai.
- Las lentes son aproximaciones: la R lens estima disposiciones de salida y la S lens aproxima tokens leidos; la model card no documenta tasas de acierto ni validacion exhaustiva, por lo que sus lecturas no deben tratarse como verdad absoluta.
- Licencia en cascada: `mixed-artifact-licenses` aplica por componente; el uso comercial exige revisar `LICENSES.md` antes de cualquier despliegue.
- Restricciones del corpus: las lentes se ajustaron sobre FineWeb-Edu `sample-10BT` en la revision `87f09149`; su validez fuera de la distribucion de ese corpus (otros idiomas, dominio o estilos) no esta garantizada.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto.
- Integridad: el consumo fiable de los packs depende de que el cliente verifique el SHA-256; descargar los ficheros manualmente sin verificacion puede comprometer la integridad.
- No se proporcionan benchmarks ni mediciones de latencia; cualquier afirmacion de rendimiento en produccion requiere evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base-instruments/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
