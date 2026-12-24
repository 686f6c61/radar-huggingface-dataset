# SZLHOLDINGS/governed-inference-meter

## Resumen

`SZLHOLDINGS/governed-inference-meter` es un repositorio gestionado por SZLHOLDINGS dentro de su "estate" de artefactos de IA, catalogado con las etiquetas `szl-estate`, `estate`, `tooling`, `szl-kind:card-only` y `szl-audit:2026-12-21`. Por su nombre y clasificacion (`tooling`), el proposito declarado es servir como componente de instrumentacion o medicion de inferencia gobernada, no como un modelo de lenguaje generativo. La libreria asociada es `kernels` y la licencia es Apache 2.0.

La model card, generada por una auditoria automatizada del estate ("LAP105 estate-wide model audit", 2026-12-06), declara explicitamente el estado del repositorio como "STAGED / NO WEIGHT FILES AT AUDIT": no existen ficheros de pesos en el arbol del repositorio (10 ficheros totales, 0 GB). La auditoria indica que la finalizacion de los pesos queda pendiente de una cola secuencial de entrenamiento en GPU del propio estate, con recibos registrados en `SZLHOLDINGS/wave-logs`.

Es relevante ahora como ejemplo de ficha "card-only" dentro de un ecosistema gobernado por procedencia: el autor documenta de forma honesta la ausencia de pesos y no publica claims de rendimiento. Para un desarrollador o investigador, esto significa que el repositorio no es utilizable como modelo de inferencia en su estado actual, y que cualquier evaluacion tecnica debe limitarse a los metadatos y a la trazabilidad de gobernanza disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio catalogado como `tooling`, sin pesos) |
| Parametros totales | no disponible (0 ficheros de pesos en la auditoria) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay ficheros de pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura (transformer, MoE, SSM, hibrido u otra), numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion como RLHF o DPO. La model card no describe ninguna innovacion tecnica del componente.

La unica informacion operativa es de gobernanza: el repositorio contiene 10 ficheros, ninguno de ellos pesos del modelo, y la auditoria del 2026-12-06 lo marca como `STAGED`, con la finalizacion pendiente de la cola secuencial de entrenamiento en GPU del estate (priorizando el "frontier ladder"). La fuente de registro es el repositorio de GitHub `szl-holdings/governed-inference-meter` y el indice del estate es el dataset `SZLHOLDINGS/commander-bridge`. La model card se declara autoridad ("the card is the authority") bajo la doctrina de "measured truth" del estate.

## Capacidades

- No se han documentado capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingue (el campo de idiomas figura como no disponible).
- La clasificacion `tooling` sugiere un componente auxiliar de instrumentacion de inferencia gobernada, pero no hay descripcion funcional que permita confirmar que hace.
- No hay pesos publicados con los que ejecutar ninguna capacidad.

## Casos de uso

- No aplica en el estado actual: sin ficheros de pesos ni librerias de inferencia documentadas, el repositorio no puede desplegarse para servir predicciones. Cualquier caso de uso seria especulativo.
- Trazabilidad y auditoria de artefactos: el repositorio puede consultarse como ejemplo de ficha generada por auditoria automatizada, con recibos de auditoria (`szl-audit:2026-12-21`, wave-logs del 2026-12-06) utiles para estudiar procesos de gobernanza de modelos.
- Inventario de un estate: sirve como entrada de catalogo dentro de `SZLHOLDINGS/commander-bridge` para tareas de descubrimiento de artefactos internos.
- Control de procedencia en pipelines: si el estate publica finalmente los pesos prometidos en la cola de entrenamiento, el repositorio podria integrarse como componente versionado con licencia Apache 2.0, pero esto no es verificable a dia de hoy.
- Evaluacion de documentacion de modelos: util para investigadores que estudian como se declaran honestamente estados `STAGED` y ausencia de pesos en fichas publicas.
- Referencia de licencia y etiquetado: como ejemplo de uso de tags estructurados (`szl-kind:card-only`, `szl-audit`) aplicados a un repositorio de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura documentada).
- GPU recomendadas: no disponibles. La model card menciona una "estate sequential GPU training queue" para el entrenamiento pendiente, sin especificar modelos de GPU.
- Encaje en GPU de consumo: no aplica en el estado actual; el repositorio ocupa 0.0 GB precisamente porque no contiene pesos.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni de ningun runtime de inferencia. La libreria indicada es `kernels`, que en el ecosistema de Hugging Face corresponde a kernels de computo, no a un servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificables en la informacion proporcionada. El repositorio no es un modelo de lenguaje con parametros publicados, sino un artefacto catalogado como `tooling` sin pesos, por lo que una comparativa por tamano, contexto o rendimiento no tiene base.

| Aspecto | SZLHOLDINGS/governed-inference-meter | Alternativas comparables |
|---|---|---|
| Categoria | tooling / card-only | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Pesos publicados | ninguno (auditoria 2026-12-06) | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Descargas | 0 | no disponible |
| Libreria | kernels | no disponible |

## Limitaciones y advertencias

- Ausencia total de pesos: la propia auditoria declara "Model weight files: none found (recursive tree audit)". El repositorio no es ejecutable como modelo.
- Rendimiento imposible de verificar: sin pesos, arquitectura ni benchmarks, no existe evidencia empirica de calidad.
- Estado Staged con dependencia externa: la finalizacion depende de la cola secuencial de entrenamiento en GPU del estate, sin fecha publicada, lo que impide planificar uso en produccion.
- Sesgos: no disponibles. No hay documentacion de datos de entrenamiento destinada a evaluar sesgos.
- Riesgo de alucinacion: no aplica a un artefacto sin pesos, pero si a cualquier claim funcional sobre el mismo si no se contrasta con la model card.
- Idiomas, contexto y cuantizaciones no disponibles: los metadatos estan incompletos para evaluacion tecnica.
- Licencia Apache 2.0: permisiva para uso comercial segun sus terminos, pero se aplica sobre un repositorio sin artefactos ejecutables; la utilidad comercial real es nula en el estado actual.
- Gobernanza propietaria: el repositorio se declara "provenance-governed" y la model card se establece como autoridad; conviene citar el recibo de auditoria al referenciarlo para mantener la trazabilidad.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, coherente con el caracter interno declarado ("internal estate artifact").

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/governed-inference-meter
- Repositorio fuente en GitHub: https://github.com/szl-holdings/governed-inference-meter
- Organizacion en GitHub: https://github.com/szl-holdings
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Recibos de auditoria: SZLHOLDINGS/wave-logs (ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`, referenciada en la model card, sin URL publica especificada)
