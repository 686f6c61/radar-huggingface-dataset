# oteam/boltzgen

## Resumen

BoltzGen es un modelo de difusión biomolecular all-atom disenado para el diseno de binders de proteinas y peptidos mediante la generacion conjunta de secuencia y estructura, con rediseno opcional de secuencia (inverse folding) y evaluacion basada en refolding. La implementacion publicada en Hugging Face bajo el identificador `oteam/boltzgen` es una version no oficial desarrollada por el equipo OFoldX a partir del trabajo original de Hannes Stark y colaboradores (paper "BoltzGen: Toward Universal Binder Design", bioRxiv 2025).

El modelo combina un trunk de tipo Pairformer con bloques MSA, un denoiser EDM que genera simultaneamente secuencia y coordenadas atomicas, y un modulo de inverse folding independiente que puede redisenar la secuencia sobre el backbone generado. La variante principal (Diverse/Adherence) cuenta con 482,213 millones de parametros y un tamano de representacion de 384/128, mientras que existe una variante small con 136,886 millones de parametros y un modelo de inverse folding de 3,069 millones.

Su relevancia radica en que aborda el diseno universal de binders (proteinas, peptidos, nanobodies, anticuerpos y moleculas pequenas) en un unico pipeline con protocolos predefinidos, lo que reduce la necesidad de encadenar herramientas heterogeneas. El repositorio ocupa 12,8 GB y se distribuye bajo licencia AGPL-3.0, con la libreria `ofoldx` como dependencia de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion all-atom con trunk Pairformer + MSA, denoiser EDM y modulo de inverse folding basado en grafos |
| Parametros totales | 482,213 millones (variante Diverse/Adherence); 136,886 millones (variante small); 3,069 millones (inverse folding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (libreria `ofoldx`) |

Especificaciones adicionales de la arquitectura principal:

| Componente | Configuracion |
|---|---|
| Representation size | 384 / 128 |
| Trunk | 64 bloques Pairformer + 4 bloques MSA |
| Denoiser | 24 bloques token |
| FLOPs (forward unico) | 3.481 G |
| MACs (forward unico) | 1.736 G |
| Tamano del repositorio | 12,8 GB |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusion all-atom para el diseno de binders biomoleculares. Un trunk de tipo Pairformer, con recyclado, combina caracteristicas de atomos, tokens, MSA, plantillas, contactos, sitio de union y estructura secundaria antes de que un denoiser EDM genere conjuntamente la secuencia y las coordenadas atomicas. Adicionalmente, un modelo de inverse folding independiente, condicionado por la estructura, puede redisenar la secuencia sobre el backbone generado.

El entrenamiento se realiza con un objetivo de difusion EDM para el generador de estructura all-atom y un entrenamiento separado para el modelo de inverse folding condicionado por estructura. La model card indica que BoltzGen utiliza una mezcla de datos de entrenamiento construida a partir de Boltz, pero el detalle completo de la composicion del dataset y el numero de tokens o estructuras no esta disponible en la informacion proporcionada. No se menciona el uso de RLHF ni DPO, lo cual es coherente con un modelo de diseno biologico y no linguistico.

## Capacidades

- Generacion conjunta de secuencia y estructura tridimensional para diseno de binders.
- Protocolos soportados: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Inverse folding opcional mediante SolubleMPNN (por defecto) o BoltzIF (para `protein-small_molecule`), seleccionable con el parametro `inverse_fold_model`.
- Evaluacion integrada basada en refolding y ranking de candidatos generados.
- Seleccion por diversidad de los candidatos generados.
- Generacion de multiples candidatos con control de semilla (`seed`) y numero de candidatos (`num_candidates`).
- Soporte de contexto fijo de ADN y ARN (no pueden ser segmentos generados).
- Capacidad de rediseno de secuencia sobre backbones existentes mediante `inverse_fold()`.
- Generacion de backbones sin evaluacion mediante `design_backbones()`.

## Casos de uso

- Diseno de binders de proteinas contra una diana terapeutica: el pipeline `protein-anything` permite introducir la estructura de la diana en formato CIF y generar 20 o mas candidatos con ranking, adecuado para fases tempranas de descubrimiento.
- Diseno de peptidos bioactivos: el protocolo `peptide-anything` genera peptidos con secuencia y estructura coherentes, util para moduladores de interacciones proteina-proteina.
- Ingenieria de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` permiten generar candidatos con restricciones del sitio de union, apropiados para pipelines de biologico-terapeuticos.
- Diseno de ligandos proteicos para moleculas pequenas: el protocolo `protein-small_molecule` con BoltzIF como inverse folder por defecto esta orientado a generar binders alrededor de ligandos.
- Rediseno de secuencia sobre backbones existentes: `inverse_fold()` permite optimizar la secuencia de una estructura dada sin pasar por el pipeline completo de generacion, util para estabilizacion o humanizacion.
- Screening computacional de candidatos: la evaluacion integrada por refolding y el ranking permiten priorizar candidatos antes de sintesis experimental, reduciendo el numero de constructos a validar en laboratorio.
- Investigacion en metodologia de difusion biomolecular: la modularidad (trunk, denoiser e inverse folding independientes) facilita experimentos sobre cada componente por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio de pesos ocupa 12,8 GB y la variante principal tiene 482,213 millones de parametros, lo que sugiere requisitos de GPU de clase servidor; la variante small (136,886 millones) reduce la huella.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo principal, se presume necesario hardware de clase A100/H100; no se confirma soporte en consumer GPU.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) y la API `ofoldx.pipeline("design", model="oteam/boltzgen")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card indica FLOPs y MACs por forward unico (3.481 G y 1.736 G respectivamente) para una entrada sintetica pequena, pero no ofrece tiempos de ejecucion.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento de modelos comparables en la informacion disponible. A continuacion se listan las variantes del propio BoltzGen publicadas por el mismo equipo:

| Modelo | Rol | Parametros (M) | Licencia |
|---|---|---|---|
| `oteam/boltzgen` | Pipeline completo de diseno de binders | 482,213 (principal) | AGPL-3.0 |
| `oteam/boltzgen-diverse` | Generador de estructura (diversidad) | No disponible | AGPL-3.0 |
| `oteam/boltzgen-adherence` | Generador de estructura (adherencia) | No disponible | AGPL-3.0 |
| `oteam/boltzgen-structure-small` | Generador de estructura Miniformer | 136,886 | AGPL-3.0 |
| `oteam/boltzgen-inversefolding` | Inverse folding (BoltzIF) | 3,069 | AGPL-3.0 |

Comparativa con modelos externos de diseno de binders (por ejemplo, metodos de difusion tipo RFdiffusion o ProteinMPNN): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo original de BoltzGen no escribio esta model card ni esta implementacion; el repositorio oficial es `HannesStark/boltzgen`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o como servicio en red requiere evaluacion legal cuidadosa.
- El pipeline de screening evalua con los atomos presentes en cada estructura; en rediseno de cadena unica, las puntuaciones de interfaz no describen una interfaz real.
- Cuando el inverse folding cambia la identidad de un residuo, las nuevas coordenadas de cadena lateral no estan disponibles hasta una prediccion estructural posterior.
- ADN y ARN solo pueden utilizarse como contexto fijo, no como segmentos generados.
- La generacion es estocastica y requiere filtraje por ranking y diversidad; no se garantiza la plausibilidad biologica de todos los candidatos.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible validar el rendimiento frente a alternativas con datos objetivos.
- Las operaciones `design_backbones()` e `inverse_fold()` devuelven candidatos en orden de generacion sin analisis ni ranking; solo `design()` ofrece evaluacion completa.
- No se dispone de informacion sobre sesgos, idiomas (no aplica) ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltzgen
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Repositorio oficial: https://github.com/HannesStark/boltzgen
- Codigo de la implementacion OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Variante diverse: https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Variante structure-small: https://huggingface.co/oteam/boltzgen-structure-small
- Variante inverse folding: https://huggingface.co/oteam/boltzgen-inversefolding
