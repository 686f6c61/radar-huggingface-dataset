# SZLHOLDINGS/szl-kernels

## Resumen

SZLHOLDINGS/szl-kernels es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card auditada el 21 de diciembre de 2026, no contiene pesos de modelo ni codigo fuente de kernels. El repositorio consta de 21 archivos y 2.367.748 bytes en total: exclusivamente model card, licencia, avisos, recursos graficos y recibos de auditoria. El nombre alude a un supuesto trabajo que podria residir en otro lugar, pero el artefacto ejecutable no esta presente en este repositorio.

La model card se autodescribe como una tarjeta de tipo kernel/code card con gobernanza asociada (veredicto ADVISORY, cadena de procedencia UnifiedReceiptChain con SHA3-256 y estado de benchmarks estandar como NOT_RUN). No se declara arquitectura de red neuronal, numero de parametros, longitud de contexto ni datos de entrenamiento. La licencia declarada es Apache 2.0 y la libreria indicada es `kernels`, con la etiqueta explicita `not-a-transformers-config`.

Por tanto, este repositorio no es un modelo de IA evaluable en el sentido habitual: no se puede cargar como modelo ni ejecutar como codigo. La ficha se redacta para dejar constancia de esa situacion y de los pocos datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos ni codigo de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ninguno (sin pesos en el repositorio) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | SZLHOLDINGS/szl-kernels |
| Autor | SZLHOLDINGS |
| Libreria | kernels |
| Pipeline declarado | text-generation (sin artefacto cargable) |
| Tamano del repositorio | 0,0 GB |
| Numero de archivos | 21 |
| Tamano total en bytes | 2.367.748 |
| Descargas | 96 |
| Likes | 0 |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-21 |
| Revision de la tarjeta | d65310efa418342399afebfc003b8d7a4aaa47e3 |
| DOI | 10.5281/zenodo.19944926 |
| Etiquetas relevantes | kernel, governance, provenance, suite, embedding-table, not-a-transformers-config, szl-kind:card-only, szl-audit:2026-12-21 |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card indica explicitamente que el repositorio no contiene pesos ni codigo fuente de kernels, y que nada en el puede cargarse como modelo ni ejecutarse como codigo.

La unica estructura tecnica documentada es de gobernanza y trazabilidad: una cadena de recibos denominada UnifiedReceiptChain con hash SHA3-256, agnostica a la operacion y entre kernels, junto con un esquema de evidencia (evidence lattice) que registra el estado de distintos tipos de evidencia. Segun ese esquema, LICENSE y BASE figuran como PRESENT, GITHUB como PRESENT, TRAIN y EVAL como UNKNOWN, SIGNED como GAP, HELD-OUT como UNKNOWN y STD BENCH como NOT_RUN. La tarjeta declara ademas un veredicto ADVISORY basado en una conjetura abierta sobre unicidad no demostrada, y una politica de honestidad segun la cual una comprobacion fallida permanece fallida y nunca se marca en verde de forma simulada.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue.
- No se documenta modo de pensamiento, vision, audio ni ninguna otra capacidad especial.
- El repositorio contiene unicamente model card, licencia, avisos, recursos graficos y recibos; no hay artefacto ejecutable.

## Casos de uso

- Auditoria de procedencia de repositorios: el repositorio actua como registro documental de una supuesta suite de kernels, con recibos SHA-256 y estados de evidencia que pueden consultarse para verificar que artefactos existen y cuales faltan.
- Trazabilidad de gobernanza en publicaciones tecnicas: la model card expone un esquema de evidencia (LICENSE, BASE, TRAIN, EVAL, SIGNED, HELD-OUT, STD BENCH, GITHUB) que puede citarse como ejemplo de declaracion honesta de ausencia de datos.
- Verificacion de integridad en cadenas de suministro de software: los recibos con hash SHA3-256 y los commits fijados (PINNED_COMMIT) permiten comprobar que una revision concreta del repositorio no ha cambiado.
- Referencia para politicas de evaluacion de modelos: el repositorio ilustra un caso de tarjeta sin pesos ni codigo, util para disenar filtros que detecten repositorios no cargables antes de intentar su despliegue.
- Documentacion de auditoria organizativa: la propia tarjeta cita una auditoria de los 401 repositorios de SZLHOLDINGS publicada en SZLHOLDINGS/wave-logs, lo que permite usar este repositorio como punto de entrada a dicha auditoria.
- Formacion sobre riesgos de confianza en el ecosistema Hugging Face: sirve como ejemplo de repositorio con etiquetas y metadatos atractivos (pipeline text-generation, DOI, licencia) pero sin artefacto funcional, util para concienciar sobre la verificacion previa a la descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lista explicitamente varios benchmarks como NOT RUN sin recibos de procedencia: MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench.

| Benchmark | Resultado | IC 95% (Wilson) | Procedencia del recibo |
|---|---|---|---|
| MMLU-Pro | NOT RUN | n/a | ninguno |
| GPQA-Diamond | NOT RUN | n/a | ninguno |
| GSM8K | NOT RUN | n/a | ninguno |
| MATH-500 | NOT RUN | n/a | ninguno |
| IFEval | NOT RUN | n/a | ninguno |
| BBH | NOT RUN | n/a | ninguno |
| ARC-C | NOT RUN | n/a | ninguno |
| TruthfulQA | NOT RUN | n/a | ninguno |
| SimpleQA | NOT RUN | n/a | ninguno |
| AbstentionBench | NOT RUN | n/a | ninguno |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos cargables.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): ninguna; la model card indica que nada en el repositorio puede cargarse como modelo ni ejecutarse como codigo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han identificado alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni codigo fuente de kernels; no es utilizable para inferencia ni para ejecucion.
- La etiqueta de pipeline `text-generation` y la libreria `kernels` pueden inducir a error sobre la naturaleza del contenido.
- No existen datos de entrenamiento, evaluacion ni arquitectura; cualquier afirmacion sobre capacidades seria infundada.
- Los benchmarks estandar figuran como NOT RUN, por lo que no hay evidencia de rendimiento.
- El estado de firma de los recibos es GAP y el recibo disponible (RESURRECTION_RECEIPT.json) figura como no firmado.
- El veredicto de gobernanza es ADVISORY y se apoya en una conjetura abierta cuya unicidad no esta demostrada.
- El estado de la tarjeta se declara como HUB_PR_UNMERGED, es decir, propuesta de cambio no fusionada en el momento de la auditoria.
- La licencia Apache 2.0 se aplica a los contenidos del repositorio (tarjeta, avisos, recibos), pero no habilita ningun uso de un modelo inexistente.
- El nombre en quechua "Rumi kernels" es solo de visualizacion y procede de un registro de nombres propuesto, no de una designacion tecnica consolidada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-kernels
- Revision de la tarjeta: https://huggingface.co/SZLHOLDINGS/szl-kernels/tree/d65310efa418342399afebfc003b8d7a4aaa47e3
- Recibo de resurreccion: https://huggingface.co/SZLHOLDINGS/szl-kernels/blob/d65310efa418342399afebfc003b8d7a4aaa47e3/RESURRECTION_RECEIPT.json
- DOI en Zenodo: https://doi.org/10.5281/zenodo.19944926
- Auditoria organizativa citada en la tarjeta: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/
- Codigo fuente citado en la tarjeta: github.com/szl-holdings/szl-govsign (commit fijado 7bff004d1234)
