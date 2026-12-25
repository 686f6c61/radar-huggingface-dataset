# SZLHOLDINGS/salad-ring-ouro-l12

## Resumen
salad-ring-ouro-l12 es una ficha de repositorio del catalogo "estate" de SZL Holdings, una organizacion que publica artefactos internos con trazabilidad de procedencia. El identificador del repositorio sugiere un modelo de la familia "ouro" con 12 capas, pero no se ha publicado ninguna descripcion tecnica, arquitectura ni configuracion en la informacion disponible. El card indica explicitamente que el repositorio se encuentra en estado STAGED y que en la auditoria de 2026-12-06 no contenia ningun fichero de pesos.

No es, por tanto, un modelo desplegable: el repositorio aloja 12 ficheros (documentacion y configuracion) con un tamano total de 0.0 GB, y el propio autor advierte que invocar `from_pretrained` fallara por ausencia de pesos. Su interes actual es como ejemplo de gobernanza documental (etiquetas `szl-kind:card-only`, `szl-audit:2026-12-21`, doctrina "measured truth") mas que como artefacto evaluable para desarrollo o investigacion. Cualquier dato de parametros, contexto o rendimiento queda sin especificar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no hay ficheros de pesos en el repositorio) |

Datos adicionales del repositorio: 12 ficheros, tamano 0.0 GB, 0 descargas, 0 likes, creado el 2026-11-18, actualizado el 2026-12-25, pipeline no disponible.

## Arquitectura y entrenamiento
No se han publicado detalles de arquitectura ni de entrenamiento. El nombre del repositorio ("l12") podria sugerir un transformer de 12 capas y "ouro" una familia interna, pero se trata de una inferencia nominal sin respaldo documental. El card indica que el entrenamiento completara a traves de una "cola secuencial de GPU del estate" con registro en `wave-logs`, y que no se realizan afirmaciones provisionales sobre pesos inexistentes. Tampoco consta informacion sobre dataset, numero de tokens, RLHF, DPO ni innovaciones tecnicas.

## Capacidades
- El repositorio no contiene pesos servibles, por lo que no dispone de capacidades verificables de generacion, razonamiento, codigo, matematicas o vision.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta soporte multilingue (campo de idiomas "no disponible").
- El proposito documentado del artefacto es unicamente de indice, linaje y gobernanza dentro del estate de SZL Holdings.

## Casos de uso
- Inventario de artefactos del estate: servir como entrada del indice de modelos internos de SZL Holdings y enlazar a los repositorios hermanos que si contienen pesos.
- Trazabilidad de auditoria: usar las etiquetas `szl-audit:2026-12-21` y el sello de gobernanza para registrar el estado de auditoria de cada repositorio.
- Plantilla de model card: su estructura "card-only" sirve como ejemplo de documentacion honesta cuando no existen pesos.
- Vinculacion con el indice externo: enlazar este repositorio al dataset `SZLHOLDINGS/commander-bridge` y al codigo fuente en GitHub como fuente de registro.
- Planificacion de capacidad de entrenamiento: consultar la cola secuencial de GPU y el historial en `wave-logs` para estimar prioridades de entrenamiento dentro del estate.
- Revision de gobernanza: verificar en revisiones internas que un repositorio de esta categoria no se cite como modelo ejecutable en documentacion o demos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El card advierte explicitamente que no se deben citar afirmaciones de rendimiento sobre este repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible, no existen pesos.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no aplicable.
- Opciones de despliegue: no aplicable; `from_pretrained` falla por ausencia de ficheros de pesos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Categoria | Pesos publicados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-ouro-l12 (SZLHOLDINGS) | placeholder card-only | No | no disponible | Apache 2.0 | Repositorio de 12 ficheros, 0 GB |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay informacion suficiente para identificar modelos comparables de la misma familia o tamano.

## Limitaciones y advertencias
- No contiene ficheros de pesos: cualquier intento de cargarlo mediante `from_pretrained` fallara, y el autor aclara que no debe tratarse como un problema de instalacion.
- No debe citarse como modelo ejecutable en documentacion, demos ni comparativas.
- Riesgo de alucinacion implementado: no aplica, no hay inferencia posible.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 en el card, pero sin contenido tecnico sobre el que ejercer derechos de uso del modelo.
- El estado "STAGED" indica trabajo pendiente en la cola de entrenamiento; no hay fecha comprometida de publicacion de pesos.
- Los 0 descargas no son un defecto segun el autor (artefacto interno), pero implican ausencia total de validacion externa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-ouro-l12
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro en GitHub: https://github.com/szl-holdings
- Receipt de auditoria: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/`
