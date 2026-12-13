# stdlogits/drowse-web-gemma3-1b-pt-instruments

## Resumen

`stdlogits/drowse-web-gemma3-1b-pt-instruments` es un paquete de artefactos auxiliares para la herramienta de interpretabilidad drowse, no un checkpoint de Transformers convencional. Lo publica el usuario stdlogits y se construye sobre el modelo base `google/gemma-3-1b-pt`, pero no contiene los pesos del modelo: almacena matrices y estadisticas ajustadas sobre las activaciones de dicho modelo para permitir su inspeccion en el navegador.

El paquete incluye dos tipos de componentes. Por un lado, las lentes R y S, que son ajustes propios de drowse sobre las activaciones del modelo: la lente R lee a que se inclina el modelo a decir un vector dado, y la lente S identifica que tokens de entrada parecen haber sido leidos. Por otro, el paquete de unidades, que ofrece lecturas y contrastes por capa de neuronas y cabezas de atencion, vinculados a esas lentes y a las estadisticas neutras del paquete principal.

Su relevancia es acotada y muy especifica: sirve a quien quiera ejecutar drowse en el navegador mediante WebGPU con el modelo Gemma 3 1B PT y necesite las lentes y estadisticas precalculadas para interpretar activaciones. No es un modelo para generacion de texto en produccion, sino un complemento de una herramienta de interpretabilidad. El repositorio ocupa 0,9 GB y se distribuye bajo una licencia compuesta por componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de artefactos de interpretabilidad; el modelo base es google/gemma-3-1b-pt) |
| Parametros totales | no disponible (el modelo base Gemma 3 1B PT tiene aproximadamente 1.000 millones de parametros; este repositorio no contiene pesos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia compuesta por componentes; ver LICENSES.md) |
| Formato de pesos | safetensors (matrices y estadisticas ajustadas; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Se trata de un conjunto de artefactos derivados del modelo base `google/gemma-3-1b-pt`: lentes R y S ajustadas sobre las activaciones del modelo, y un paquete de unidades con lecturas y contrastes por capa de neuronas y cabezas de atencion. Las lentes se ajustaron sobre el corpus FineWeb-Edu, en la variante `sample-10BT` de la revision `87f09149`, y cada paquete incluye un `ATTRIBUTION.md` que acredita el corpus, ademas de un manifiesto que registra el corpus exacto y su hash.

Los paquetes contienen matrices y estadisticas ajustadas, no texto del corpus. No se dispone de informacion sobre el procedimiento exacto de ajuste de las lentes, el numero de pasos, la funcion de perdida ni los hiperparametros empleados. Tampoco se documenta si hubo entrenamiento adicional del modelo base ni fases de RLHF o DPO. La innovacion tecnica principal es el propio enfoque: empaquetar lentes de interpretabilidad y estadisticas por neurona y cabeza de atencion para su ejecucion en el navegador mediante WebGPU, con verificacion de integridad por SHA-256 en el catalogo firmado de drowse.ai.

## Capacidades

- Lectura de activaciones: la lente R interpreta a que se inclina el modelo a decir un vector dado de activacion.
- Identificacion de tokens leidos: la lente S estima que tokens de entrada parecen haber sido procesados en una activacion concreta.
- Inspeccion por capa: el paquete de unidades ofrece lecturas y contrastes de neuronas y cabezas de atencion por capa.
- Ejecucion en navegador: los artefactos estan pensados para cargarse mediante WebGPU a traves de drowse.ai.
- Verificacion de integridad: el catalogo firmado de drowse.ai fija cada descarga a una revision inmutable y comprueba el SHA-256 de cada fichero.
- Generacion de texto: no disponible en este repositorio (corresponde al modelo base Gemma 3 1B PT, no incluido aqui).
- Tool calling, agentes, vision, audio o modo thinking: no disponible en este repositorio.

## Casos de uso

- Analisis de interpretabilidad en el navegador: un investigador carga el paquete a traves de drowse.ai y examina, sin salir del navegador y con WebGPU, que disposiciones de respuesta sugiere un vector de activacion del modelo Gemma 3 1B PT.
- Auditoria de lectura de contexto: con la lente S se puede comprobar que tokens de entrada parecen haber sido leidos en una capa concreta, util para estudiar como procesa el modelo instrucciones largas o prompts con informacion relevante al final.
- Estudio de neuronas y cabezas de atencion: el paquete de unidades permite contrastar lecturas por capa y localizar neuronas o cabezas con comportamientos diferenciados, como base para experimentos de circuitos o de edicion de activaciones.
- Docencia y divulgacion: al ejecutarse en navegador y con verificacion de integridad, resulta adecuado para talleres donde los asistentes exploran activaciones de un modelo de 1B sin montar infraestructura de GPU propia.
- Reproducibilidad de experimentos: el manifiesto registra el corpus exacto y su hash, lo que permite reproducir o auditar las condiciones en que se ajustaron las lentes sobre FineWeb-Edu.
- Integracion en herramientas propias: quien desarrolle sobre el codigo de drowse puede consumir estos paquetes como complemento del paquete principal `stdlogits/drowse-web-gemma3-1b-pt` para anadir lecturas de lentes y unidades a su interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos del modelo, solo artefactos de interpretabilidad de 0,9 GB.
- GPU recomendadas: no disponible para este paquete; al ejecutarse en navegador mediante WebGPU, depende de la GPU del equipo cliente y del soporte WebGPU del navegador.
- Compatibilidad con GPU de consumo: no disponible; el requisito real es un navegador con WebGPU habilitado, no una GPU concreta.
- Opciones de despliegue: carga mediante drowse.ai (catalogo firmado con verificacion SHA-256); no esta pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gemma3-1b-pt-instruments | no aplica (artefactos sobre Gemma 3 1B PT) | no disponible | Lentes y estadisticas de interpretabilidad | mixed-artifact-licenses | Hugging Face y drowse.ai |
| stdlogits/drowse-web-gemma3-1b-pt | no aplica (paquete principal de drowse) | no disponible | Paquete base de drowse | no disponible | Hugging Face |
| google/gemma-3-1b-pt | aproximadamente 1.000 millones | no disponible | Checkpoint de modelo | Gemma Terms of Use | Hugging Face |

No se dispone de informacion sobre otros paquetes de lentes de interpretabilidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia de texto, codigo ni ninguna tarea de generacion; es un complemento de interpretabilidad.
- Dependencia de drowse: los artefactos estan disenados para cargarse a traves de drowse.ai y su catalogo firmado; no se garantiza su uso fuera de ese ecosistema.
- Licencia compuesta: la licencia mixed-artifact-licenses se aplica por componente y debe revisarse en LICENSES.md antes de cualquier uso, incluido el comercial.
- Trazabilidad del corpus: las lentes se ajustaron sobre FineWeb-Edu; los resultados de interpretabilidad estan condicionados a ese corpus y pueden no generalizar a otros dominios.
- Sesgos: no documentados en la informacion disponible; al derivarse de un modelo base y de un corpus web filtrado, pueden heredarse sesgos de ambos.
- Riesgo de alucinacion: no aplica a la generacion, pero las lecturas de las lentes son estimaciones estadisticas y no deben interpretarse como explicaciones causales definitivas.
- Idiomas: no disponibles; no se especifica que idiomas cubren las lentes ni el modelo base en este contexto.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene verificar la revision fijada y los hashes antes de usarlo en un entorno de investigacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt-instruments
- Paquete principal de drowse: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-1b-pt-instruments/blob/main/LICENSES.md
- drowse.ai: https://drowse.ai
- Codigo de drowse: https://github.com/stdlogits/drowse
- Codigo de drowse.ai: https://github.com/stdlogits/drowse.ai
