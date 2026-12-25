# SZLHOLDINGS/salad-ring-ouro-l16

## Resumen

`s alad-ring-ouro-l16` es un repositorio de la organizacion SZLHOLDINGS en Hugging Face que, segun su propia model card, se encuentra en estado STAGED y no contiene ficheros de pesos. El repositorio aloja unicamente documentacion y ficheros de configuracion (12 ficheros en el arbol recursivo auditado el 2026-12-06), sin ningun artefacto de modelo servible. La auditoria interna LAP105 asi lo declara de forma explicita, y una nota posterior (LAP281, 2026-12-24) lo etiqueta como "card-only placeholder".

El identificador sugiere una variante "ouro" de la familia denominada salad-ring, con el sufijo l16, pero la ficha no publica arquitectura, numero de parametros, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. No se ha publicado informacion tecnica verificable sobre el modelo mas alla de los metadatos del repositorio y las declaraciones de gobernanza del autor.

La relevancia de esta ficha es fundamentalmente evaluativa: sirve para documentar que el repositorio no es ejecutable, que llamar a `from_pretrained` fallara por ausencia de pesos y que cualquier citacion como modelo operativo seria incorrecta. Los datos disponibles proceden exclusivamente de los metadatos de Hugging Face y del contenido de la model card.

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
| Formato de pesos | no disponible (no hay ficheros de pesos en el repositorio) |

Metadatos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | SZLHOLDINGS/salad-ring-ouro-l16 |
| Autor | SZLHOLDINGS |
| Pipeline | no disponible |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-11-18 |
| Ultima actualizacion | 2026-12-25 |
| Tamano del repositorio | 0,0 GB |
| Ficheros en el arbol | 12 |
| Ficheros de pesos | ninguno (auditoria recursiva, 2026-12-06) |
| Etiquetas | szl-estate, salad-ring, szl-kind:card-only, szl-audit:2026-12-21, license:apache-2.0, region:us |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura (transformer, MoE, SSM, hibrida u otra), tamano de parametros, volumen de tokens de entrenamiento, composicion del dataset ni metodos de alineacion como RLHF o DPO. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico documentado en relacion con el entrenamiento es que los pesos pendientes de publicacion seguiran una "cola secuencial de entrenamiento GPU del estate" (frontier ladder primero), con recibos en `wave-logs`. El repositorio se declara parte de una jerarquia de artefactos de SZLHOLDINGS gobernada por la doctrina "measured truth", con indice en el dataset `SZLHOLDINGS/commander-bridge` y registro fuente en la organizacion de GitHub `szl-holdings`.

## Capacidades

- Generacion de texto: no verificable; no hay pesos publicados.
- Razonamiento, codigo y matematicas: no verificable.
- Vision, audio u otras modalidades: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).
- Capacidades especiales (modo thinking, etiquetas think, etc.): no disponibles.

Nota: la model card advierte de forma explicita que el repositorio no contiene pesos servibles y que no debe citarse como un modelo ejecutable.

## Casos de uso

- Inventario y auditoria de activos internos de SZLHOLDINGS: el repositorio sirve como registro documental de la linea salad-ring, con trazas de auditoria (LAP105, LAP281) y recibos en `wave-logs`, util para trazabilidad de linaje de artefactos.
- Documentacion de estado de publicacion: permite a un equipo comprobar que el artefacto esta en cola de entrenamiento y no disponible para descarga, evitando intentos fallidos de integracion.
- Control de calidad de metadata en un catalogo de modelos: el repositorio es un caso de ejemplo de etiquetado `szl-kind:card-only`, util para validar herramientas que clasifican repositorios sin pesos.
- Formacion de equipos en higiene de model cards: como ejemplo de declaracion honesta de ausencia de pesos y de advertencia contra su uso.
- Verificacion de politicas de licencia: la etiqueta apache-2.0 permite comprobar la consistencia del campo de licencia en herramientas internas de cumplimiento, con la cautela de que no hay obra objeto de licencia.
- Seguimiento de la cola de entrenamiento del estate: consulta periodica para detectar cuando aparezcan los pesos y actualizar el estado de "card-only" a "servible".

No se identifican casos de uso productivo (inferencia, agentes, generacion de codigo) porque no existen pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (sin pesos no es posible estimar).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, transformers): no aplicables; segun la model card, `from_pretrained` fallara por ausencia de ficheros de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma familia ni alternativas identificadas por el autor. La unica referencia es el propio estate de SZLHOLDINGS, que la card remite a la familia y al indice `SZLHOLDINGS/commander-bridge` para localizar artefactos reales, sin detallar cuales.

## Limitaciones y advertencias

- Ausencia total de pesos: el repositorio tiene 0,0 GB y 12 ficheros de documentacion y configuracion; no es un modelo ejecutable.
- Error garantizado en carga: llamar a `from_pretrained` producira un fallo por falta de ficheros de pesos; la card insiste en que no es un problema de instalacion.
- Estado "card-only placeholder": una nota posterior (LAP281) prohíbe citarlo como modelo ejecutable.
- Sin datos tecnicos: arquitectura, parametros, contexto, idiomas, cuantizaciones y entrenamiento son desconocidos; cualquier evaluacion tecnica seria imposible.
- Riesgo de confusion con artefactos reales: el nombre "salad-ring-ouro-l16" sugiere un modelo concreto, lo que puede llevar a citarlo erroneamente en informes o pipelines.
- Licencia: apache-2.0 declarada, pero sin obra (pesos) sobre la que aplique; el uso comercial de los ficheros de documentacion queda cubierto por esos terminos.
- Sesgos y alucinacion: no verificables al no existir modelo desplegable.
- Cifras de descargas (0) y likes (0): la card aclara que cero descargas es esperable en repositorios de linaje, tooling o canary, y no debe interpretarse como defecto de calidad.
- Para produccion: no recomendado; consultar la familia indexada en `commander-bridge` o abrir una issue en el repositorio para preguntar por disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-ouro-l16
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Registro fuente del proyecto: https://github.com/szl-holdings
