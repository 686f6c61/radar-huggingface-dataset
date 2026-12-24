# SZLHOLDINGS/szl-energy-attest

## Resumen

SZLHOLDINGS/szl-energy-attest es un repositorio de la organizacion SZLHOLDINGS etiquetado en Hugging Face como herramienta operativa del "estate" (conjunto de activos internos) de la organizacion, no como un modelo entrenado. La propia model card, generada por una auditoria interna ("LAP105 estate-wide model audit", 2026-12-06), lo declara explicitamente: "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)". El repo ocupa 0.0 GB y contiene 10 ficheros, ninguno de ellos con pesos de modelo.

El activo se publica bajo licencia Apache 2.0 y esta asociado a etiquetas de trazabilidad y gobernanza (`szl-estate`, `szl-kind:card-only`, `szl-audit:2026-12-21`) que documentan el estado de auditoria del repositorio. La model card remite al indice del estate en `SZLHOLDINGS/commander-bridge` y al codigo fuente en GitHub (`github.com/szl-holdings/szl-energy-attest`).

Su relevancia es muy limitada para desarrolladores e investigadores externos: al no contener pesos, arquitectura ni documentacion tecnica de un modelo, no permite inferencia ni evaluacion de capacidades. Se incluye aqui para dejar constancia de que, pese a la apariencia de ficha de modelo en Hugging Face, se trata de un contenedor de ficheros operativos internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene ningun modelo entrenable) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | sin ficheros de pesos (auditoria recursiva de arbol: "none found") |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID | SZLHOLDINGS/szl-energy-attest |
| Autor | SZLHOLDINGS |
| Tamano del repo | 0.0 GB |
| Ficheros | 10 |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | no disponible |
| Creado | 2026-11-26 |
| Actualizado | 2026-12-21 |
| Tipo declarado | `szl-kind:card-only` (repositorio de herramienta, no modelo) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento documentado. La auditoria del estate confirmo que no hay ficheros de pesos en el arbol del repositorio, por lo que no hay parametros, datos de entrenamiento, tokens consumidos ni tecnicas de optimizacion (RLHF, DPO, decodificacion especulativa) que describir.

La unica "innovacion" organizativa es el mecanismo de gobernanza: la model card actua como autoridad del activo ("the card is the authority") y se genera de forma automatizada por el sistema de auditoria LAP105 del estate, con recibos archivados en `SZLHOLDINGS/wave-logs`. Las etiquetas `szl-audit:2026-12-21` y el campo `szl-kind:card-only` sirven para distinguir este tipo de repositorios de modelos reales dentro del inventario.

## Capacidades

- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues documentadas (idiomas: no disponibles).
- No dispone de modo thinking, vision ni audio.
- La unica funcion documentada es servir de repositorio de ficheros operativos y de trazabilidad dentro del estate de SZLHOLDINGS.

## Casos de uso

- Inventario y trazabilidad interna: sirve como registro auditable de un activo del estate, con fecha de auditoria y recibo asociado, para que los procesos de gobernanza de SZLHOLDINGS puedan verificar su existencia y estado.
- Auditoria de cumplimiento: las etiquetas `szl-kind:card-only` y `szl-audit` permiten a scripts internos clasificar el repo como herramienta y excluirlo de los controles aplicados a modelos con pesos.
- Referencia de procedencia: la model card enlaza al indice `commander-bridge` y al repo GitHub, de modo que cualquier consumidor interno puede rastrear el origen de los ficheros operativos.
- Documentacion de estado "sin modelo": util para evitar que pipelines automaticos intenten descargar pesos inexistentes, ya que la propia card declara la ausencia de ficheros de pesos.
- Archivo historico: las notas de la card indican que el formato se aplica tambien a repositorios de linaje, tooling, canary e historicos, por lo que este repo funciona como ejemplo de plantilla de card para activos no modelables.
- Integracion con el pipeline de scorecard del estate: el activo se puntua mediante el sistema de gobernanza de SZLHOLDINGS; no hay caso de uso externo ni de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni codigo de inferencia.
- GPU recomendadas: ninguna; no hay proceso de ejecucion documentado.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, al no existir artefacto de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la misma categoria porque el activo no es un modelo de IA, sino un repositorio de ficheros operativos. Cualquier comparacion con modelos de lenguaje, vision o audio carece de sentido tecnico.

## Limitaciones y advertencias

- No es un modelo entrenable ni ejecutable: intentar cargarlo con librerias de inferencia fallara porque no hay ficheros de pesos.
- Cero descargas y cero likes: aunque la card justifica que "zero downloads is expected and not a defect" para repositorios de linaje o tooling, el dato indica que no ha habido consumo externo verificable.
- Idiomas y pipeline no disponibles: no hay metadatos que permitan categorizarlo funcionalmente.
- La licencia Apache 2.0 permite uso comercial de los ficheros presentes, pero estos no tienen valor de inferencia; conviene revisar el contenido real de los 10 ficheros antes de reutilizarlos.
- La documentacion depende de referencias externas (GitHub de szl-holdings y dataset commander-bridge); si esos enlaces desaparecen, la trazabilidad del activo se pierde.
- No hay garantia de soporte ni mantenimiento mas alla de las actualizaciones de auditoria del estate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-energy-attest
- Codigo fuente en GitHub: https://github.com/szl-holdings/szl-energy-attest
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
