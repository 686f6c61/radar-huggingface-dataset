# SZLHOLDINGS/A11OY-MINI

## Resumen

A11OY-MINI es un adaptador PEFT publicado por SZLHOLDINGS en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del repositorio, se trata de un modelo de generacion de texto derivado del modelo base Qwen/Qwen3.5-0.8B, con 772.845.888 parametros totales declarados en los safetensors. La model card, sin embargo, marca explicitamente el modelo base como "UNKNOWN" en su seccion de evidencia, lo que genera una contradiccion entre los metadatos del Hub y el contenido de la propia ficha.

La model card se presenta como un artefacto de investigacion con un sistema de trazabilidad propio (szl-card/v1) basado en un "evidence lattice" que clasifica cada tipo de evidencia como presente, parcial o desconocida. En ese esquema, unicamente la licencia figura como PRESENT; el modelo base, los datos de entrenamiento, la evaluacion, las firmas y los resultados held-out aparecen como UNKNOWN, y los benchmarks estandar como NOT RUN. El autor declara que el repositorio no contiene pesos ("Weights: none" y "This repo has no weights. Nothing to load.").

Por tanto, A11OY-MINI debe tratarse como un stub o artefacto de investigacion sin artefactos de inferencia utilizables publicados, pese a que el Hub reporte un conteo de parametros y un pipeline de text-generation. Su relevancia practica es limitada en el estado actual; su interes es principalmente documental, como ejemplo de ficha con trazabilidad de evidencia y de las discrepancias que pueden aparecer entre los metadatos automaticos del Hub y el contenido declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado PEFT; el autor no documenta la arquitectura del adaptador ni del base) |
| Parametros totales | 772.845.888 (safetensors del repositorio) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun metadatos del Hub: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); el autor declara "weights: none" en la ficha |

## Arquitectura y entrenamiento

No se dispone de informacion verificable sobre la arquitectura interna. Los metadatos del Hub indican que el repositorio usa la libreria PEFT, lo que sugiere un adaptador de bajo rango sobre un transformer preentrenado; el campo de modelo base apunta a Qwen/Qwen3.5-0.8B, pero la propia model card lo marca como UNKNOWN y no incluye ninguna relacion declarada entre ambos. No hay documentacion sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni innovaciones tecnicas del adaptador.

Respecto al entrenamiento, la ficha declara el estado TRAIN como UNKNOWN y no aporta numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o ajuste supervisado. Tampoco se declaran datasets en la seccion de metadatos. El autor describe el artefacto como "research artifact, not promoted, not autonomous, not a production authorization" y senala que los benchmarks estandar estan planificados como "baseline item Y1" pendientes de aprobacion, sin que se haya ejecutado ninguno.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, aunque no hay pesos cargables en el repositorio para verificar la capacidad.
- Razonamiento y matematicas: no documentado; los benchmarks MMLU-Pro, GPQA-Diamond, GSM8K y MATH-500 figuran como NOT RUN.
- Codigo: no documentado; no se declara evaluacion tipo HumanEval ni similares.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles en los metadatos; no hay evaluacion multilingue.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Auditoria de fichas de modelos: el sistema szl-card/v1 con su evidence lattice sirve como plantilla para revisar que evidencia acompana a un modelo antes de adoptarlo en un proyecto.
- Docencia sobre trazabilidad en ML: el repositorio ilustra la diferencia entre metadatos automaticos del Hub (parametros, pipeline, licencia) y la evidencia declarada por el autor (base, entrenamiento, evaluacion).
- Verificacion de integridad de artefactos: la presencia de un recibo sin firmar (RESURRECTION_RECEIPT.json) permite practicar flujos de comprobacion de hashes y firmas.
- Evaluacion de riesgos de dependencia: util para equipos que necesitan un caso concreto de modelo con base UNKNOWN y decidir criterios de bloqueo en un pipeline de aprovisionamiento.
- Pruebas de herramientas de escaneo de repositorios: un repositorio sin pesos y con campos UNKNOWN es un buen caso de prueba para validadores de model cards y linters de metadatos.
- Referencia para diseno de politicas internas: el esquema de estados (PRESENT, UNKNOWN, NOT RUN, GAP) puede adoptarse como taxonomia en revisiones de modelos open source antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lista explicitamente MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench como NOT RUN, sin intervalos de confianza ni procedencia de recibo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor declara que el repositorio no contiene pesos y no hay artefactos cargables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin pesos publicados; a titulo orientativo, un modelo de ~0,77 mil millones de parametros cabria en GPUs de consumo de 8-16 GB en cuantizaciones de 4-8 bits, pero esto no puede confirmarse para este repositorio.
- Opciones de despliegue: no disponible; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Evaluacion publicada |
|---|---|---|---|---|---|
| A11OY-MINI | 772.845.888 (declarados) | No disponible | Apache 2.0 | No (el autor declara "weights: none") | NOT RUN |
| Qwen/Qwen3.5-0.8B (base declarado en metadatos) | ~0,8 B | No disponible en esta ficha | No disponible en esta ficha | Si (repositorio del autor original) | No disponible en esta ficha |
| Alternativas de ~0,5-1 B en el ecosistema abierto | ~0,5-1 B | Variable | Variable | Si | Variable |

La comparacion con alternativas concretas no puede completarse con la informacion proporcionada; los datos del modelo base figuran como UNKNOWN en la propia model card.

## Limitaciones y advertencias

- El repositorio no contiene pesos segun la propia model card ("Weights: none"), pese a que el Hub reporte 772.845.888 parametros en safetensors; esta discrepancia debe resolverse antes de cualquier uso.
- El modelo base figura como UNKNOWN en la ficha, aunque los metadatos del Hub apunten a Qwen/Qwen3.5-0.8B; la relacion entre ambos no esta documentada.
- No hay evidencia de entrenamiento, evaluacion ni resultados held-out; todos los benchmarks estandar estan marcados como NOT RUN.
- El autor califica el artefacto como "research artifact, not promoted, not autonomous, not a production authorization"; no debe usarse como autorizacion de produccion.
- El unico recibo presente (RESURRECTION_RECEIPT.json) esta sin firmar; no hay firma separada ni pines de commit en el codigo fuente.
- Riesgo de alucinacion y sesgos: no evaluable sin pesos ni evaluacion publicada.
- Idiomas: solo se declara ingles; no hay soporte multilingue documentado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos y de evaluacion hace inviable su adopcion en produccion en el estado actual.
- La ficha incluye una seccion de limitaciones que reconoce ausencia de base_model, model-index, benchmark estandar, resultado held-out, firma, pin de commit, codigo de quickstart, seccion de uso previsto y citacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/A11OY-MINI
- Revision citada en la ficha: https://huggingface.co/SZLHOLDINGS/A11OY-MINI/tree/91c318fb7c9b83e45a2c73eb9a5de918c610fde2
- Recibo sin firmar: https://huggingface.co/SZLHOLDINGS/A11OY-MINI/blob/91c318fb7c9b83e45a2c73eb9a5de918c610fde2/RESURRECTION_RECEIPT.json
- Space de inferencia propuesto (no vinculado): https://huggingface.co/spaces/SZLHOLDINGS/szl-model-inference-lab
- Modelo base segun metadatos del Hub: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo fuente declarado (sin pin de commit): szl-holdings/a11oy (no se proporciona URL verificable en la informacion disponible)
