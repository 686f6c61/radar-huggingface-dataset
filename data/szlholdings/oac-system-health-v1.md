# SZLHOLDINGS/oac-system-health-v1

## Resumen

oac-system-health-v1 es un artefacto publicado por SZLHOLDINGS dentro de su catalogo interno de modelos del "estate" SZL, etiquetado como `szl-estate`, `oac` y `tooling`, con pipeline declarado de clasificacion tabular (`tabular-classification`). El repositorio no contiene archivos de pesos: la propia model card, generada por una auditoria interna del estate (LAP105, 2026-12-06), declara explicitamente el estado "STAGED / NO WEIGHT FILES AT AUDIT" y atribuye la finalizacion pendiente a una cola secuencial de entrenamiento en GPU del estate.

Por tanto, no se trata de un modelo entrenado y desplegable, sino de una ficha de linaje/gobernanza que documenta un artefacto planificado. No hay informacion sobre arquitectura, tamano de parametros, contexto, datos de entrenamiento ni resultados de evaluacion. Su relevancia actual es limitada fuera del ecosistema SZL: sirve como registro de procedencia bajo la doctrina interna de "measured truth" del autor, pero no ofrece capacidades verificables para desarrolladores o investigadores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay archivos de pesos en el repositorio) |
| Pipeline declarado | tabular-classification |
| Archivos en el repositorio | 7 |
| Archivos de pesos | ninguno (auditoria recursiva del arbol, 2026-12-06) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo. La model card no describe tipo de red (transformer, MoE, SSM u otro), numero de parametros, longitud de contexto ni proceso de entrenamiento. Tampoco se documentan volumen de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

El unico dato operativo es el estado del artefacto: auditoria del 2026-12-06 con 7 archivos en el repositorio y cero archivos de pesos, con completado pendiente en la cola secuencial de entrenamiento en GPU del estate ("frontier ladder first"), con recibos en `SZLHOLDINGS/wave-logs`. La card sustituye texto placeholder previo y declara que no se hacen afirmaciones de relleno.

## Capacidades

- No se documenta ninguna capacidad funcional verificable.
- El pipeline declarado es `tabular-classification`, lo que sugiere un proposito de clasificacion sobre datos tabulares, pero sin pesos ni especificacion de entrada/salida no es posible confirmarlo.
- No hay informacion sobre generacion de texto, razonamiento, codigo, matematicas o vision.
- No hay informacion sobre tool calling, function calling ni soporte de agentes.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking, audio, etc.).

## Casos de uso

- Clasificacion tabular en el estate SZL: el pipeline declarado (`tabular-classification`) apunta a este uso, pero al no existir pesos ni esquema de features, no es posible integrarlo en un flujo real.
- Auditoria de linaje y procedencia: el artefacto funciona como registro gobernado bajo la doctrina "measured truth" de SZLHOLDINGS, util para trazabilidad interna de activos del estate.
- Catalogacion de artefactos pendientes: sirve para marcar en el indice del estate que existe un modelo planificado con cola de entrenamiento asignada.
- Control de cumplimiento de la cola de entrenamiento: los recibos en `SZLHOLDINGS/wave-logs` permiten verificar el estado de finalizacion del artefacto dentro del proceso secuencial del estate.
- Referencia de gobernanza para otros repositorios del estate: el formato de card con sello de gobernanza y auditoria puede reutilizarse como plantilla para activos similares.
- Integracion futura en pipelines internos de SZL: una vez completado el entrenamiento, el pipeline de clasificacion tabular podria emplearse en tareas internas de salud de sistema ("system-health"), aunque no hay especificacion tecnica que lo confirme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al no existir archivos de pesos, ninguna de estas herramientas puede cargar el artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la informacion proporcionada: el artefacto no tiene pesos ni especificacion tecnica que permita situarlo frente a alternativas de clasificacion tabular.

## Limitaciones y advertencias

- El repositorio no contiene archivos de pesos: el modelo no es ejecutable ni evaluable en su estado actual.
- La finalizacion depende de una cola interna de entrenamiento en GPU del estate SZL, sin fecha publica comprometida.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma o contexto, al no existir modelo entrenado.
- La licencia es Apache 2.0, permisiva para uso comercial, pero sin pesos ni documentacion tecnica la licencia no habilita ningun uso practico.
- El pipeline `tabular-classification` no viene acompanado de esquema de features, formato de entrada ni metrica objetivo, por lo que no es posible validar su idoneidad para produccion.
- Las referencias a gobernanza, auditorias y recibos apuntan a infraestructura interna de SZLHOLDINGS; su verificabilidad externa es limitada.
- Cero descargas y cero likes son coherentes con un artefacto interno, pero refuerzan que no existe validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/oac-system-health-v1
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
- Recibos de auditoria y cola de entrenamiento: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`
