# SZLHOLDINGS/szl-govsign

## Resumen

szl-govsign es un repositorio publicado en Hugging Face por la organizacion SZLHOLDINGS bajo la etiqueta de "modelo de estate" y con la pipeline declarada como text-generation. Sin embargo, la propia model card, generada por una auditoria interna del estate (LAP105, con fecha 2026-12-06), lo clasifica explicitamente como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)". Es decir, no contiene pesos entrenables ni un modelo de lenguaje utilizable: se trata de un contenedor de ficheros operativos de gobernanza.

La auditoria recursiva del arbol de ficheros confirma que el repositorio tiene 10 ficheros y que no se ha encontrado ningun fichero de pesos de modelo. El tamano del repo es de 0.0 GB, lo que es coherente con la ausencia de pesos. Las descargas en el momento de la auditoria eran 0, algo que el propio autor describe como esperado para repositorios de linaje, tooling, canary o historicos dentro de su estate interno.

Por tanto, esta ficha no puede describir arquitectura, parametros, contexto ni capacidades de inferencia, porque el artefacto no es un modelo. Su relevancia es documental: sirve como ejemplo de repositorio de gobernanza y procedencia (doctrina "measured truth") dentro de un estate corporativo, y como caso de estudio de etiquetado confuso en Hugging Face (pipeline text-generation sobre un repo sin pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo entrenable; repositorio de tooling operativo) |
| Parametros totales | no disponible (no hay ficheros de pesos en el repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (la auditoria no encuentra ficheros de pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal que describir. La auditoria recursiva del arbol del repositorio no encuentra ficheros de pesos, y el autor clasifica el artefacto como repositorio de tooling operativo, no como modelo entrenable. El repositorio contiene 10 ficheros, y su tamano total es de 0.0 GB.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO), porque no ha habido entrenamiento asociado a este repositorio. La unica "innovacion" documentada es de proceso: la model card fue reescrita por una auditoria automatizada del estate (LAP105) que reemplaza el texto placeholder o stub y preserva el README original si existia, con un recibo de auditoria en SZLHOLDINGS/wave-logs (mesh/2026-12-06/ouroboros/lap105-model-audit/).

## Capacidades

- No tiene capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision: no contiene pesos de modelo.
- No soporta tool calling ni function calling en el sentido de inferencia de un LLM.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas; el campo de idiomas no esta disponible.
- Capacidad real del artefacto: servir como repositorio de gobernanza y procedencia dentro del estate SZLHOLDINGS (linaje, tooling, canary o historico).
- La etiqueta de pipeline text-generation en Hugging Face no se corresponde con un modelo funcional.

## Casos de uso

- Auditoria de inventario de modelos: usar el repositorio como ejemplo de como una auditoria recursiva detecta repositorios sin pesos y los reclasifica como tooling, evitando que se confundan con modelos desplegables.
- Gobernanza y trazabilidad de activos: el repositorio documenta procedencia y recibos de auditoria (wave-logs) para cumplir con la doctrina de "measured truth" del estate; util para equipos de compliance que necesitan registrar activos internos.
- Formacion interna sobre higiene de repositorios: sirve como caso practico de por que no conviene etiquetar como text-generation un repositorio que no contiene un modelo, y de como corregir la model card.
- Pruebas de pipelines de descubrimiento de modelos: un sistema que indexe Hugging Face por pipeline y tags puede usar este repo como caso limite para validar que filtra repositorios sin ficheros de pesos antes de intentar cargarlos con transformers.
- Archivado historico de linaje: conservar el README original y los metadatos de auditoria como registro de la evolucion de los activos del estate, sin coste de almacenamiento (0.0 GB).
- No es adecuado para ningun caso de uso de inferencia: atencion al cliente, generacion de codigo, analisis de documentos, RAG ni similares, porque no hay modelo que ejecutar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no existir ficheros de pesos ni un modelo entrenable, no hay metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea que puedan medirse.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica (no hay modelo).
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama o TGI no pueden servir este repositorio como modelo).
- Latencia y throughput: no disponibles; no hay inferencia posible.
- Almacenamiento: el repo ocupa 0.0 GB, por lo que su custodia no requiere recursos significativos.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada, y la comparacion con LLM reales (por parametros, contexto o rendimiento) no tiene sentido porque este repositorio no contiene un modelo. Como referencia de categoria, los repositorios de tooling y gobernanza de otros estates no se publican habitualmente en Hugging Face con pipeline text-generation, por lo que no hay una linea base publica con la que contrastar.

## Limitaciones y advertencias

- No es un modelo: intentar cargarlo con transformers o servirlo con vLLM, TGI u Ollama fallara porque no existen ficheros de pesos.
- Etiquetado enganoso: la pipeline declarada es text-generation y los tags incluyen tooling, estate y szl-estate, lo que puede provocar que herramientas de descubrimiento automatico lo clasifiquen como LLM.
- Cero descargas y cero likes en el momento de la auditoria: senal de que es un artefacto interno sin adopcion externa; no debe interpretarse como un modelo validado por la comunidad.
- Idiomas no declarados: el campo de idiomas no esta disponible, lo que impide evaluar cobertura linguistica (aunque, al no haber modelo, es irrelevante para inferencia).
- Licencia apache-2.0: permite uso comercial y modificacion del contenido del repositorio, pero no otorga ningun derecho sobre un modelo inexistente; conviene revisar si los ficheros operativos internos contienen datos sensibles del estate antes de reutilizarlos.
- Dependencia de la gobernanza interna: la validez de los metadatos depende de la auditoria LAP105 y del recibo en wave-logs; fuera de ese contexto, la informacion no es verificable de forma independiente.
- Fechas de creacion y actualizacion (2026-11-26 y 2026-12-12) posteriores a la auditoria (2026-12-06): conviene comprobar si hubo cambios posteriores no reflejados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-govsign
- Recibo de auditoria citado en la model card: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/ (referencia interna, sin URL publica disponible)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
