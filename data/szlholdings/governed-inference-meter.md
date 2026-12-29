# SZLHOLDINGS/governed-inference-meter

## Resumen

`governed-inference-meter` es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS dentro de su catalogo interno ("estate"). No es un modelo de lenguaje entrenado: la propia model card lo describe como un activo de tipo tooling, identificado con la etiqueta `szl-kind:card-only`, y declara explicitamente que no contiene archivos de pesos. El repositorio incluye 10 archivos de documentacion y configuracion, con un tamano total de 0,0 GB.

El proposito declarado en la informacion disponible es servir como ficha de gobernanza y trazabilidad dentro de la infraestructura de SZLHOLDINGS (auditoria de modelos del estate, con sello de auditoria de 2026-12-21 y estado "STAGED / NO WEIGHT FILES AT AUDIT"). No se documenta ninguna arquitectura, tamano de parametros, ventana de contexto ni capacidad de inferencia, y el autor advierte que `from_pretrained` fallara porque faltan los archivos de pesos.

Su relevancia es limitada para desarrolladores e investigadores externos: se trata de un registro de procedencia interno, no de un artefacto ejecutable. La utilidad practica se reduce a consultar la trazabilidad del proyecto o localizar posibles releases hermanos de la misma organizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se documenta arquitectura de red; el repositorio es de tipo tooling/card-only) |
| Parametros totales | No disponible (sin archivos de pesos) |
| Parametros activos | No disponible (no es un modelo MoE documentado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el autor indica que no existen archivos de pesos en el repositorio) |

Datos adicionales del repositorio: 10 archivos, tamano 0,0 GB, libreria declarada `kernels`, 0 descargas y 0 likes en el momento de la consulta. Fecha de creacion 2026-11-26 y ultima actualizacion 2026-12-25.

## Arquitectura y entrenamiento

No hay arquitectura documentada. La model card no menciona transformer, MoE, SSM ni ningun otro tipo de red, ni describe corpus de entrenamiento, numero de tokens, tecnicas de alineamiento (RLHF, DPO) o innovaciones de inferencia. El estado declarado es "STAGED", con la finalizacion pendiente dentro de una cola secuencial de entrenamiento en GPU del estate, sin registro de recepcion publicado en la informacion disponible.

La unica informacion tecnica relevante es de caracter organizativo: el activo forma parte de una doctrina interna de "measured truth" con auditoria recursiva del arbol del repositorio (LAP105, 2026-12-06) que verifico la ausencia de pesos y la ausencia de descargas (considerada normal para repositorios de linaje, tooling y canary).

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling a nivel de modelo.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- El repositorio no contiene archivos de pesos: la carga mediante `from_pretrained` falla segun el propio autor.
- El unico uso verificable es consultar la documentacion de gobernanza, la procedencia y los enlaces al indice del estate y al repositorio fuente en GitHub.

## Casos de uso

- Auditoria de procedencia interna: consultar la ficha para verificar el sello de auditoria (2026-12-21), el recibo de la auditoria LAP105 y la cadena de custodia del activo dentro del estate de SZLHOLDINGS.
- Gestion de inventario de activos: usar el repositorio como registro de un activo "card-only" que permite identificar que no hay pesos publicados y que la publicacion esta pendiente de la cola de entrenamiento.
- Trazabilidad documental: enlazar desde documentacion tecnica hacia el indice `SZLHOLDINGS/commander-bridge` y el repositorio GitHub de la organizacion para reconstruir el contexto de la publicacion.
- Localizacion de releases relacionados: servir como punto de partida para buscar repositorios hermanos de la misma organizacion que si contengan artefactos ejecutables.
- Politica de licencias: el repositorio declara Apache 2.0, lo que permite incorporar la documentacion y configuracion en procesos internos de catalogacion sin restricciones de licencia conocidas.
- Formacion interna sobre el modelo de gobernanza del estate: la estructura de etiquetas (`szl-estate`, `szl-kind:card-only`, `szl-audit:2026-12-21`) puede usarse como ejemplo de ficha de activo con divulgacion explicita de ausencia de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, y el repositorio carece de pesos ejecutables con los que medir rendimiento.

## Requisitos de hardware

- VRAM para inferencia: no aplicable, al no existir archivos de pesos que cargar.
- GPU recomendadas: no disponible; no hay datos sobre requisitos de computo.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; el autor advierte que `from_pretrained` falla por ausencia de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada, ya que el repositorio no describe un modelo de lenguaje ni una arquitectura ejecutable, sino un activo de documentacion y gobernanza de la organizacion SZLHOLDINGS.

## Limitaciones y advertencias

- El repositorio no contiene archivos de pesos: no es un modelo ejecutable y no puede usarse para inferencia.
- La model card lo declara explicitamente como placeholder "card-only" y pide que no se cite como modelo ejecutable.
- No hay informacion sobre sesgos, ventana de contexto, idiomas ni comportamiento del modelo, por lo que no es posible evaluar calidad de salida.
- La licencia Apache 2.0 se aplica a los archivos presentes (documentacion y configuracion), pero no existen terminos especificos para pesos porque no hay pesos publicados.
- El estado "STAGED" implica que la finalizacion del activo depende de una cola interna del estate; no se indica fecha comprometida en la informacion disponible.
- Las descargas y likes son 0; el autor indica que es esperado para un artefacto interno de este tipo.
- Para produccion externa, el repositorio no ofrece ningun artefacto desplegable; cualquier integracion debe dirigirse a repositorios hermanos de la misma organizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/governed-inference-meter
- Repositorio fuente en GitHub: https://github.com/szl-holdings/governed-inference-meter
- Organizacion en GitHub: https://github.com/szl-holdings
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Recibo de auditoria citado en la card (referencia interna): SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/ (sin URL directa en la informacion disponible)
