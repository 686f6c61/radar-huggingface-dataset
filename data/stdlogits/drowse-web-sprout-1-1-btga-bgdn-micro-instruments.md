# stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments

## Resumen

Este repositorio, `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments`, no contiene un modelo de lenguaje en si, sino un paquete de artefactos complementarios ("micro instruments") para el modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro` y para la aplicacion web drowse.ai. En concreto, incluye dos "lentes" propietarias de drowse, denominadas R lens y S lens, que son matrices y estadisticas ajustadas sobre las activaciones internas del modelo con fines de interpretabilidad: la R lens estima que direccion de activacion inclina al modelo a generar un token concreto y la S lens estima que tokens de entrada parece haber "leido" el modelo.

El paquete esta pensado para ejecutarse en navegador con WebGPU y se instala a traves del catalogo de drowse.ai, que fija cada descarga a una revision inmutable del repositorio y verifica el digest SHA-256 de cada fichero. Segun la model card, estos packs ya se han movido al repositorio principal del modelo bajo `packs/`; este repositorio se mantiene para copias antiguas de drowse.ai abiertas antes del traslado, por lo que su relevancia practica actual es limitada.

El tamano del repositorio es de 0,6 GB y contiene matrices y estadisticas ajustadas, no texto del corpus. El autor no publica detalles del modelo subyacente en esta ficha, por lo que la mayoria de especificaciones tecnicas del modelo deben consultarse en el repositorio principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (este repositorio contiene artefactos de interpretabilidad, no pesos del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other, `mixed-artifact-licenses` (licencia por componente, ver LICENSES.md) |
| Formato de pesos | no disponible (matrices y estadisticas empaquetadas; tamano de repo 0,6 GB) |

## Arquitectura y entrenamiento

Este repositorio no aloja un modelo entrenado, sino artefactos derivados: dos lentes (R lens y S lens) ajustadas por drowse sobre las activaciones del modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro`. La R lens se describe como un ajuste que lee la direccion hacia la que un vector de activacion dispone al modelo a decir algo; la S lens se describe como un ajuste que indica que tokens de entrada parece haber leido el modelo. Los packs contienen matrices ajustadas y estadisticas, no texto del corpus.

El ajuste de las lentes se realizo sobre el corpus FineWeb-Edu, en concreto el subconjunto `sample-10BT` en la revision `87f09149`. El manifiesto de cada pack registra el corpus exacto y su hash, y el fichero `ATTRIBUTION.md` de cada pack acredita el corpus. No se indica en la informacion disponible el numero de tokens efectivamente iterados, ni la metodologia exacta de ajuste, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Interpretabilidad de activaciones: la R lens estima que direccion de un vector de activacion inclina al modelo a generar un determinado token.
- Interpretabilidad de atencion: la S lens estima que tokens de entrada parecen haber sido "leidos" por el modelo.
- Ejecucion en navegador: los artefactos estan etiquetados como `webgpu` y se instalan mediante la aplicacion drowse.ai.
- Verificacion de integridad: el catalogo de drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling o capacidades multilingues: no disponible en la informacion proporcionada para este repositorio (dependen del modelo subyacente, documentado en otro repositorio).

## Casos de uso

- Auditoria de activaciones en el navegador: usar la R lens para inspeccionar, en una copia local de drowse.ai, que direcciones del espacio de activacion empujan al modelo hacia tokens concretos y documentar patrones de comportamiento sin subir datos a un servidor.
- Analisis de atribucion de entrada: aplicar la S lens para estimar que tokens de un prompt han sido efectivamente "leidos" por el modelo y estudiar como cambia esa atribucion al modificar el contexto.
- Investigacion educativa sobre interpretabilidad: servir como material reproducible en un entorno de navegador con WebGPU para explicar mecanismos de activacion y atribucion a estudiantes o desarrolladores.
- Reproduccion de experimentos con corpus trazable: el manifiesto de cada pack registra el corpus y su hash, de modo que un equipo puede verificar que las lentes se ajustaron sobre `FineWeb-Edu sample-10BT` revision `87f09149` antes de reutilizarlas en comparaciones.
- Integracion en un pipeline de analisis de modelos con WebGPU: cargar los packs desde el catalogo de drowse.ai para analizar el comportamiento del modelo `drowse-web-sprout-1.1-btga-bgdn-micro` sin instalar un framework de Python.
- Comprobacion de integridad en entornos restringidos: el mecanismo de fijacion a revision inmutable y verificacion SHA-256 permite auditar los artefactos antes de usarlos en un entorno sin acceso a la nube.
- Conservacion de compatibilidad: mantener este repositorio como copia funcional para instalaciones antiguas de drowse.ai abiertas antes del traslado de los packs al repositorio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible (el repositorio aloja artefactos de interpretabilidad de 0,6 GB, no pesos del modelo; los requisitos de inferencia dependen del modelo subyacente `drowse-web-sprout-1.1-btga-bgdn-micro`).
- GPU recomendadas: no disponible para el modelo subyacente; los artefactos usan WebGPU, por lo que se ejecutan en el navegador sobre GPU compatibles con WebGPU.
- Compatibilidad con GPU de consumo: depende del navegador y del soporte WebGPU; no se publican listas de GPU compatibles.
- Opciones de despliegue: instalacion a traves del catalogo de drowse.ai, que verifica revisiones inmutables y SHA-256. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado alternativas comparables en la informacion proporcionada (se trata de packs de interpretabilidad especificos de drowse y del modelo `drowse-web-sprout-1.1-btga-bgdn-micro`, no de un modelo de proposito general).

## Limitaciones y advertencias

- El repositorio no contiene el modelo: contiene artefactos auxiliares. Cualquier evaluacion de capacidades de generacion, contexto o idioma debe hacerse desde el repositorio principal `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro`.
- Duplicidad y obsolescencia: segun la model card, los packs ya viven en el repositorio principal bajo `packs/`; este repositorio se conserva solo para compatibilidad con copias antiguas de drowse.ai.
- Licencia mixta: la licencia es `other`, con el nombre `mixed-artifact-licenses`; las condiciones aplican por componente y deben revisarse en `LICENSES.md` antes de cualquier uso comercial o redistribucion.
- Dependencia de drowse.ai: la instalacion recomendada pasa por el catalogo de la aplicacion, lo que ata el uso a dicha herramienta.
- Alcance de los artefactos: las lentes son ajustes propios de drowse sobre activaciones, no verdades del modelo; su interpretacion depende del corpus de ajuste (`FineWeb-Edu sample-10BT`, revision `87f09149`) y no se documenta su generalizacion a otros dominios.
- Documentacion incompleta: no se publican parametros, contexto, cuantizaciones, idiomas ni formatos de pesos en esta ficha.
- Riesgo de alucinacion: no evaluable con la informacion disponible, ya que no se describe el comportamiento generativo del modelo subyacente.
- Adopcion minima: 0 descargas y 1 like en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments
- Repositorio principal del modelo: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Dataset de ajuste (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
