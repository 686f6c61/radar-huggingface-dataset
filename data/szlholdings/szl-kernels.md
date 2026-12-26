# SZLHOLDINGS/szl-kernels

## Resumen

SZLHOLDINGS/szl-kernels es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, pese a estar etiquetado en el Hub con la libreria `kernels` y el pipeline `text-generation`, no contiene pesos de modelo ni codigo fuente de kernels. Segun la propia model card, auditada el 21 de diciembre de 2026, el repositorio consta de 21 archivos y 2 367 748 bytes correspondientes unicamente a la model card, la licencia, avisos, recursos graficos y recibos de verificacion. Nada en el repositorio puede cargarse como modelo ni ejecutarse como codigo.

El nombre "szl-kernels" describe un trabajo (kernels de computo y gobernanza de procedencia) que puede residir en otro lugar, pero el artefacto en si no esta presente. La model card incluye una declaracion de gobernanza con veredicto ADVISORY, cadena de procedencia UnifiedReceiptChain basada en SHA3-256, y un registro de evidencia que marca la mayoria de las categorias como UNKNOWN, GAP o NOT_RUN. Para un desarrollador o investigador que evalue modelos, este repositorio debe considerarse no utilizable como modelo: es una ficha documental, no un artefacto de inferencia.

La relevancia ahora es negativa pero informativa: ejemplifica un patron de repositorio "card-only" dentro de un ecosistema de 401 repositorios auditados por la propia organizacion, lo que resulta util para entender como distinguir artefactos reales de fichas de gobernanza en el Hub de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; repositorio de tipo kernel/code card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no aplica: no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos: 0.0 GB en el repositorio) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo en este repositorio. La model card declara explicitamente "No model weights and no kernel source are here" y que "Nothing in this repository can be loaded as a model or executed as code". Los metadatos incluyen las etiquetas `not-a-transformers-config`, `szl-kind:card-only` y `szl-audit:2026-12-21`.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni ninguna innovacion tecnica. El campo `TRAIN` del registro de evidencia figura como UNKNOWN y `STD BENCH` como NOT_RUN. La unica infraestructura tecnica descrita es de gobernanza y trazabilidad: cadena de recibos SHA3-256 (UnifiedReceiptChain), verificacion de commits fijados (PINNED_COMMIT) en el repositorio GitHub `szl-govsign` y un DOI de Zenodo (10.5281/zenodo.19944926) como referencia documental.

## Capacidades

- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision, porque no contiene pesos ni codigo ejecutable.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: el campo de idiomas figura como no disponible.
- El repositorio solo contiene documentacion de gobernanza, licencia, avisos y recibos de verificacion.

## Casos de uso

- Auditoria de procedencia en el Hub: usar la estructura de evidencia (LICENSE, BASE, TRAIN, EVAL, SIGNED, HELD-OUT, STD BENCH, GITHUB) como plantilla para clasificar otros repositorios de modelos.
- Deteccion de repositorios "card-only": la model card documenta que un repositorio con pipeline `text-generation` puede no contener ningun modelo; util para filtros automaticos en pipelines de descubrimiento de modelos.
- Trazabilidad de commits: el patron PINNED_COMMIT con hashes verificables en GitHub sirve como referencia para vincular fichas del Hub con codigo fuente en versiones concretas.
- Gobernanza interna de equipos: el veredicto ADVISORY y el principio "honest_blocked" (un check fallido permanece fallido) pueden adoptarse como convenciones de documentacion en organizaciones.
- Estudio de sesgos de metadatos: comparar las etiquetas del Hub (`text-generation`, `kernels`) con el contenido real permite calibrar heuristicas de calidad de repositorios.
- Referencia de licencia y atribucion: el patron Apache-2.0 con NOTICE ausente documentado en la ficha sirve como caso practico de cumplimiento de licencia en repositorios publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lista explicitamente MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench como NOT RUN, sin intervalo de confianza ni procedencia de recibo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay pesos que cargar en GPU ni CPU.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; ninguna herramienta de inferencia puede cargar este repositorio como modelo.
- Latencia y throughput: no disponibles. El repositorio ocupa 0.0 GB y 21 archivos (2 367 748 bytes).

## Comparativa con modelos similares

No hay modelos comparables porque no es un modelo. La siguiente tabla resume su estado frente a un artefacto de modelo real, a efectos de clasificacion:

| Criterio | SZLHOLDINGS/szl-kernels | Modelo transformer desplegable (referencia generica) |
|---|---|---|
| Pesos incluidos | No (0.0 GB) | Si |
| Ejecutable en inferencia | No | Si |
| Contexto | no disponible | Definido en config |
| Benchmarks | NOT_RUN | Medidos en model card |
| Licencia | Apache-2.0 | Variable |
| Disponibilidad | Publico en el Hub | Publico en el Hub |

## Limitaciones y advertencias

- El repositorio no contiene modelo ni codigo: no puede usarse para inferencia bajo ninguna configuracion.
- La etiqueta `text-generation` del Hub es enganosa respecto al contenido real; conviene verificar la lista de archivos antes de integrarlo en cualquier pipeline.
- La evidencia de entrenamiento, evaluacion, firmas y datos held-out esta marcada como UNKNOWN, GAP o NOT_RUN; el veredicto de gobernanza es ADVISORY y la unicidad de la conjetura asociada figura como no probada ("Conjecture 1 (open)").
- Las afirmaciones de energia "MEASURED" requieren evidencia de medidor revisada segun la propia ficha; no hay tal evidencia.
- La licencia Apache-2.0 cubre el contenido documental del repositorio; no habilita ningun uso sobre modelos o kernels inexistentes en el mismo.
- No hay informacion publicada sobre sesgos, alucinacion o rendimiento porque no hay modelo evaluado; cualquier uso como referencia tecnica debe limitarse al plano de la documentacion y la gobernanza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-kernels
- Revision citada en la ficha: https://huggingface.co/SZLHOLDINGS/szl-kernels/tree/d65310efa418342399afebfc003b8d7a4aaa47e3
- Recibo de verificacion: https://huggingface.co/SZLHOLDINGS/szl-kernels/blob/d65310efa418342399afebfc003b8d7a4aaa47e3/RESURRECTION_RECEIPT.json
- DOI de Zenodo: 10.5281/zenodo.19944926
- Repositorio GitHub referenciado (fuente): szl-holdings/szl-govsign (PINNED_COMMIT, commit 7bff004d1234)
- Auditoria de organizacion citada en la ficha: SZLHOLDINGS/wave-logs, ruta mesh/2026-12-21/org-model-audit/
